"""Regression tests for the v0.1.1 candidate (synthetic local fixtures only)."""
import json, os, stat, subprocess, sys, tempfile, unittest, zipfile, zlib
from pathlib import Path
from unittest.mock import patch
import releasecheck as r

class HardeningTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.stage = self.root / 'stage'
        self.stage.mkdir()
        (self.stage / 'run.sh').write_text('echo hello\n' * 40)
        self.archive = self.root / 'valid.zip'
    def cli(self,*args):
        return subprocess.run([sys.executable, str(Path(r.__file__).resolve()), *map(str,args)], capture_output=True, text=True)
    def config(self, steps):
        p=self.root/'steps.json';p.write_text(json.dumps({'steps':steps}));return p
    def test_cli_stdout_is_json(self):
        cfg=self.config([{'name':'build','argv':[sys.executable,'-c','print("BUILD OUTPUT")']}])
        proc=self.cli('check',cfg,'--trust-config')
        self.assertEqual(proc.returncode,0)
        self.assertEqual(json.loads(proc.stdout)['status'],'pass')
        self.assertIn('BUILD OUTPUT',proc.stderr)
    def test_invalid_later_step_prevents_earlier_command(self):
        marker=self.root/'marker'
        cfg=self.config([{'name':'first','argv':[sys.executable,'-c',f'from pathlib import Path; Path({str(marker)!r}).touch()']},{'name':'bad','argv':[]}])
        proc=self.cli('check',cfg,'--trust-config')
        self.assertEqual(proc.returncode,1); self.assertFalse(marker.exists())
    def test_existing_release_output_preflight(self):
        self.archive.write_bytes(b'original')
        marker=self.root/'marker'
        cfg=self.config([{'name':'first','argv':[sys.executable,'-c',f'from pathlib import Path; Path({str(marker)!r}).touch()']}])
        proc=self.cli('release',cfg,self.stage,self.archive,'--trust-config')
        self.assertEqual(proc.returncode,1);self.assertFalse(marker.exists());self.assertEqual(self.archive.read_bytes(),b'original')
    def test_expected_digest(self):
        result=r.package(self.stage,self.archive)
        digest=result['archive']['sha256']
        self.assertEqual(self.cli('verify',self.archive,'--sha256',digest).returncode,0)
        bad=self.cli('verify',self.archive,'--sha256','0'*64)
        self.assertEqual(bad.returncode,1);self.assertIn('external SHA-256 mismatch',json.loads(bad.stderr)['error'])
    def test_prefix_and_suffix_rejected(self):
        r.package(self.stage,self.archive); data=self.archive.read_bytes()
        for value in (b'prefix'+data,data+b'suffix'):
            with self.subTest(value=value[:7]):
                b=self.root/'bad.zip';b.write_bytes(value)
                proc=self.cli('verify',b)
                self.assertEqual(proc.returncode,1);self.assertEqual(json.loads(proc.stderr)['status'],'fail')
    def test_unlisted_local_record_rejected(self):
        r.package(self.stage,self.archive)
        data=self.archive.read_bytes()
        with zipfile.ZipFile(self.archive) as z:
            pos=z.start_dir
        # Insert an unrelated local-record-shaped gap before central directory and update its offset.
        gap=b'PK\x03\x04'+b'\0'*26
        extra=data[:pos]+gap+data[pos:]
        import struct
        extra=bytearray(extra);end=extra.rfind(b'PK\x05\x06');struct.pack_into('<I',extra,end+16,pos+len(gap))
        path=self.root/'extra.zip';path.write_bytes(extra)
        with self.assertRaises(ValueError):r.verify(path)
    def test_corruptions_fail_cleanly(self):
        r.package(self.stage,self.archive);raw=self.archive.read_bytes()
        rejected=0
        # Changes to unauthenticated ZIP metadata can remain valid unless
        # an external expected digest is supplied. Check every mutation
        # with both verification modes; no raw decompression traceback.
        digest=r.verify(self.archive)['archive']['sha256']
        b=self.root/'corrupt.zip'
        for i in range(len(raw)):
            b.write_bytes(raw[:i]+bytes([raw[i]^0xff])+raw[i+1:])
            try:r.verify(b)
            except (ValueError, OSError, zipfile.BadZipFile, RuntimeError, NotImplementedError):rejected+=1
            with self.assertRaises((ValueError,OSError,zipfile.BadZipFile,RuntimeError,NotImplementedError)):
                r.verify(b,expected_sha256=digest)
        self.assertGreater(rejected,0)
    @unittest.skipUnless(os.name=='posix','POSIX permission bits')
    def test_executable_bit(self):
        (self.stage/'run.sh').chmod(0o755);r.package(self.stage,self.archive)
        with zipfile.ZipFile(self.archive) as z:
            self.assertEqual((z.getinfo('run.sh').external_attr>>16)&0o777,0o755)
    def test_store_option(self):
        r.package(self.stage,self.archive,store=True)
        with zipfile.ZipFile(self.archive) as z:
            self.assertTrue(all(v.compress_type==zipfile.ZIP_STORED for v in z.infolist()))
        other=self.root/'same.zip';r.package(self.stage,other,store=True)
        self.assertEqual(self.archive.read_bytes(),other.read_bytes())
    def test_zip64_small_mock_threshold(self):
        with patch.object(zipfile,'ZIP64_LIMIT',100):
            r.package(self.stage,self.archive)
            self.assertEqual(r.verify(self.archive)['status'],'pass')
    def test_timeout_and_launch_error_distinguished(self):
        cfg=self.config([{'name':'timeout','argv':[sys.executable,'-c','import time;time.sleep(3)'],'timeout_seconds':1}])
        proc=self.cli('check',cfg,'--trust-config')
        self.assertEqual(json.loads(proc.stdout)['steps'][0]['reason'],'timeout')
        cfg=self.config([{'name':'absent','argv':[str(self.root/'absent')]}])
        proc=self.cli('check',cfg,'--trust-config')
        self.assertEqual(json.loads(proc.stdout)['steps'][0]['reason'],'launch_error')
    def test_no_partial_output_when_atomic_publication_fails(self):
        with patch('releasecheck.os.link',side_effect=OSError('simulated unsupported filesystem')):
            with self.assertRaises(OSError):r.package(self.stage,self.archive)
        self.assertFalse(self.archive.exists())
    def test_new_secret_name_rules(self):
        for name in ('.netrc','id_ecdsa','.git-credentials','credentials.json'):
            with self.subTest(name=name),self.assertRaises(ValueError):r.safe_name(name)

if __name__=='__main__':unittest.main()

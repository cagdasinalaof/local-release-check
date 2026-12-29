# Local Release Check — 한국어

> v0.1.1 기준 문서입니다. CLI 출력은 영어이며, 아직 다국어 출력은 구현되지 않았습니다.

### 프로젝트 소개
Local Release Check는 공개 배포 전에 로컬 빌드 및 테스트, 패키징, 무결성 검증을 수행하는 경량 도구입니다. 클라우드 CI를 대체하지 않고 보완하며, GitHub Actions 에뮬레이터가 아닙니다. Python 표준 라이브러리만 사용합니다.

- 신뢰할 수 있는 빌드 및 테스트 명령을 실행하고 실패하면 즉시 중단합니다.
- 배포용 준비 디렉터리를 ZIP으로 묶고 SHA-256 파일 매니페스트를 생성합니다.
- 압축을 풀지 않고 누락, 추가, 변경, 중복 파일 및 안전하지 않은 경로를 확인합니다.
- JSON 검증 결과와 압축 파일의 해시를 출력합니다.

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
python3 releasecheck.py verify dist/my-app.zip
python3 -m unittest discover -s tests -v
```

실행 전에 구성 파일을 검토하고 프로젝트에 맞게 명령을 수정하세요. 배포 가능한 파일만 준비 디렉터리에 포함해야 합니다. 휴대용 .pyz 파일은 Python 3.10 이상이 필요하며, 릴리스 페이지의 SHA-256 체크섬과 비교하여 확인할 수 있습니다. 이 도구는 악성코드 검사기, 비밀정보 검사기 또는 디지털 서명 도구가 아닙니다. 매니페스트만으로 배포자의 진위를 증명할 수 없습니다. Linux 및 Windows 로컬 테스트 통과, macOS 미검증.

[빠른 시작](quickstart.md) · [실제 테스트 기록](demo-transcript.md) · [다운로드](https://github.com/cagdasinalaof/local-release-check/releases) · [English README](../README.md)

**v0.1.1:** Linux 27/27 통과, Windows 26개 통과 및 POSIX 권한 테스트 1개 건너뜀, macOS 미검증. 손상된 ZIP 및 JSON 오류 처리 개선, 오프라인 wheel 설치, 신뢰할 수 있는 외부 SHA-256 검증과 무압축 ZIP 옵션.

[Verification record / Test evidence](v011-test-evidence.md)

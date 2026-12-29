# Local Release Check — Español

> Documentación correspondiente a v0.1.1; la salida de la CLI está en inglés y aún no se ha localizado.

### Propósito
Local Release Check es una herramienta ligera que permite ejecutar comprobaciones locales explícitamente autorizadas, preparar un ZIP de publicación y verificar su integridad sin extraerlo. Complementa la integración continua; no emula GitHub Actions ni sustituye las pruebas en distintas plataformas.

- Ejecuta comandos de compilación y pruebas de confianza; se detiene ante un fallo.
- Empaqueta un directorio de preparación específico y crea un manifiesto SHA-256.
- Comprueba que no falten ni sobren archivos, que no se hayan modificado y que las rutas sean seguras.
- Genera un resultado JSON con el resumen de la verificación.

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
python3 releasecheck.py verify dist/my-app.zip
python3 -m unittest discover -s tests -v
```

Revise la configuración y adapte los comandos al proyecto antes de ejecutarlos. Incluya en el directorio de preparación únicamente archivos destinados a la distribución. La aplicación portátil .pyz requiere Python 3.10 o posterior; compruebe su SHA-256 con el archivo de sumas de la versión publicada. Este prototipo no analiza malware ni secretos y no proporciona firma digital. El manifiesto por sí solo no demuestra la autenticidad del editor. Pruebas locales superadas en Linux y Windows; macOS aún no probado.

[Inicio rápido](quickstart.md) · [Registro de pruebas real](demo-transcript.md) · [Descargas](https://github.com/cagdasinalaof/local-release-check/releases) · [English README](../README.md)

**v0.1.1:** Linux 27/27; Windows 26 aprobadas, una prueba de permisos POSIX omitida; macOS no probado. Mejor gestión de ZIP dañados y errores JSON, instalación offline del wheel, digest SHA-256 externo de confianza y ZIP sin compresión.

[Verification record / Test evidence](v011-test-evidence.md)

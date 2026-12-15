# Verification and regression tests

## Actual GNU Octave evidence

[Run 48821611705](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/runs/48821611705) succeeded on commit 8c00dde3d7a0ef7c113b9c78e3a1cd9d0ef931e0 using GNU Octave 11.1.0. Both run_tests and run_lab executed.

| Regression | Evidence |
|---|---|
| FFT 32×48 | maximum absolute error 3.33e-16 |
| FFT 31×47 | 5e-16 |
| FFT 97×121 | 7.77e-16 |
| Log normalization | endpoints, monotonicity, analytic value and black case passed |
| Gaussian comparison | distinct responses, normalized kernel mass and constant-border preservation passed |
| Template matching | exact non-symmetric template at row 8, column 13; valid response shape passed |
| Encoded sizes | on the 97×121 fixture: PNG 1446 bytes, JPEG quality 25: 794 bytes, quality 90: 3438 bytes; measured on disk |
| Other areas | fundamentals, Sobel, morphology, RGB/HSV reconstruction, Harris and codec checks passed |

These are historical runner measurements, not guaranteed file sizes on other codecs. The separate complete-lab run produced a 61440-byte raw RGB reference, PNG 5270 bytes and JPEG 1457 bytes at its configured quality. The tests do not establish licensed MATLAB execution.

## Reproduce

```sh
octave --no-gui --quiet --eval "addpath('tests'); run_tests();"
octave --no-gui --quiet --eval "r=run_lab(); assert(r.compression.png_exact); disp(r.compression);"
node scripts/browser_math.mjs
python scripts/check_scope.py
python -m pip install -r requirements-test.txt
python -m playwright install chromium
python scripts/check_web.py
```

Node tests independent numerical routines. Chromium checks stage the exact nine-file static artifact at the project subpath, including the MIT permission notice. They exercise every experiment, local PNG input, export, actual compression labels, distinct Gaussian outputs, FFT error, match coordinates, focus, reduced motion and two viewport widths. A delayed-export fixture holds a real PNG encoder response, starts another experiment, and confirms that the requested file downloads without overwriting the newer status. The live check compares every served artifact file byte-for-byte against the checked-out revision. Request routing rejects unexpected requests and camera access is mocked to fail. The same script can verify live Pages by passing --live --expected-sha FULL_SHA.

Security checks use CodeQL (JavaScript/TypeScript, Python, Actions; not MATLAB), Gitleaks reachable history and pip-audit of resolved browser tooling. These do not audit every native Octave/codec dependency or certify full accessibility. A static scope/link check does not establish source rights.

The final exact SHA must pass all required workflows. See [release gates](RELEASE.md).

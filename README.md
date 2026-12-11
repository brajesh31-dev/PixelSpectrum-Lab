# <img src="web/logo.svg" width="40" alt=""> PixelSpectrum-Lab

**Transform. Analyze. Visualize.**

MATLAB-first digital image processing and classical computer vision laboratory, maintained by Brajesh Kumar. An original procedural scene replaces third-party photographs and textbook images. The independent JavaScript showcase performs local computations without a server or runtime download.

[Setup](docs/INSTALLATION.md) · [Architecture and API](docs/ARCHITECTURE.md) · [Testing](docs/TESTING.md) · [Accessibility](docs/ACCESSIBILITY.md) · [Actions](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions)

## Eight experiment areas

| Module | MATLAB package features |
|---|---|
| Fundamentals | Grayscale, threshold, quarter-turn rotation, nearest resizing |
| Enhancement | Log, gamma, contrast, brightness, equalization, Gaussian filters |
| Segmentation | Sobel magnitude and binary edges |
| Morphology | Square-element dilation, erosion, opening and closing |
| Frequency | Centered FFT, inverse reconstruction, radial low/high-pass |
| Color | RGB, HSV and luminance |
| Compression | Real encoded PNG/JPEG byte counts, ratios, MSE, PSNR |
| Features | Valid-window SSD matching and Harris response |

## Run the numerical lab

```sh
octave --no-gui --quiet --eval "addpath('tests'); run_tests();"
octave --no-gui --quiet --eval "r=run_lab(); disp(r.compression);"
```

In MATLAB, use the repository root as current folder, run `addpath('tests'); run_tests();` and `results=run_lab();`. This is a designed compatibility path, not a claim of MATLAB execution.

GNU Octave 11.1.0 executed the initial suite successfully in [run 48821611705](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/runs/48821611705). The 32×48, 31×47 and 97×121 FFT round trips had maximum errors of 3.33e-16, 5e-16 and 7.77e-16. The log, Gaussian, matching and actual encoded-size regressions passed. See [test evidence](docs/TESTING.md); codec sizes are runner-specific.

## Run the browser showcase

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/web/. The browser implements 17 experiment choices over the eight areas using JavaScript, not MATLAB. View source and result, adjust parameters, inspect a histogram and numerical measures, compare two Gaussian outputs or encode PNG/JPEG and inspect actual Blob sizes. Optional local images are resized to a 128×128 RGB analysis grid; export saves a processed PNG. No camera, remote processing, analytics or accounts.

## Repository structure

| Path | Purpose |
|---|---|
| [+pixelspectrum/](+pixelspectrum/) | Numerical modules and procedural sample |
| [run_lab.m](run_lab.m) | Complete lab entry point |
| [tests/](tests/) | Numerical regressions |
| [web/](web/) | Independent static showcase and original logo |
| [scripts/](scripts/) | Browser tests, scope checks and artifact builder |
| [docs/](docs/) | Technical and release documentation |

## Publication and security

GitHub Pages is the intended static deployment target. The manual gated workflow builds precisely eight allowlisted static files and checks the exact deployed SHA. See [deployment and release gates](docs/RELEASE.md). The intended URL is not claimed live until verified. No release or tag has been created.

The supplied archive, unlicensed original scripts, report and images are excluded. No license grant has been added. The [provenance record](docs/PROVENANCE.md) explains attribution and distribution boundaries. All source archives must be reviewed before a future release.

[Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md) · [Troubleshooting](docs/TROUBLESHOOTING.md)

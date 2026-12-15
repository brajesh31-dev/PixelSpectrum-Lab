<div align="center">

<img src="assets/branding/banner.svg" alt="PixelSpectrum-Lab: Transform. Analyze. Visualize. Original spectrum artwork." width="100%">

# PixelSpectrum-Lab

**Digital image processing, from pixel operations to frequency-domain experiments.**

MATLAB-first numerical laboratory · Independent interactive browser studio

Maintained by **Brajesh Kumar**

[![Lab CI](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/ci.yml/badge.svg)](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/ci.yml)
[![CodeQL](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/codeql.yml/badge.svg)](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/codeql.yml)
[![Dependency audit](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/dependency-audit.yml/badge.svg)](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/dependency-audit.yml)
[![Secret scan](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/secret-scan.yml/badge.svg)](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/secret-scan.yml)

[Live browser studio](https://brajesh31-dev.github.io/PixelSpectrum-Lab/) · [v0.1.0 release](https://github.com/brajesh31-dev/PixelSpectrum-Lab/releases/tag/v0.1.0) · [Documentation](docs/index.md) · [Quick start](docs/INSTALLATION.md) · [Algorithms](docs/ALGORITHMS.md) · [Browser studio](docs/BROWSER_STUDIO.md) · [MIT license](LICENSE)

</div>

---

## 🧭 Contents

- [The laboratory](#the-laboratory)
- [Experiment atlas](#experiment-atlas)
- [Quick start](#quick-start)
- [Engineering architecture](#engineering-architecture)
- [Verified numerical results](#verified-numerical-results)
- [Browser experience and privacy](#browser-experience-and-privacy)
- [Technology and verification matrix](#technology-and-verification-matrix)
- [Project organization](#project-organization)
- [Documentation center](#documentation-center)
- [Contribute and report issues](#contribute-and-report-issues)
- [License and provenance](#license-and-provenance)

## The laboratory

PixelSpectrum-Lab connects fundamental image transformations, spatial filters, binary image analysis, Fourier processing, color representation, compression and feature matching in one modular educational workspace. The goal is not merely to display effects, but to make the numerical behavior reproducible through deterministic input, explicit conventions and measurable outputs.

| 8 | 17 | 2 |
| :---: | :---: | :---: |
| Image-processing areas | Browser experiment choices | Independent implementations |

The primary implementation uses MATLAB package conventions and is exercised in GNU Octave. A separate, self-contained JavaScript application provides accessible interactive experiments without a remote computation service. Neither requires downloading sample photographs.

### What makes it useful

- **Mathematical transparency:** documented formulas, input ranges, boundary handling and coordinate conventions.
- **Numerical reproducibility:** procedural fixtures, analytic assertions and explicit floating-point tolerances.
- **Real compression measurements:** actual encoded files or browser Blobs, not theoretical payload estimates.
- **Local experimentation:** optional images remain in the browser session; explicit PNG export is available.
- **Separate runtime evidence:** Octave execution, Node.js mathematics and Chromium integration tests are reported independently.

## Experiment atlas

| Area | MATLAB-first laboratory | Browser showcase |
|---|---|---|
| 01 · Fundamentals | Grayscale, binary threshold, rotation, nearest resizing | Grayscale and rotation |
| 02 · Enhancement | Log, gamma, brightness, contrast, equalization, Gaussian | Log, gamma, dual Gaussian |
| 03 · Segmentation | Sobel magnitude and binary edges | Threshold and Sobel |
| 04 · Morphology | Dilation, erosion, opening, closing | Dilation and erosion |
| 05 · Frequency | Centered FFT, spectrum, inverse, low/high-pass | Spectrum, round trip, low-pass |
| 06 · Color | RGB, HSV and luminance | RGB channel isolation |
| 07 · Compression | Encoded PNG/JPEG bytes, ratios, MSE and PSNR | Encoded PNG/JPEG comparison |
| 08 · Features | Valid-window SSD and Harris response | Controlled template matching |

These are classical algorithms, not AI models. Additional filters, Canny, watershed, arbitrary template input and SSIM are prospective extensions, not claimed current features. See the [roadmap](ROADMAP.md).

## Quick start

### 1. Clone

```sh
git clone https://github.com/brajesh31-dev/PixelSpectrum-Lab.git
cd PixelSpectrum-Lab
```

### 2. Execute the numerical lab in GNU Octave

Install GNU Octave in your environment, then run:

```sh
octave --no-gui --quiet --eval "addpath('tests'); run_tests();"
octave --no-gui --quiet --eval "r=run_lab(); disp(r.compression);"
```

The automated suite has executed successfully in GNU Octave 11.1.0.

### 3. Run in MATLAB (compatibility target)

In MATLAB, set the current folder to the repository root:

```matlab
addpath('tests');
run_tests();
results = run_lab();
disp(results.compression);
```

Licensed MATLAB execution has not yet been verified. See [installation](docs/INSTALLATION.md) for setup and runtime boundaries.

### 4. Explore the browser studio

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/web/. Choose an experiment, adjust its parameter and run it. Compare input and output, inspect the histogram and numerical metrics, reset the procedural sample or select a trusted local image. Export the processed preview as PNG.

You can also open the [live client-only studio](https://brajesh31-dev.github.io/PixelSpectrum-Lab/). Its [build marker](https://brajesh31-dev.github.io/PixelSpectrum-Lab/build-info.json) identifies the deployed commit. The site and the [v0.1.0 source release](https://github.com/brajesh31-dev/PixelSpectrum-Lab/releases/tag/v0.1.0) are separate: Pages may reflect newer verified main changes while the release remains pinned.

**First experiment:** use the default procedural sample, select FFT round trip, and read the maximum reconstruction error. A result below the test tolerance of 1e-12 shows that the transform and inverse recovered the numeric input. It is not an image-quality score and does not describe JPEG loss. Then select PNG/JPEG comparison to see measured compressed byte counts and how a different operation answers a different question.

## Engineering architecture

```text
MATLAB / Octave path
  Procedural RGB image
    -> validated normalized image
    -> numerical package operation
    -> raw numerical outputs / codec measurements
    -> regression assertions

Browser path
  Procedural scene or local image
    -> 128 × 128 RGB grid
    -> independent JavaScript algorithm
    -> canvas preview + histogram + metrics
    -> explicit PNG export

Publication path
  Verified main SHA
    -> nine-file allowlisted static artifact (including LICENSE)
    -> staged Chromium verification
    -> GitHub Pages
    -> live exact-SHA verification
```

The two calculation paths deliberately separate numerical data from display quantization. The browser is not an interpreter or wrapper for MATLAB. A template coordinate uses 1-based row,column in MATLAB/Octave and zero-based x,y in JavaScript.

### Package example

```matlab
[I, B] = pixelspectrum.sample(97, 121);
G = pixelspectrum.basics(I, 'gray');
[A, K1] = pixelspectrum.gaussian(G, .7, 5);
[C, K2] = pixelspectrum.gaussian(G, 1.8, 5);
[Y, S] = pixelspectrum.frequency(G, .15, 'roundtrip');
error_max = max(abs(G(:) - Y(:)));
assert(error_max < 1e-12);
report = pixelspectrum.compression(I, 90);
```

The package accepts finite real normalized grayscale or RGB arrays. Gaussian kernels have unit mass. The inverse FFT undoes the forward centering shift before reconstruction. Compression quantizes the input to uint8 before encoding; output metrics use the quantized reference. Read the [API reference](docs/API_REFERENCE.md) and [mathematical methods](docs/ALGORITHMS.md).

## Verified numerical results

The following historical evidence comes from actual GNU Octave execution, not a static estimate. [Verified main checkpoint f8d3970](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/runs/48825281923).

| FFT fixture dimensions | Maximum reconstruction error |
|---|---:|
| 32 × 48 | 3.33e-16 |
| 31 × 47 | 5.00e-16 |
| 97 × 121 | 7.77e-16 |

All three satisfy the 1e-12 regression threshold. Additional assertions verify fixed-domain log endpoints and monotonicity, zero-input handling, different Gaussian responses, kernel mass, binary morphology, RGB/HSV reconstruction and a template match at row 8, column 13.

### Measured compression on the 97 × 121 procedural RGB sample

| Representation | Actual encoded bytes / reference | Ratio versus raw |
|---|---:|---:|
| Raw 8-bit RGB reference | 35,211 | 1.00:1 |
| Lossless PNG | 1,446 | 24.35:1 |
| JPEG quality 90 | 3,438 | 10.24:1 |
| JPEG quality 25 | 794 | 44.35:1 |

File sizes vary by content and codec; the raw reference is a calculated array byte count, whereas encoded sizes are measured from real files. JPEG compression is lossy. See [test evidence](docs/TESTING.md).

## Browser experience and privacy

The studio offers a responsive results workspace, 17 selectable operations, original and processed previews, adjustable parameters, Gaussian comparison, a histogram and an explicit export control. Images are decoded locally, resampled to 128×128 and composited onto white when transparent. Trusted PNG/JPEG/WebP inputs are limited to 8 MB before decoding and 4096 pixels per axis after decoding. Resampling can change aspect ratio.

The application does not implement accounts, camera access, analytics, an image upload server or automatic image persistence. Accessibility includes labeled native controls, visible focus, skip navigation, status text, histogram summaries and reduced-motion support. These are tested features, not certification of full accessibility.

See [browser guide](docs/BROWSER_STUDIO.md), [privacy](docs/PRIVACY.md) and [accessibility](docs/ACCESSIBILITY.md).

## Technology and verification matrix

| Layer | Technology | Evidence boundary |
|---|---|---|
| Numerical laboratory | MATLAB-compatible .m functions | GNU Octave 11.1.0 executed; MATLAB unverified |
| Browser processing | JavaScript and Canvas | Node.js numerical tests and staged Chromium |
| Image encoding | Native codecs / Canvas Blob | Actual output byte sizes |
| Browser automation | Python and Playwright | Desktop and mobile viewport emulation |
| Defensive analysis | CodeQL, pip-audit, Gitleaks | Selected languages, browser tooling, reachable history |
| Publication | GitHub Actions / Pages | [Hosted workflow](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/workflows/pages.yml) verifies served artifact bytes and the exact commit |

CodeQL analyzes JavaScript/TypeScript, Python and GitHub Actions, not MATLAB. Native Octave and codec dependencies require separate audit. Physical mobile devices, other browser engines and screen readers remain unverified.

## Project organization

```text
PixelSpectrum-Lab/
  +pixelspectrum/      Numerical package
  tests/               MATLAB/Octave regressions
  web/                 Client-only studio and favicon
  scripts/             Math tests, scope guard, builder, browser checks
  assets/branding/     Original visual identity
  docs/                Technical and release documentation
  .github/             Workflows, Dependabot and contribution templates
  run_lab.m            Complete numerical demonstration
  LICENSE              MIT permission notice for independent code
  NOTICE.md            Attribution and material exclusions
```

## Documentation center

| Start here | Engineering | Governance |
|---|---|---|
| [Installation](docs/INSTALLATION.md) | [Architecture](docs/ARCHITECTURE.md) | [Privacy](docs/PRIVACY.md) |
| [Browser studio](docs/BROWSER_STUDIO.md) | [API reference](docs/API_REFERENCE.md) | [Source provenance](docs/PROVENANCE.md) |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | [Algorithms](docs/ALGORITHMS.md) | [Release gates](docs/RELEASE.md) |
| [Accessibility](docs/ACCESSIBILITY.md) | [Testing](docs/TESTING.md) | [Preview release notes](docs/RELEASE_NOTES.md) |
| [Support](SUPPORT.md) | [Project structure](docs/PROJECT_STRUCTURE.md) | [Roadmap](ROADMAP.md) |
| [Documentation index](docs/index.md) | [Workflows](docs/WORKFLOWS.md) | [Changelog](CHANGELOG.md) |

## Contribute and report issues

Use synthetic fixtures when reporting errors. Include the exact runtime, command and expected numerical result. Distinguish MATLAB from GNU Octave results and do not attach supplied archive materials or private images. Review [contribution guidelines](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md) and [security policy](SECURITY.md).

## License and provenance

The independent software and associated documentation are licensed under the [MIT License](LICENSE). Maintainer: **Brajesh Kumar**. The MIT copyright notice names Brajesh Kumar for independently authored work. The attribution notice does not claim authorship of the supplied archive or standard mathematical algorithms. The original unlicensed archive, report, photos and textbook figures are not included and are not covered by this license. See [NOTICE.md](NOTICE.md).

No tag or release has yet been published. Final publication requires exact-SHA checks, live verification, inspection of GitHub-generated ZIP and tar.gz source archives against the exact Git tree and excluded-material fingerprints, review of provenance and authorization. Existing code licensing does not establish rights to external material.

<div align="center">

**Transform. Analyze. Visualize.**

PixelSpectrum-Lab · [Repository](https://github.com/brajesh31-dev/PixelSpectrum-Lab) · [Documentation](docs/index.md)

</div>

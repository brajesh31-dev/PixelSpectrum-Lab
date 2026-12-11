# Roadmap

## Implemented core

- Independent MATLAB package covering eight digital image-processing areas; deterministic procedural samples.
- Numerical regressions for FFT, log normalization, Gaussian comparison, template matching and actual codec bytes, executed in GNU Octave.
- Client-only JavaScript showcase with 17 operations, histograms, local input and PNG export.
- Original branding, technical documentation, defensive CI and an allowlisted Pages builder.

## Release gates

- Review action upgrades and ensure all required workflows pass on the exact final main SHA.
- Enable GitHub Actions as Pages source and verify the exact deployed commit in desktop/mobile Chromium.
- Review native security alerts and final source-tree rights, including GitHub automatic source archives.
- Confirm publication authorization. The MIT license of the new implementation does not clear the supplied archive.

## Future research, not current features

Median/impulse-noise filtering, additional edge detectors, watershed segmentation, adjustable structuring-element shapes, SSIM, arbitrary template upload, additional browser engines, licensed MATLAB compatibility tests and physical assistive-technology evaluation. Each proposed algorithm needs explicit conventions, numerical fixtures and test evidence before it is advertised as implemented.

See [release process](docs/RELEASE.md) and [testing](docs/TESTING.md).

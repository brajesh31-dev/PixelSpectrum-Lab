# Security policy

Unreleased development project. Report security concerns privately to the maintainer or through GitHub private vulnerability reporting if enabled; do not include private images, credentials or sensitive data in public issues. Use synthetic fixtures and describe the affected SHA, versions and expected behavior.

The browser has no remote processing endpoint. User images are decoded locally; limit files to trusted PNG/JPEG/WebP inputs. Compressed file size is bounded before decode and dimensions are checked afterward. The restrictive content security policy and network-free tests are defense in depth, not proof of safety against malicious image codecs. MATLAB/Octave uses local temporary codec files and cleans them up. Native image codecs and operating-system packages are outside the CodeQL and pip-audit coverage.

Review defensive scan findings and dependency updates before any publication. See [testing](docs/TESTING.md) and [release gates](docs/RELEASE.md).

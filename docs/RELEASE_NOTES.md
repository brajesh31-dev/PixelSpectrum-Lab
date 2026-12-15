# v0.1.0 — PixelSpectrum-Lab preview

[Published v0.1.0 release](https://github.com/brajesh31-dev/PixelSpectrum-Lab/releases/tag/v0.1.0) · [Current browser studio](https://brajesh31-dev.github.io/PixelSpectrum-Lab/)

The release tag and the live Pages build are separate. Use the tag for the archived version and the [build marker](https://brajesh31-dev.github.io/PixelSpectrum-Lab/build-info.json) to identify the current live studio. The MIT license applies to the independent implementation.

Maintained by Brajesh Kumar.

## Preview scope

The first preview covers the independently implemented MATLAB-first numerical laboratory and the client-only browser demonstration. The browser demonstration is the only intended Pages artifact and runs JavaScript rather than MATLAB. It includes 17 choices across image fundamentals, enhancement, segmentation, morphology, frequency analysis, color, compression and features. Original procedural images replace all supplied archive imagery. The preview supports local image selection, histograms, Gaussian comparison, FFT visualization, template matching, encoded PNG/JPEG byte counts and processed PNG export.

## Verified checkpoint

Commit `619e221108eefd6f11f137c5a319db336b90e5d4` passed [Lab CI](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/runs/48822870071), [CodeQL](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/runs/48822870597), [dependency audit](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/runs/48822870110) and [secret scan](https://github.com/brajesh31-dev/PixelSpectrum-Lab/actions/runs/48822870163). This is historical evidence, not verification of a later commit.

Actual GNU Octave 11.1.0 execution passed the complete numerical suite and lab runner. The maximum FFT reconstruction errors were 3.33e-16 (32×48), 5e-16 (31×47) and 7.77e-16 (97×121), all below 1e-12. Fixed-domain log normalization, distinct Gaussian outputs, matching at row 8/column 13 and actual encoded byte counts passed. The 97×121 procedural sample encoded to 1446 PNG bytes, 794 JPEG bytes at quality 25 and 3438 JPEG bytes at quality 90; these are codec-specific runner measurements.

Staged Chromium checks at 1440×900 and 390×844 passed all 17 operations, local input, PNG export, focus, reduced motion and exact-SHA subpath asset checks, with no unexpected outbound or camera requests. The tracked scope guard and 30 internal Markdown links passed. CodeQL returned zero findings in JavaScript/TypeScript, Python and Actions. Browser test-tooling audit and reachable-history secret scan passed. Licensed MATLAB, native Octave/codec dependency audit, physical mobile devices and screen readers remain unverified.

## Publication restrictions

The updated nine-file Pages artifact consists of index.html, style.css, studio.js, algorithms.js, logo.svg, robots.txt, sitemap.xml, LICENSE and build-info.json. Each Pages deployment rechecks its own revision and the live bytes. Do not take a successful historical build as proof that a newer deployment is current.

The supplied Image.zip, all archive MATLAB source, report, photographs, textbook figures and outputs are excluded and must not be distributed. The current main tree contains only the new implementation, documentation, original vector branding and supporting infrastructure; a path inventory alone is not a rights determination. Preserve valid attribution and obtain explicit rights and publication clearance for the entire proposed source distribution before tagging. GitHub automatically generates source archives; attaching only the nine-file Pages bundle does not narrow those archives. The [MIT license](../LICENSE) covers the new independent implementation only. Publication is conditional on all required checks, archive inspection, and administrative gates. See [provenance](PROVENANCE.md) and [release gates](RELEASE.md).

## Gates for later updates

Recheck all required workflows on the actual final main SHA; review exact current dependency PR heads and native security alerts; confirm GitHub Actions is the Pages source, complete gated deployment and confirm the live SHA; verify distribution rights and obtain publication authorization. Do not treat a green CI checkpoint as a published release.

# Deployment and release gates

## Staged client-only showcase

Run `python scripts/build_pages.py /path/to/fresh/output`. Exactly nine files are produced: index.html, style.css, studio.js, algorithms.js, logo.svg, robots.txt, sitemap.xml, LICENSE and build-info.json. The MIT permission notice is included with the distributed software. The builder copies only named first-party files and records the exact Git SHA. It excludes MATLAB source, test scripts, archive files, reports, user images, native binaries and all repository metadata.

The planned URL is https://brajesh31-dev.github.io/PixelSpectrum-Lab/. The public template uses relative assets and a canonical project-subpath URL. A project-local robots.txt is not the host-root crawler policy. Indexing and search rank are not guaranteed.

## Administrative steps

In repository Settings > Pages, choose GitHub Actions as the source. Do not deploy the repository root. Keep visibility unchanged. Restrict the github-pages deployment environment to main and apply appropriate reviewer rules. Publish client-only Pages runs on main pushes or manual dispatch. It waits for successful Lab CI, CodeQL, dependency audit and secret scan on that exact SHA and refuses stale main commits. The workflow stages and tests the allowlist, publishes only that artifact and checks the live SHA in Chromium desktop/mobile. Do not claim live deployment or set the homepage until the verify job passes.

## Proposed About

MATLAB-first digital image processing lab with procedural fixtures, numerical regressions, and a client-only interactive browser showcase.

Proposed topics: matlab, gnu-octave, digital-image-processing, image-processing, computer-vision, fft, signal-processing, morphology, image-segmentation, image-compression, gaussian-filter, template-matching, numerical-testing, javascript, canvas, github-pages.

Use the exact About description and topics via repository administration. The planned homepage is the Pages URL above only after verification.

## Automatic source archive verification

On pushes to main, Lab CI retrieves GitHub-generated ZIP and tar.gz archives for the checked-out SHA. It compares every file path and SHA-256 digest with the committed Git tree, requires regular files and the MIT notice naming Brajesh Kumar, rejects known supplied-material paths and compares against SHA-256 fingerprints of all 51 files in the private original archive. No supplied bytes are included. The fingerprint check detects exact copies, not modified or embedded content; provenance review remains necessary. Run `python scripts/check_source_archives.py` on the exact public candidate with network access. The resulting archive inspection must pass before publishing a tag for that SHA.

## Publication

Required: exact-SHA numerical/browser/security checks; exact-SHA live verification; reviewed dependency PRs; review of native alerts and branch protection; source and asset rights review; explicit release authorization. Do not publish supplied archive code, report or images. The independently authored software is MIT-licensed; the supplied archive remains unlicensed and excluded. Preserve [LICENSE](../LICENSE) and applicable notices. A GitHub release automatically exposes source ZIP/tar archives for its tag; inspect the complete distribution tree, not just an attached Pages artifact. Before tagging, run the source-archive check on exact main, inspect the rights boundaries and confirm publication authorization. The user has requested the first release only after these gates pass. MATLAB execution, physical mobile devices, screen readers and native dependency audit remain separate verification gaps.

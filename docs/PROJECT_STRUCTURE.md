# Repository structure

| Path | Purpose |
|---|---|
| +pixelspectrum/ | MATLAB-first package, validated numeric operations and procedural fixtures |
| run_lab.m | Executes one representative operation in each experiment area |
| tests/run_tests.m | Deterministic numerical regressions executed in Octave CI |
| web/ | Independent browser implementation and original SVG logo |
| scripts/browser_math.mjs | Node numeric regression checks |
| scripts/check_web.py | Desktop/mobile Chromium integration tests |
| scripts/check_scope.py | Tracked file and local Markdown link validation |
| scripts/build_pages.py | Explicit publication allowlist and exact commit manifest |
| assets/branding/ | Original README visual artwork; not deployed by default |
| .github/workflows/ | CI, CodeQL, dependency audit, secret scan and manual Pages |
| docs/ | Architecture, mathematics, API, setup, testing, privacy and release guides |

The MATLAB package and browser studio are independent implementations. No browser execution of .m files is claimed. The Pages artifact is assembled from specifically selected static web files plus the MIT notice, not the repository root. The original archive, report and image assets are absent. Generated results and user inputs should stay local. See [provenance](PROVENANCE.md), [release process](RELEASE.md) and [license](../LICENSE).

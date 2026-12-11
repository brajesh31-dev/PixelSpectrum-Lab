# Interactive browser studio

Run a loopback static server from the repository root and open http://localhost:8000/web/. No account, camera, MATLAB runtime, server inference or third-party JS library is required.

| Area | Experiment choices |
|---|---|
| Fundamentals | Grayscale; Rotate 90° |
| Enhancement | Log normalization; Gaussian comparison; Gamma correction |
| Segmentation | Binary threshold; Sobel edges |
| Morphology | Dilation; Erosion |
| Frequency | FFT spectrum; FFT round trip; FFT low-pass |
| Color | Red, Green, Blue channels |
| Compression | PNG/JPEG comparison |
| Features | Template matching |

The parameter slider changes the selected experiment's gain, gamma, sigma, cutoff, threshold or JPEG quality. Run experiment applies it. Gaussian mode renders both a narrower and wider sigma; the MSE describes their computed difference. FFT round trip reports maximum error before display clipping. Compression uses actual Canvas Blob byte lengths and decodes JPEG for the comparison. Matching uses a 9×9 patch sampled from x=39,y=44; coordinates are zero-based x,y, not MATLAB's row,column indexing.

The source resets to an original procedural scene. Optional PNG/JPEG/WebP input is limited to 8 MB before decoding and 4096 pixels per axis after decoding. Images are rescaled to a square 128×128 analysis grid, potentially distorting aspect ratio; transparency is composited onto white. The processed PNG contains the displayed result, including the template rectangle when applicable. No automatic persistence or network upload is implemented.

The histogram is based on computed output grayscale values and has a text summary. Use the skip link and native keyboard controls; see [accessibility](ACCESSIBILITY.md). Staged desktop/mobile Chromium verification passed on earlier commits; the public deployment requires exact-SHA checks through [release process](RELEASE.md).

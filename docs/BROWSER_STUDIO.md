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

## Export while comparing experiments

An export captures the processed canvas when you press **Export PNG**. PNG
encoding can take longer than switching experiments. The requested PNG still
downloads if you switch tools or pick a new image, but its late completion
does not replace the status for your newer experiment. Wait for the
experiment to complete before exporting its result.

```mermaid
flowchart LR
    Capture[Export captures the processed canvas] --> Encode[Encode PNG locally]
    Encode --> Save[Download the requested image]
    Save --> Check{Same input and experiment?}
    Check -->|Yes| Announce[Announce the export]
    Check -->|No| Preserve[Keep the newer status]
```

The histogram is based on computed output grayscale values and has a text summary. Use the skip link and native keyboard controls; see [accessibility](ACCESSIBILITY.md). Staged and deployed Chromium checks cover 17 operations at two viewport sizes. The hosted check validates the expected revision and compares each served file to that revision. See the [release process](RELEASE.md).

## Interpret one comparison at a time

1. Reset to the procedural sample. Choose **FFT round trip** and read the reconstruction error in the measurement area. It uses the computed arrays before export.
2. Choose **Gaussian comparison**. One output uses the narrower sigma and one the wider sigma. Raise the parameter and compare the two planes and the reported difference. They are not a before/after compression pair.
3. Choose **PNG/JPEG comparison**. Confirm that both encoded sizes are reported in bytes. Reducing JPEG quality can lower the size while increasing loss; try a second quality setting before drawing a conclusion from one measurement.
4. Choose **Template matching** with the default sample. Read the top-left zero-based x,y location. The outlined PNG export includes the display overlay; the original pixel matrix does not.
5. Repeat using only the keyboard if you are investigating navigation, focus, or a control label. The original scene and numerics are still accessible without choosing a local file.

The comparison metrics do not establish suitability for a scientific imaging workflow. A local image is resized and possibly composited, and the downsampled studio canvas is not intended to preserve the original acquisition or metadata.

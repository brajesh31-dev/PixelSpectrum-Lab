# Architecture and numerical conventions

The primary implementation is a MATLAB package, `+pixelspectrum`. GNU Octave is the executed CI runtime; MATLAB is a separate, currently unverified compatibility target. The JavaScript showcase is a second implementation, not a MATLAB compiler, interpreter or wrapper.

| Area | Entry point | Result |
|---|---|---|
| Fundamentals | pixelspectrum.basics(I,operation,parameter) | gray, binary, rotate90, resize |
| Enhancement | pixelspectrum.enhance(I,operation,parameter) | log, gamma, brightness, contrast, equalize |
| Gaussian spatial filtering | pixelspectrum.gaussian(I,sigma,radius) | filtered image and normalized kernel |
| Segmentation | pixelspectrum.segment(I,threshold) | binary Sobel mask and clipped magnitude |
| Morphology | pixelspectrum.morphology(B,operation,radius) | binary dilate, erode, open, close |
| Frequency | pixelspectrum.frequency(I,cutoff,mode) | raw reconstruction, normalized log spectrum, centered complex FFT |
| Color | pixelspectrum.color(I,operation) | RGB channels, HSV, luminance |
| Compression | pixelspectrum.compression(I,quality) | measured PNG/JPEG file sizes, ratios, MSE, PSNR and PNG exact flag |
| Features | pixelspectrum.features(I,operation,T) | 1-based row,column and response map; T for template only |

Inputs are finite real grayscale or RGB numeric arrays in [0,1]. Logical masks are accepted by morphology, not the shared numeric image validator. Convert uint8 photographs with double(U)/255. A procedural scene is produced by pixelspectrum.sample(h,w), defaults 128×160, bounded 8..2048 per axis. No fixture downloads. The image generator combines gradients, a disk, a rectangle and a sinusoidal texture.

## Algorithms

Luminance = 0.2989R + 0.5870G + 0.1141B. Resizing uses nearest selected source coordinates including endpoints. Rotation uses integer quarter turns. Fixed-domain log normalization uses log1p(kI)/log1p(k), k>0, so black and constant arrays do not cause division by zero. Gamma requires a positive exponent. Histogram equalization returns an unchanged constant grayscale image.

Gaussian weights are proportional to exp(-(x²+y²)/(2 sigma²)), normalized to unit sum. Replicated borders preserve constant images. The two comparison outputs use genuinely different sigmas. Radius 1..32 is bounded; sigma must be positive. Sobel uses replicated borders, threshold in [0,1]; the basic binary threshold is in basics. Morphology uses a square structuring element, zero padding and radius 1..32. Opening and closing compose the two primitive operations.

Frequency processing uses fftshift(fft2(G)) and real(ifft2(ifftshift(F.*H))). Frequency grids use integer bins divided by dimensions, including odd sizes. Radial cutoff is in cycles/pixel. High-pass outputs can be signed; do not clip before numerical comparisons. The log spectrum is normalized by its maximum only when nonzero.

Template matching minimizes valid-window SSD: sum of (window-template)². Correlation uses a 180-degree rotated template in conv2. Numerical negative roundoff is clamped to zero. Ties follow MATLAB column-major minimum order. Returned coordinates are top-left, 1-based row,column. Harris computes a response field, not a complete descriptor or robust detector. It is not SIFT, SURF, Canny or a neural model.

Compression encodes temporary PNG and JPEG files with imwrite, counts bytes with dir, reads them back and deletes the temporary directory through onCleanup. Raw reference bytes = numel(uint8 image), not a compressed payload; headers count in encoded sizes. Ratios = raw/encoded. MSE is measured on normalized quantized RGB/gray samples; PSNR = 10 log10(1/MSE), infinity for exact reconstruction. Actual codecs/platforms can differ.

## Browser

The browser operates on a fixed 128×128 RGB grid. Local decoded images are resized (aspect ratio may change), with transparency composited onto white. The independent JavaScript module implements FFT for a power-of-two grid, separable Gaussian, Sobel, morphology and SSD. Canvas encoders provide real Blob sizes; JPEG output is decoded for comparison. The template is sampled from the input, so this is a controlled matching demonstration rather than arbitrary template upload. Results include display clipping and 8-bit quantization; template export includes its white rectangle. The reported RGB difference compares raw computed arrays against the input, not necessarily the exported 8-bit image.

No third-party JS library, server, analytics or remote processing endpoint is used. See [testing](TESTING.md), [setup](INSTALLATION.md), and [release gates](RELEASE.md).

## From the sample to evidence

```mermaid
flowchart TD
    Generated["Owned procedural scene"] --> M["MATLAB-compatible numeric package"]
    Generated --> J["Independent JavaScript studio"]
    Local["Optional trusted local image"] --> J
    M --> MR["Raw arrays and measured codec output"]
    J --> JR["Float results and measurements"]
    MR --> A["Numerical assertions"]
    JR --> A
    JR --> P["Clipped and quantized canvas preview"]
    P --> E["Optional PNG download"]
```

The two paths share neither code nor exact dimensions. Use a deterministic fixture in each runtime rather than comparing screenshots, especially for filtering near image edges. On the Octave side, keep raw signed high-pass results until after numerical assertions. On the browser side, report maximum reconstruction error from the computation rather than from exported pixels. An 8-bit rendering can look unchanged even when the underlying error is measurable.

| Question | Inspect | Avoid |
| --- | --- | --- |
| Did a transform reconstruct the input? | Raw round-trip maximum absolute error and stated tolerance | Judging visual similarity between canvases |
| Did the filter change the image? | Input values, filter parameters, border rule, and a difference metric | Treating a lower output range as an error by itself |
| Where did a template match? | Top-left position and coordinate convention for that runtime | Comparing 1-based row/column with 0-based x/y directly |
| How large is the compressed output? | Actual file or Blob byte counts alongside the raw reference definition | Treating memory usage as PNG size or compression as quality |
| Which build is running? | Pages build marker and exact artifact verification | Assuming the newest source tag is also the deployed revision |

The source bundle contains the lab and project guides. The Pages artifact contains only the allowlisted studio files, license, and build marker. Keep that boundary rather than publishing archives or fixtures merely to give the browser another sample.

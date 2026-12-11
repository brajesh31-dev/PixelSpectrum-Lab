# API reference

All image functions use normalized finite real numeric arrays: H×W grayscale or H×W×3 RGB with values in [0,1]. Convert uint8 images using double(U)/255. Binary morphology additionally accepts logical masks. Use the repository root on the MATLAB/Octave search path. These are internal project interfaces, not a stable external API.

| Function | Parameters and return |
|---|---|
| pixelspectrum.sample(h,w) | Deterministic RGB scene and binary region mask; default 128×160; dimensions 8–2048 |
| pixelspectrum.validate_image(I) | Rejects empty, nonnumeric, complex, nonfinite or out-of-domain arrays |
| pixelspectrum.basics(I,operation,parameter) | gray, binary threshold, rotate90 integer turns, resize [height,width] |
| pixelspectrum.enhance(I,operation,parameter) | log positive gain; gamma positive exponent; brightness offset; nonnegative contrast; grayscale equalize |
| pixelspectrum.gaussian(I,sigma,radius) | Filtered image and normalized square kernel; positive sigma, integer radius 1–32 |
| pixelspectrum.segment(I,threshold) | Binary Sobel mask and clipped magnitude; threshold in [0,1] |
| pixelspectrum.morphology(B,operation,radius) | Binary dilate, erode, open, close; square element radius 1–32 |
| pixelspectrum.frequency(I,cutoff,mode) | Raw reconstruction, normalized log spectrum, centered complex FFT; cutoff positive and at most .71 cycles/pixel; roundtrip, lowpass, highpass |
| pixelspectrum.color(I,operation) | RGB channels, HSV or luminance |
| pixelspectrum.compression(I,quality) | Report of actual encoded bytes, raw reference, ratios, JPEG MSE/PSNR and exact PNG flag; integer quality 1–100 |
| pixelspectrum.features(I,operation,T) | 1-based top-left row,column and SSD response for template; strongest location and response for Harris |
| run_lab() | Struct of procedural input and all core experiment outputs |

## Example

```matlab
[I, B] = pixelspectrum.sample(97, 121);
G = pixelspectrum.basics(I, 'gray');
[A, K] = pixelspectrum.gaussian(G, .7, 5);
[Y, S] = pixelspectrum.frequency(G, .15, 'roundtrip');
err = max(abs(G(:) - Y(:)));
assert(err < 1e-12);
report = pixelspectrum.compression(I, 90);
disp(report);
```

Return values are not all display-ready: high-pass reconstruction can be signed, frequency data can be complex, and Harris/SSD responses have their own ranges. Do not clip those arrays before computing numerical errors. A feature coordinate is not a class label or confidence score. See [architecture](ARCHITECTURE.md), [algorithms](ALGORITHMS.md) and [testing](TESTING.md).

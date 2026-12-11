# Mathematical methods

## 1. Fundamentals and enhancement

Grayscale luminance uses 0.2989R + 0.5870G + 0.1141B. Thresholding produces a binary mask. Nearest-neighbor resizing chooses existing samples and rotation uses integer quarter turns. Log normalization maps a fixed intensity domain using log(1+kI)/log(1+k), with k>0. Gamma uses I^gamma; brightness adds an offset, contrast scales about 0.5. Equalization uses a grayscale cumulative histogram, subtracts the first occupied cumulative count, and preserves a constant image.

## 2. Spatial filtering and segmentation

A Gaussian kernel assigns weights proportional to exp(-(x²+y²)/(2 sigma²)), divided by their sum. Replicated borders preserve constant inputs. Comparing two sigma values on an impulse distinguishes kernel shape and verifies unit mass. Sobel uses horizontal and vertical finite differences; magnitude and a threshold produce a binary edge mask. This is not Canny or watershed segmentation.

## 3. Morphology

For a binary image and square window, dilation is true if any covered sample is true and erosion is true if all samples are true. Outside pixels are zero. Opening applies erosion then dilation; closing applies dilation then erosion. The single-pixel fixture should dilate to nine pixels at radius one and return to one after erosion away from boundaries.

## 4. Fourier analysis

The centered spectrum is fftshift(fft2(G)); apply a radial mask and reconstruct with real(ifft2(ifftshift(F.*H))). The inverse shift is crucial for odd dimensions. Centered frequency bins are integer indices divided by image height and width. Low-pass and complementary high-pass reconstructions sum to the original within floating-point tolerance. Display spectrum uses log1p magnitude and divides by its maximum only if nonzero. Round-trip error is measured before any clipping.

## 5. Color, compression and quality

RGB channels and HSV are reversible representations subject to floating-point accuracy. PNG and JPEG are encoded using imwrite; the file sizes include headers. Raw reference bytes equal the element count of the quantized uint8 image. The ratio is raw/encoded, not a theoretical compression guarantee. JPEG MSE averages squared normalized sample differences, and PSNR is 10 log10(1/MSE), infinity for exact reconstruction. Codec implementation and content affect sizes.

## 6. Features

Valid-window SSD minimizes the sum of squared differences between each candidate patch and the template. Convolution with the rotated template computes cross-correlation; tiny negative floating-point residuals are clamped. Return coordinates are 1-based row,column in MATLAB/Octave. Harris combines smoothed squared gradients through det(M)-0.04 trace(M)^2. The result is a response field and a strongest coordinate, not a full descriptor matcher.

The JavaScript showcase independently implements selected versions on a 128×128 grid. Its matching patch is sampled from the input and ties select the first row-major window, so coordinates and behavior differ from the numerical package. See [browser guide](BROWSER_STUDIO.md) and [verification](TESTING.md).

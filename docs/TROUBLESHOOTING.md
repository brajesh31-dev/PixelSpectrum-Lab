# Troubleshooting

| Symptom | Check |
|---|---|
| Package not found | Run from repository root and add the root to the MATLAB/Octave path |
| Image validation error | Supply finite numeric grayscale/RGB values in [0,1]; convert uint8 with double(U)/255 |
| FFT output contains negatives | Signed high-pass reconstruction is intentional; clip only for display |
| Gaussian comparison differs at borders | Replicated borders are used in this implementation |
| Codec error | Verify imwrite/imread support for PNG and JPEG in the installed runtime; no sample downloads are necessary |
| Compression ratio below 1 | Small encoded files may have headers larger than the raw sample savings |
| Template coordinates differ | MATLAB uses 1-based row,column and column-major ties; browser uses zero-based x,y and row-major ties |
| Browser modules fail from file:// | Serve through loopback HTTP, not by opening the HTML file directly |
| Input rejected | Check allowed file type, 8 MB limit and decoded dimensions |
| Pages fails or is absent | Set the Pages source to GitHub Actions, then run the gated workflow on main |
| CI fails | Inspect the first failing assertion, runtime version and exact SHA; do not bypass gates |

See [setup](INSTALLATION.md), [architecture](ARCHITECTURE.md), and [testing](TESTING.md).

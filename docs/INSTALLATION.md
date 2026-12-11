# Installation and setup

Clone https://github.com/brajesh31-dev/PixelSpectrum-Lab.git and change to the repository root. The lab is MATLAB-first and uses base numeric functions plus built-in image codecs. No supplied archive, toolbox installation, sample download or remote service is needed for its procedural experiments.

## GNU Octave

Install GNU Octave from your supported distribution. On Ubuntu the CI runner uses apt-get install --no-install-recommends octave. From the repository root:

```sh
octave --no-gui --quiet --eval "addpath('tests'); run_tests();"
octave --no-gui --quiet --eval "r=run_lab(); disp(r.compression);"
```

The first numerical checkpoint executed successfully in GNU Octave 11.1.0. OS codec support can differ. Do not infer MATLAB execution from Octave success.

## MATLAB

In an installed MATLAB session, set the current folder to the repository root and run:

```matlab
addpath('tests');
run_tests();
results = run_lab();
disp(results.compression);
```

The source is designed for MATLAB package/function conventions, but has not yet been executed under licensed MATLAB. Report any compatibility failures with the exact release and operating system. No license key is included.

## Browser

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/web/. Choose an experiment, adjust the parameter and press Run experiment. The default scene is procedural; optional local PNG/JPEG/WebP files are limited to 8 MB and decoded dimensions of 4096 per axis. Decoding precedes the dimension check; the size limit does not guarantee decoder resource safety. Use trusted images. Export creates a PNG of the processed preview. There is no automatic upload, persistence or export.

For staged Pages tests see [testing](TESTING.md). The independent browser is not a MATLAB runtime.

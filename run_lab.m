function results=run_lab()
% No display, files or external data required. Returns numerical results.
[I,B]=pixelspectrum.sample();
results.original=I;
results.gray=pixelspectrum.basics(I,'gray');
results.log=pixelspectrum.enhance(I,'log',9);
results.gaussian_narrow=pixelspectrum.gaussian(I,.7,5);
results.gaussian_wide=pixelspectrum.gaussian(I,1.8,5);
results.edges=pixelspectrum.segment(I,.2);
results.morphology=pixelspectrum.morphology(B,'close',1);
[results.reconstruction,results.spectrum]=pixelspectrum.frequency(I,.15,'roundtrip');
results.hsv=pixelspectrum.color(I,'hsv');
results.compression=pixelspectrum.compression(I,60);
T=results.gray(15:25,20:33);
[results.match,results.match_cost]=pixelspectrum.features(results.gray,'template',T);
end

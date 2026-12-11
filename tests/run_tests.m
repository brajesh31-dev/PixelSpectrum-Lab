function run_tests()
% Execute in MATLAB or GNU Octave; no toolbox, archive or network required.
root=fileparts(fileparts(mfilename('fullpath'))); addpath(root);
[I,B]=pixelspectrum.sample(97,121);
G=pixelspectrum.basics(I,'gray');
assert(isequal(size(I),[97,121,3]) && isequal(size(G),[97,121]));
assert(isequal(I,pixelspectrum.sample(97,121)));
assert(isequal(size(pixelspectrum.basics(I,'resize',[32,48])),[32,48,3]));
assert(isequal(pixelspectrum.basics(pixelspectrum.basics(I,'rotate90',1),'rotate90',3),I));
assert(isequal(pixelspectrum.basics(G,'binary',.4),G>=.4));
fprintf('PASS fundamentals and procedural fixture\n');

% Fixed-domain normalization includes black, white and constant cases.
L=pixelspectrum.enhance([0,.25,.5,1],'log',9);
assert(all(isfinite(L)) && L(1)==0 && abs(L(end)-1)<1e-14);
assert(all(diff(L)>0) && abs(L(3)-log(5.5)/log(10))<1e-14);
Z=pixelspectrum.enhance(zeros(5),'log',9); assert(all(Z(:)==0)); 
C=pixelspectrum.enhance(ones(4)*.4,'equalize');
assert(max(abs(C(:)-.4))<1e-14);
assert(abs(pixelspectrum.enhance(.25,'gamma',2)-.0625)<1e-14);
fprintf('PASS log normalization and intensity transforms\n');

imp=zeros(41);imp(21,21)=1;
[A,K1]=pixelspectrum.gaussian(imp,.7,5);
[D,K2]=pixelspectrum.gaussian(imp,1.8,5);
assert(abs(sum(K1(:))-1)<1e-12 && abs(sum(K2(:))-1)<1e-12);
assert(A(21,21)>D(21,21) && norm(A-D,'fro')>.01);
assert(abs(sum(A(:))-1)<1e-12 && abs(sum(D(:))-1)<1e-12);
C=pixelspectrum.gaussian(ones(8)*.4,1.5,3);assert(max(abs(C(:)-.4))<1e-12);
fprintf('PASS distinct Gaussian comparison, kernel mass, constant borders\n');

step=zeros(32);step(:,17:end)=1;
[E,M]=pixelspectrum.segment(step,.5);
assert(any(E(:,16)) && any(E(:,17)) && ~any(E(:,1)));
assert(isequal(size(M),size(step)));
fprintf('PASS Sobel segmentation\n');

P=zeros(11);P(6,6)=1;
D=pixelspectrum.morphology(P,'dilate',1);assert(nnz(D)==9);
assert(isequal(pixelspectrum.morphology(D,'erode',1),logical(P)));
assert(nnz(pixelspectrum.morphology(P,'open',1))==0);
assert(nnz(pixelspectrum.morphology(B,'dilate',1))>=nnz(B));
fprintf('PASS binary morphology\n');

for dims=[32,31,97;48,47,121]
    R=pixelspectrum.sample(dims(1),dims(2));
    X=pixelspectrum.basics(R,'gray');
    [Y,S]=pixelspectrum.frequency(X,.15,'roundtrip');
    err=max(abs(X(:)-Y(:)));
    assert(err<1e-12 && all(isfinite(S(:))));
    fprintf('PASS FFT round trip %dx%d max error %.3g\n',dims(1),dims(2),err);
end
[Z,S]=pixelspectrum.frequency(zeros(7,9),.15,'roundtrip');
assert(~any(Z(:)) && ~any(S(:)));
low=pixelspectrum.frequency(G,.1,'lowpass');high=pixelspectrum.frequency(G,.1,'highpass');
assert(max(abs(G(:)-low(:)-high(:)))<1e-12);

H=pixelspectrum.color(I,'hsv'); R=hsv2rgb(H);
assert(max(abs(I(:)-R(:)))<1e-12);
assert(isequal(pixelspectrum.color(I,'red'),I(:,:,1)));
fprintf('PASS RGB/HSV reconstruction\n');

% Compare actual encoded bytes, not nominal bits or raw array estimates.
q25=pixelspectrum.compression(I,25);q90=pixelspectrum.compression(I,90);
assert(q25.png_exact && q90.png_exact && q25.raw_bytes==numel(I));
assert(q25.png_bytes>0 && q25.jpeg_bytes>0 && q90.jpeg_bytes>0);
assert(q25.jpeg_ratio==q25.raw_bytes/q25.jpeg_bytes);
assert(q90.png_ratio==q90.raw_bytes/q90.png_bytes);
assert(q25.jpeg_mse>=0 && q90.jpeg_mse>=0);
assert(q25.jpeg_bytes~=q90.jpeg_bytes);
fprintf('PASS encoded bytes PNG=%d JPEG25=%d JPEG90=%d\n',q25.png_bytes,q25.jpeg_bytes,q90.jpeg_bytes);

% Non-symmetric pattern, unique match, 1-based top-left coordinates.
T=[.1 .2 .8;.3 .9 .4]; X=zeros(17,23); X(8:9,13:15)=T;
[p,R]=pixelspectrum.features(X,'template',T);
assert(isequal(p,[8,13]) && abs(R(8,13))<1e-12);
assert(isequal(size(R),[16,21]));
[p,R]=pixelspectrum.features(step,'harris');
assert(all(isfinite(R(:))) && numel(p)==2);
fprintf('PASS template matching and Harris response\n');
fprintf('ALL NUMERICAL REGRESSIONS PASSED\n');
end

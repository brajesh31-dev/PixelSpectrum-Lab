function O=morphology(B,operation,radius)
if nargin<3,radius=1;end
if ~ismatrix(B)||isempty(B)||~isreal(B)||any(~isfinite(B(:)))||any(B(:)~=0 & B(:)~=1)||~isscalar(radius)||~isfinite(radius)||radius<1||radius>32||radius~=fix(radius)
    error('Expected binary image and integer radius 1..32');
end
K=ones(2*radius+1);
switch operation
    case 'dilate', O=conv2(double(B),K,'same')>0;
    case 'erode', O=conv2(double(B),K,'same')==numel(K);
    case 'open', O=pixelspectrum.morphology(pixelspectrum.morphology(B,'erode',radius),'dilate',radius);
    case 'close', O=pixelspectrum.morphology(pixelspectrum.morphology(B,'dilate',radius),'erode',radius);
    otherwise, error('Unknown morphology operation');
end
end

function report=compression(I,quality)
pixelspectrum.validate_image(I);
if ~isscalar(quality)||~isfinite(quality)||quality<1||quality>100||quality~=fix(quality),error('Expected integer quality 1..100');end
U=uint8(round(double(I)*255));
folder=tempname; [ok,msg]=mkdir(folder); if ~ok,error('%s',msg);end
cleanup=onCleanup(@()rmdir(folder,'s'));
p=fullfile(folder,'sample.png'); j=fullfile(folder,'sample.jpg');
imwrite(U,p,'png'); imwrite(U,j,'jpg','Quality',quality);
a=dir(p); b=dir(j); P=imread(p); J=imread(j);
if ~isequal(size(U),size(P),size(J)),error('Unexpected codec shape');end
d=double(U)/255-double(J)/255;
report=struct('raw_bytes',numel(U),'png_bytes',a.bytes,'jpeg_bytes',b.bytes,...
    'png_ratio',numel(U)/a.bytes,'jpeg_ratio',numel(U)/b.bytes,...
    'jpeg_mse',mean(d(:).^2),'png_exact',isequal(U,P));
if report.jpeg_mse==0,report.jpeg_psnr=Inf;else,report.jpeg_psnr=10*log10(1/report.jpeg_mse);end
end

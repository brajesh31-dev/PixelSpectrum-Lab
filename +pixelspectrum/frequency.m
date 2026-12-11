function [O,S,F]=frequency(I,cutoff,mode)
if nargin<2,cutoff=.15;end
if nargin<3,mode='roundtrip';end
G=pixelspectrum.basics(I,'gray');
if ~isscalar(cutoff)||~isfinite(cutoff)||cutoff<=0||cutoff>.71,error('Invalid frequency cutoff');end
F=fftshift(fft2(G));
S=log1p(abs(F)); m=max(S(:)); if m>0,S=S/m;end
[h,w]=size(G);
[x,y]=meshgrid((-floor(w/2):ceil(w/2)-1)/w,(-floor(h/2):ceil(h/2)-1)/h);
switch mode
    case 'roundtrip', H=ones(h,w);
    case 'lowpass', H=double(hypot(x,y)<=cutoff);
    case 'highpass', H=double(hypot(x,y)>cutoff);
    otherwise,error('Unknown frequency operation');
end
O=real(ifft2(ifftshift(F.*H))); % raw reconstruction, not clipped
end

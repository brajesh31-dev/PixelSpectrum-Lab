function [I, mask] = sample(h,w)
% Original synthetic scene, no downloaded data or random state.
if nargin<1, h=128; end
if nargin<2, w=160; end
if ~isscalar(h)||~isscalar(w)||~isfinite(h)||~isfinite(w)||h<8||w<8||h>2048||w>2048||h~=fix(h)||w~=fix(w)
    error('pixelspectrum:size','Dimensions must be integers from 8 through 2048.');
end
[x,y]=meshgrid(linspace(0,1,w),linspace(0,1,h));
mask=(x-.31).^2+(y-.35).^2<.12^2;
rect=x>.59 & x<.86 & y>.46 & y<.79;
r=.12+.55*x+.2*mask;
g=.12+.55*y+.22*rect;
b=.20+.15*sin(12*pi*x).*cos(8*pi*y)+.35*mask;
I=min(1,max(0,cat(3,r,g,b)));
end

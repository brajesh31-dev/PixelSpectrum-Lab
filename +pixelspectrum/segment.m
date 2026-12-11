function [O, magnitude] = segment(I,threshold)
if nargin<2, threshold=.2; end
if ~isscalar(threshold)||~isfinite(threshold)||threshold<0||threshold>1, error('Invalid threshold'); end
G=pixelspectrum.basics(I,'gray');
r=[1,1:size(G,1),size(G,1)]; c=[1,1:size(G,2),size(G,2)];
P=G(r,c);
gx=conv2(P,[-1 0 1;-2 0 2;-1 0 1]/4,'valid');
gy=conv2(P,[-1 -2 -1;0 0 0;1 2 1]/4,'valid');
magnitude=min(1,hypot(gx,gy)); O=magnitude>=threshold;
end

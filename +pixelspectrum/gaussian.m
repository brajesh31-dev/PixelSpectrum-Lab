function [O,K] = gaussian(I,sigma,radius)
pixelspectrum.validate_image(I); I=double(I);
if ~isscalar(sigma)||~isfinite(sigma)||sigma<=0||~isscalar(radius)||~isfinite(radius)||radius<1||radius>32||radius~=fix(radius)
    error('Invalid Gaussian parameters');
end
[x,y]=meshgrid(-radius:radius); K=exp(-.5*((x/sigma).^2+(y/sigma).^2)); K=K/sum(K(:));
r=[ones(1,radius),1:size(I,1),size(I,1)*ones(1,radius)];
c=[ones(1,radius),1:size(I,2),size(I,2)*ones(1,radius)];
O=zeros(size(I));
for k=1:size(I,3), O(:,:,k)=conv2(I(r,c,k),K,'valid'); end
O=min(1,max(0,O));
end

function validate_image(I)
% Images use finite real double values in [0,1], gray or RGB.
if ~isnumeric(I) || ~isreal(I) || isempty(I) || ndims(I)>3 || ...
        ~(size(I,3)==1 || size(I,3)==3) || any(~isfinite(I(:))) || ...
        any(I(:)<0) || any(I(:)>1)
    error('pixelspectrum:image','Expected a finite real grayscale or RGB image in [0,1].');
end
end

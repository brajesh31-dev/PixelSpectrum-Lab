function O=color(I,operation)
pixelspectrum.validate_image(I); I=double(I);
if size(I,3)~=3,error('Expected RGB');end
switch operation
    case 'hsv', O=rgb2hsv(I);
    case 'red', O=I(:,:,1);
    case 'green', O=I(:,:,2);
    case 'blue', O=I(:,:,3);
    case 'luminance', O=pixelspectrum.basics(I,'gray');
    otherwise,error('Unknown color operation');
end
end

function O = basics(I, operation, parameter)
pixelspectrum.validate_image(I); I=double(I);
if nargin<3, parameter=[]; end
switch operation
    case 'gray'
        if size(I,3)==1, O=I; else, O=.2989*I(:,:,1)+.5870*I(:,:,2)+.1141*I(:,:,3); end
    case 'binary'
        if isempty(parameter), parameter=.5; end
        if ~isscalar(parameter)||~isfinite(parameter)||parameter<0||parameter>1, error('Invalid threshold'); end
        O=pixelspectrum.basics(I,'gray')>=parameter;
    case 'rotate90'
        if isempty(parameter), parameter=1; end
        if ~isscalar(parameter)||~isfinite(parameter)||parameter~=fix(parameter), error('Expected integer quarter turns'); end
        O=rot90(I,parameter);
    case 'resize'
        if numel(parameter)~=2||any(~isfinite(parameter))||any(parameter<1)||any(parameter>2048)||any(parameter~=fix(parameter)), error('Invalid output size'); end
        rows=round(linspace(1,size(I,1),parameter(1)));
        cols=round(linspace(1,size(I,2),parameter(2)));
        O=I(rows,cols,:);
    otherwise
        error('Unknown basic operation');
end
end

function O = enhance(I, operation, parameter)
pixelspectrum.validate_image(I); I=double(I);
if nargin<3, parameter=1; end
if ~isscalar(parameter)||~isfinite(parameter), error('Expected finite scalar'); end
switch operation
    case 'log'
        % Fixed domain normalization: maps 0 to 0, 1 to 1, no max division.
        if parameter<=0, error('Log gain must be positive'); end
        O=log1p(parameter*I)/log1p(parameter);
    case 'gamma'
        if parameter<=0, error('Gamma must be positive'); end
        O=I.^parameter;
    case 'brightness'
        O=min(1,max(0,I+parameter));
    case 'contrast'
        if parameter<0, error('Contrast must be nonnegative'); end
        O=min(1,max(0,(I-.5)*parameter+.5));
    case 'equalize'
        G=pixelspectrum.basics(I,'gray');
        b=round(G*255)+1; counts=accumarray(b(:),1,[256,1]); c=cumsum(counts);
        first=find(counts,1);
        if c(end)==c(first), O=G; else, O=reshape(max(0,(c(b(:))-c(first))/(c(end)-c(first))),size(G)); end
    otherwise
        error('Unknown enhancement operation');
end
end

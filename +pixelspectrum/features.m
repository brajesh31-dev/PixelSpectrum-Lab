function [position,response]=features(I,operation,T)
G=pixelspectrum.basics(I,'gray');
switch operation
    case 'template'
        T=pixelspectrum.basics(T,'gray');
        if any(size(T)>size(G)),error('Template exceeds image');end
        % Sum of squared differences for valid windows; row and column are 1-based.
        response=conv2(G.^2,ones(size(T)),'valid')-2*conv2(G,rot90(T,2),'valid')+sum(T(:).^2);
        response=max(0,response);
        [~,idx]=min(response(:)); [r,c]=ind2sub(size(response),idx); position=[r,c];
    case 'harris'
        gx=conv2(G,[-1 0 1]/2,'same');gy=conv2(G,[-1;0;1]/2,'same');
        K=ones(3)/9;
        a=conv2(gx.^2,K,'same');b=conv2(gy.^2,K,'same');c=conv2(gx.*gy,K,'same');
        response=a.*b-c.^2-.04*(a+b).^2;
        response([1,end],:)=0;response(:,[1,end])=0;
        [~,idx]=max(response(:));[r,c]=ind2sub(size(response),idx);position=[r,c];
    otherwise,error('Unknown feature operation');
end
end

export const N=128;
export const clamp=x=>Math.min(1,Math.max(0,x));
export function sample(){
  const a=new Float64Array(N*N*3);
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){
    const u=x/(N-1),v=y/(N-1),m=(u-.31)**2+(v-.35)**2<.12**2?1:0,r=u>.59&&u<.86&&v>.46&&v<.79?1:0,i=(y*N+x)*3;
    a[i]=clamp(.12+.55*u+.2*m);a[i+1]=clamp(.12+.55*v+.22*r);a[i+2]=clamp(.20+.15*Math.sin(12*Math.PI*u)*Math.cos(8*Math.PI*v)+.35*m);
  }return a;
}
export function gray(a){const g=new Float64Array(N*N);for(let i=0;i<g.length;i++)g[i]=.2989*a[3*i]+.587*a[3*i+1]+.1141*a[3*i+2];return g;}
export function rgb(g){const a=new Float64Array(g.length*3);for(let i=0;i<g.length;i++)a.fill(clamp(g[i]),i*3,i*3+3);return a;}
export function gaussian(a,sigma){
  const r=5,k=Array.from({length:2*r+1},(_,i)=>Math.exp(-.5*((i-r)/sigma)**2));const s=k.reduce((x,y)=>x+y,0);const t=new Float64Array(a.length),o=new Float64Array(a.length);
  const bound=x=>Math.max(0,Math.min(N-1,x));
  for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(let c=0;c<3;c++)for(let j=-r;j<=r;j++)t[(y*N+x)*3+c]+=a[(y*N+bound(x+j))*3+c]*k[j+r]/s;
  for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(let c=0;c<3;c++)for(let j=-r;j<=r;j++)o[(y*N+x)*3+c]+=t[(bound(y+j)*N+x)*3+c]*k[j+r]/s;
  return o;
}
export function spatial(g,kind,t){
  const o=new Float64Array(N*N),get=(x,y)=>g[Math.max(0,Math.min(N-1,y))*N+Math.max(0,Math.min(N-1,x))];
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){
    if(kind==="sobel"){
      const gx=(get(x+1,y-1)+2*get(x+1,y)+get(x+1,y+1)-get(x-1,y-1)-2*get(x-1,y)-get(x-1,y+1))/4;
      const gy=(get(x-1,y+1)+2*get(x,y+1)+get(x+1,y+1)-get(x-1,y-1)-2*get(x,y-1)-get(x+1,y-1))/4;
      o[y*N+x]=Math.hypot(gx,gy)>=t?1:0;
    }else{
      let n=0;for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++)if(x+i>=0&&x+i<N&&y+j>=0&&y+j<N&&get(x+i,y+j)>=t)n++;
      o[y*N+x]=kind==="dilate"?Number(n>0):Number(n===9);
    }
  }return o;
}
function fft(re,im,inverse){
  const n=re.length;
  for(let i=1,j=0;i<n;i++){let bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
  for(let len=2;len<=n;len*=2){const a=(inverse?2:-2)*Math.PI/len;
    for(let j=0;j<len/2;j++){const wr=Math.cos(a*j),wi=Math.sin(a*j);for(let i=j;i<n;i+=len){const k=i+len/2,tr=wr*re[k]-wi*im[k],ti=wr*im[k]+wi*re[k];re[k]=re[i]-tr;im[k]=im[i]-ti;re[i]+=tr;im[i]+=ti;}}
  }
  if(inverse)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n;}
}
function fft2(re,im,inverse){
  for(let y=0;y<N;y++)fft(re.subarray(y*N,(y+1)*N),im.subarray(y*N,(y+1)*N),inverse);
  const r=new Float64Array(N),q=new Float64Array(N);
  for(let x=0;x<N;x++){for(let y=0;y<N;y++){r[y]=re[y*N+x];q[y]=im[y*N+x];}fft(r,q,inverse);for(let y=0;y<N;y++){re[y*N+x]=r[y];im[y*N+x]=q[y];}}
}
export function frequency(g,kind,cutoff){
  const re=g.slice(),im=new Float64Array(g.length);fft2(re,im,false);
  if(kind==="spectrum"){const o=new Float64Array(g.length);let max=0;for(let y=0;y<N;y++)for(let x=0;x<N;x++){const j=y*N+x,i=((y+N/2)%N)*N+(x+N/2)%N;o[i]=Math.log1p(Math.hypot(re[j],im[j]));max=Math.max(max,o[i]);}return max?o.map(v=>v/max):o;}
  if(kind==="lowpass")for(let y=0;y<N;y++)for(let x=0;x<N;x++)if(Math.hypot(Math.min(x,N-x)/N,Math.min(y,N-y)/N)>cutoff){re[y*N+x]=0;im[y*N+x]=0;}
  fft2(re,im,true);return re;
}
export function match(g){
  const n=9,sx=39,sy=44;let best=Infinity,bx=0,by=0;
  for(let y=0;y<=N-n;y++)for(let x=0;x<=N-n;x++){
    let cost=0;for(let j=0;j<n;j++)for(let i=0;i<n;i++)cost+=(g[(y+j)*N+x+i]-g[(sy+j)*N+sx+i])**2;
    if(cost<best){best=cost;bx=x;by=y;}
  }return {x:bx,y:by,size:n,cost:best,sourceX:sx,sourceY:sy};
}
export function mse(a,b){let sum=0;for(let i=0;i<a.length;i++)sum+=(a[i]-b[i])**2;return sum/a.length;}

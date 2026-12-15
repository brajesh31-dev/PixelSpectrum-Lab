import {N,clamp,sample,gray,rgb,gaussian,spatial,frequency,match,mse} from "./algorithms.js";
const $=id=>document.getElementById(id);
const input=$("original"),output=$("processed"),second=$("secondary");
let source=sample(),revision=0,loadId=0;
const status=s=>{$("status").textContent=s;};
function paint(canvas,a,box=null){
  const ctx=canvas.getContext("2d"),image=ctx.createImageData(N,N);
  for(let i=0;i<N*N;i++){for(let c=0;c<3;c++)image.data[4*i+c]=Math.round(255*clamp(a[3*i+c]));image.data[4*i+3]=255;}
  ctx.putImageData(image,0,0);
  if(box){ctx.strokeStyle="#fff";ctx.lineWidth=1;ctx.strokeRect(box.x+.5,box.y+.5,box.size-1,box.size-1);}
}
function pixels(canvas){const d=canvas.getContext("2d").getImageData(0,0,N,N).data,a=new Float64Array(N*N*3);for(let i=0;i<N*N;i++)for(let c=0;c<3;c++)a[i*3+c]=d[i*4+c]/255;return a;}
function encode(canvas,type,quality){return new Promise((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject(Error("Encoder unavailable")),type,quality));}
function histogram(a){
  const counts=new Uint32Array(256),g=gray(a);
  for(const v of g)counts[Math.round(clamp(v)*255)]++;
  const c=$("histogram"),ctx=c.getContext("2d"),max=Math.max(...counts);
  ctx.clearRect(0,0,c.width,c.height);ctx.fillStyle="#a5b4fc";
  for(let i=0;i<256;i++)ctx.fillRect(i,80-counts[i]*78/max,1,counts[i]*78/max);
  $("histogram-summary").textContent="Grayscale histogram: "+g.length+" pixels; mean intensity "+(g.reduce((x,y)=>x+y,0)/g.length).toFixed(4)+".";
}
function controls(){
  const op=$("operation").value,p=Number($("parameter").value);
  const uses=["log","gamma","gaussian","threshold","sobel","dilate","erode","lowpass","compression"].includes(op);
  $("parameter").disabled=!uses;
  $("value").textContent=uses?({log:"gain "+(p/5).toFixed(1),gamma:"gamma "+(p/25).toFixed(2),gaussian:"sigma "+(.3+p/35).toFixed(2),lowpass:"cutoff "+(p/200).toFixed(3),compression:"quality "+p}[op]??"threshold "+(p/100).toFixed(2)):"Not used";
}
async function run(){
  const ticket=++revision,op=$("operation").value,p=Number($("parameter").value);
  const a=source.slice(),g=gray(a);let o=a.slice(),detail="",box=null;
  controls();$("apply").disabled=true;$("export").disabled=true;$("comparison").hidden=true;
  $("experiment").textContent=$("operation").selectedOptions[0].textContent;
  status("Processing…");paint(input,a);
  try{
    switch(op){
      case "gray":o=rgb(g);break;
      case "rotate":for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(let c=0;c<3;c++)o[(x*N+N-1-y)*3+c]=a[(y*N+x)*3+c];break;
      case "log":{const k=p/5;o=a.map(v=>Math.log1p(k*v)/Math.log1p(k));detail="Fixed [0,1] normalization.";break;}
      case "gamma":o=a.map(v=>v**(p/25));break;
      case "gaussian":{const sigma=.3+p/35;o=gaussian(a,sigma);const wider=gaussian(a,sigma+1);paint(second,wider);$("comparison").hidden=false;detail="Two sigmas: "+sigma.toFixed(2)+" and "+(sigma+1).toFixed(2)+"; comparison MSE "+mse(o,wider).toExponential(4)+".";break;}
      case "threshold":o=rgb(g.map(v=>Number(v>=p/100)));break;
      case "sobel":case "dilate":case "erode":o=rgb(spatial(g,op,p/100));break;
      case "spectrum":case "roundtrip":case "lowpass":{const f=frequency(g,op,p/200);o=rgb(f);if(op==="roundtrip"){let error=0;for(let i=0;i<g.length;i++)error=Math.max(error,Math.abs(g[i]-f[i]));detail="Unclipped FFT round-trip maximum error: "+error.toExponential(4)+".";}break;}
      case "red":case "green":case "blue":{const c=["red","green","blue"].indexOf(op);o=rgb(g.map((_,i)=>a[i*3+c]));break;}
      case "template":{const m=match(g);box=m;o=rgb(g);detail="Best match (zero-based x,y): "+m.x+", "+m.y+"; SSD "+m.cost.toExponential(3)+". Template sampled from input at "+m.sourceX+", "+m.sourceY+"; ties choose first row-major window.";break;}
      case "compression":{
        const png=await encode(input,"image/png"),jpg=await encode(input,"image/jpeg",p/100);
        if(ticket!==revision)return;
        if(jpg.type!=="image/jpeg")throw Error("JPEG encoder unavailable");
        const bitmap=await createImageBitmap(jpg);
        try{if(ticket!==revision)return;output.getContext("2d").drawImage(bitmap,0,0,N,N);o=pixels(output);}finally{bitmap.close();}
        const raw=N*N*3;
        detail="Encoded PNG: "+png.size+" bytes; JPEG: "+jpg.size+" bytes; raw RGB reference: "+raw+" bytes; JPEG ratio "+(raw/jpg.size).toFixed(2)+":1.";
        break;
      }
      default:throw Error("Unknown experiment");
    }
    if(ticket!==revision)return;
    paint(output,o,box);histogram(o);
    $("metrics").textContent=(detail?detail+" ":"")+"RGB mean squared difference versus input: "+mse(a,o).toExponential(4)+".";
    status("Experiment complete.");
  }catch(error){if(ticket===revision){status("Experiment failed: "+error.message);$("metrics").textContent="No valid result.";}}
  finally{if(ticket===revision){$("apply").disabled=false;$("export").disabled=$("status").textContent.startsWith("Experiment failed");}}
}
$("operation").addEventListener("change",run);
$("parameter").addEventListener("input",controls);
$("apply").addEventListener("click",run);
$("sample").onclick=()=>{loadId++;source=sample();$("upload").value="";run();};
$("upload").onchange=async()=>{
  const ticket=++loadId,file=$("upload").files[0];if(!file)return;
  if(!["image/png","image/jpeg","image/webp"].includes(file.type)||file.size>8*1024*1024){status("Choose a PNG, JPEG or WebP file no larger than 8 MB.");return;}
  status("Decoding local image…");
  try{
    const b=await createImageBitmap(file);
    try{
      if(ticket!==loadId)return;
      if(b.width>4096||b.height>4096)throw Error("Image dimensions exceed 4096 pixels.");
      const c=document.createElement("canvas");c.width=c.height=N;const ctx=c.getContext("2d");
      ctx.fillStyle="#fff";ctx.fillRect(0,0,N,N);ctx.drawImage(b,0,0,N,N);source=pixels(c);
    }finally{b.close();}
    run();
  }catch(e){if(ticket===loadId)status("Local image rejected: "+e.message);}
};
$("export").onclick=async()=>{
  const exportedRevision=revision,exportedSource=loadId;
  const announce=message=>{
    // Encoding is asynchronous. An explicit old download still completes,
    // but it cannot overwrite the status for a newer image or experiment.
    if(exportedRevision===revision&&exportedSource===loadId)status(message);
  };
  try{
    const blob=await encode(output,"image/png"),url=URL.createObjectURL(blob);
    const link=document.createElement("a");
    link.href=url;link.download="pixelspectrum-result.png";link.click();
    setTimeout(()=>URL.revokeObjectURL(url),3000);
    announce("Processed PNG exported.");
  }catch(error){announce("Export failed: "+error.message);}
};
run();

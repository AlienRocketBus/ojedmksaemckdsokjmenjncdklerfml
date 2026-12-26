const fs=require('fs');const D=require('docx');
const [,,src,out]=process.argv;const L=fs.readFileSync(src,'utf8').split('\n');
const F={ascii:'Times New Roman',hAnsi:'Times New Roman',eastAsia:'宋体'},H={ascii:'Arial',hAnsi:'Arial',eastAsia:'黑体'};
const runs=(t,o={})=>t.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(x=>x.startsWith('**')?new D.TextRun({text:x.slice(2,-2),bold:true,font:H,size:o.size||24}):new D.TextRun({text:x,font:F,size:o.size||24}));
const kids=[];let rows=[];
const flush=()=>{if(!rows.length)return;const W=[1000,5800,1500];
 kids.push(new D.Table({width:{size:8300,type:D.WidthType.DXA},columnWidths:W,rows:rows.map((r,i)=>new D.TableRow({tableHeader:i==0,cantSplit:true,children:r.map((c,j)=>new D.TableCell({width:{size:W[j],type:D.WidthType.DXA},margins:{top:60,bottom:60,left:120,right:120},shading:i==0?{type:D.ShadingType.CLEAR,fill:'EDEDED'}:undefined,children:[new D.Paragraph({alignment:j==1?D.AlignmentType.LEFT:D.AlignmentType.CENTER,keepNext:i<rows.length-1,children:[new D.TextRun({text:c,font:i==0?H:F,bold:i==0,size:22})]})]}))}))}));
 kids.push(new D.Paragraph({spacing:{after:80},children:[]}));rows=[];};
for(const l of L){
 if(l.startsWith('|')){if(/^\|[-|]+\|$/.test(l))continue;rows.push(l.split('|').slice(1,-1).map(x=>x.trim()));continue;}
 flush(); if(!l.trim())continue;
 if(l.startsWith('# '))kids.push(new D.Paragraph({heading:D.HeadingLevel.TITLE,children:[new D.TextRun({text:l.slice(2)})]}));
 else if(l.startsWith('## '))kids.push(new D.Paragraph({heading:D.HeadingLevel.HEADING_1,children:[new D.TextRun({text:l.slice(3)})]}));
 else if(l.startsWith('### '))kids.push(new D.Paragraph({heading:D.HeadingLevel.HEADING_2,children:[new D.TextRun({text:l.slice(4)})]}));
 else if(l.startsWith('> '))kids.push(new D.Paragraph({alignment:D.AlignmentType.CENTER,spacing:{after:240},children:runs(l.slice(2),{size:22})}));
 else if(/^\d\. /.test(l))kids.push(new D.Paragraph({numbering:{reference:'n',level:0},spacing:{line:400,after:40},children:runs(l.replace(/^\d\. /,''))}));
 else kids.push(new D.Paragraph({indent:{firstLine:480},spacing:{line:400,after:100},children:runs(l)}));
}
flush();
const hs=(s,b,a)=>({run:{font:H,size:s,bold:true,color:'000000'},paragraph:{spacing:{before:b,after:a},keepNext:true}});
const doc=new D.Document({styles:{default:{document:{run:{font:F,size:24}},title:{run:{font:H,size:36,bold:true},paragraph:{alignment:D.AlignmentType.CENTER,spacing:{before:0,after:160},keepNext:true}},heading1:hs(30,360,140),heading2:hs(26,240,100)}},
 numbering:{config:[{reference:'n',levels:[{level:0,format:D.LevelFormat.DECIMAL,text:'%1.',alignment:D.AlignmentType.LEFT,style:{paragraph:{indent:{left:840,hanging:360}}}}]}]},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1440,bottom:1440,left:1800,right:1800}}},footers:{default:new D.Footer({children:[new D.Paragraph({alignment:D.AlignmentType.CENTER,children:[new D.TextRun({children:[D.PageNumber.CURRENT],size:18})]})]})},children:kids}]});
D.Packer.toBuffer(doc).then(b=>fs.writeFileSync(out,b));

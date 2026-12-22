// node dry.js 剧本 args.json ：拿假助手把剧本从头跑到尾，看分工齐不齐、环停不停
const fs=require('fs');const [,,f,af]=process.argv
let src=fs.readFileSync(f,'utf8').replace(/^export const meta/,'const meta')
const args=JSON.parse(fs.readFileSync(af,'utf8'));let n=0;const labs=[];const bad=[]
const gen=(sc,lab)=>{ if(!sc) return 'x'
  if(sc.enum) return sc.enum[0]
  if(sc.type==='object'){const o={};for(const k in sc.properties)o[k]=gen(sc.properties[k],lab);return o}
  if(sc.type==='array') return [gen(sc.items,lab)]
  if(sc.type==='integer') return 64
  if(sc.type==='boolean') return true
  return 'x' }
let ver=0
const agent=async(p,o={})=>{n++;labs.push(`${o.phase}|${o.label}`);if(/undefined|\[object Object\]|NaN/.test(p))bad.push([o.label,p.match(/.{40}(undefined|\[object Object\]|NaN).{40}/s)?.[0]])
  if(process.env.SHOW&&o.label===process.env.SHOW)console.log(p)
  let r=gen(o.schema,o.label)
  if(/归病根/.test(o.label)) r={groups:[{title:'t',holes:args.holes?args.holes.map((_,i)=>i+1):[1,2],roots:[{name:'x',holes:[1],size:'重造',chapters:[3],why:'w'}]}]}
  if(/拆\d/.test(o.label)) r={read:'x',problems:(++ver%7===0)?[{patch:0,severity:'必须改',problem:'x',evidence:'',suggest:''}]:[]}
  if(/合成一/.test(o.label)) r={ok:true,dir:'d',touched:[3,40,170,288],chapters:['a'],changes:['改动_1.md','改动_2.md'],rulings:''}
  if(/复核/.test(o.label)) r={verdicts:[{ids:[...p.matchAll(/"id":(\d+)/g)].map(m=>+m[1]),ch:64,verdict:(ver++%3)?'真·软伤':'真·硬伤',reason:'',original:'',replacement:'',checked:''}]}
  if(process.env.DROP&&new RegExp(process.env.DROP).test(o.label)) return null
  return r}
const parallel=async t=>Promise.all(t.map(async x=>{try{return await x()}catch(e){return null}}))
const pipeline=async(it,...st)=>Promise.all(it.map(async(x,i)=>{let r=x;for(const s of st)r=await s(r,x,i);return r}))
const AF=Object.getPrototypeOf(async function(){}).constructor
new AF('args','agent','parallel','pipeline','log','phase','budget','workflow',src)(args,agent,parallel,pipeline,m=>console.log('·',m),()=>{},{total:null},null).then(r=>{const by={};labs.forEach(l=>{const k=l.split('|')[0];by[k]=(by[k]||0)+1});console.log('助手',n,by);console.log('带病的话',bad.length,bad.slice(0,3));console.log(JSON.stringify(r).slice(0,300))}).catch(e=>{console.log('坏',e.stack.slice(0,600))})

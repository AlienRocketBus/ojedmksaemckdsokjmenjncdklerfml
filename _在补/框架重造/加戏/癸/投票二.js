export const meta = {
  name: 'vol1-second-vote',
  description: '二十处改法各有道理的，九个人一块儿投票定',
  phases: [{ title: '投' }, { title: '再投' }],
}
const B = '/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/加戏/癸'
const WHO = [
 ['卖断货的探险小说家','你只问一句：哪一样叫人更放不下。'],
 ['拍过大片的编剧','你管画面跟节奏：哪一样演出来最漂亮、最干净。'],
 ['最难伺候的审稿人','你管前后合不合、会不会生出新窟窿。'],
 ['说书先生','你坐在台上，想着台下听到这儿是鼓掌还是嘘。'],
 ['手机上追书的小伙','你花钱追更，爽不爽、想不想点下一章，一翻就知道。'],
 ['专写人情的老作家','你管人味：哪一样叫人疼、叫人笑、叫人记得住这个人。'],
 ['悬疑杂志主编','你见过几千篇稿子，套路一眼认得，最恨俗套跟煽情。'],
 ['干过井下的老矿工，爱看书','你管真不真：这么干活、这么说话，信不信。'],
 ['中学语文老师','你管松紧：前后三四章挨着看，是不是太满、太紧、一个味儿。'],
]
const S = {type:'object',required:['votes'],properties:{votes:{type:'array',items:{type:'object',required:['q','pick','why'],properties:{q:{type:'integer'},pick:{type:'string',description:'A/B/C，或 X=自己写一样更好的'},why:{type:'string'},better:{type:'string',description:'要是在选中的那一样上还能再拧好一点，写出来，写到拿着就能用'}}}}}}
const base = (k,w) => `你是${k}。${w}
一部探险小说的第一卷，四十八章，正往满分里磨。规矩：绝对好看，张力足又不是一直绷着，前后严丝合缝，不俗套，不煽情，不替读者说破。
先读：① ${B}/总谱二.md（整卷的走法，从头读完；一次 cat 不完就分段读）；② ${B}/合议/题二.md（二十道题，连背景一块儿读）。拿不准某一场原来写成什么样，去翻 ${B}/章_末稿/（老章号，换算在总谱每章标题的「老N」）。`
phase('投')
const r1 = (await parallel(WHO.map(([k,w]) => () => agent(base(k,w)+`
二十道题，一道一道投，一道不许漏。pick 写字母，why 一两句大实话。别客气，也别揣摩旁人怎么投。`,{label:'投:'+k,phase:'投',schema:S}).then(v=>v&&({k,votes:v.votes}))))).filter(Boolean)
const N=20, tally = i => {const m={}; for(const v of r1){const x=v.votes.find(t=>t.q===i); if(x){const p=x.pick.trim().toUpperCase()[0]; m[p]=(m[p]||0)+1}} return m}
const need = Math.ceil(r1.length*2/3)
const t1 = Array.from({length:N},(_,j)=>({q:j+1,m:tally(j+1)}))
const open = t1.filter(t=>Math.max(...Object.values(t.m),0)<need).map(t=>t.q)
log(`头一轮定了 ${N-open.length} 题，没有过三分之二的：${open.join('、')||'没有'}`)
let r2=[]
if(open.length){
 phase('再投')
 const said = open.map(q=>`【${q}】`+r1.map(v=>{const x=v.votes.find(t=>t.q===q);return x?`${v.k}投${x.pick}：${x.why}${x.better?'；再拧：'+x.better:''}`:''}).join('\n')).join('\n\n')
 r2 = (await parallel(WHO.map(([k,w]) => () => agent(base(k,w)+`
头一轮有几道没有投出三分之二。下头是九个人各说的话。看完旁人的道理，再投一回，只投这几道：${open.join('、')}。改不改主意都行，说清为什么。\n\n${said}`,{label:'再投:'+k,phase:'再投',schema:S}).then(v=>v&&({k,votes:v.votes}))))).filter(Boolean)
}
return {r1,t1,open,r2}

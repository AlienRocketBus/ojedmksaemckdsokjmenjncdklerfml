export const meta = {
  name: 'vol1-chapter-audit',
  description: '第一卷剧情稿审一轮：七双新眼睛从头读到尾，各盯一样',
  phases: [{ title: '挑' }, { title: '核' }],
}
const B = '/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/加戏/癸'
const A = args // {round, what:'总谱'|'章', files:'要读的说明', changed:'这一轮改过哪些', settled:'大家投票定死的，不许翻案'}
const EYES = [
 ['漏洞','专挑道理。每到要命的关口，先想读者会喊出来的那个最省事的法子，看堵死了没有；每个人（坏人也算）这么干对他自己最划算吗；凭什么知道；东西在谁手里；日子、钟点、伤、人数、远近，一样一样对。'],
 ['画图','专看画不画得出来。一章一章在脑子里画：人站在哪儿、头顶上是什么、往哪边走、谁挨着谁。画不出来的，读者就得倒回去。力气、木头、绳子、土、水、灯，干过活的人信不信。'],
 ['尿点','你是下了班歪在沙发上看书的人。每一章老老实实记：哪一段你想起身倒水、想拿手机、想往后翻。为什么。前后几章一块儿看，是不是太紧、太赶、太沉，或者一连几章一个味儿。'],
 ['槽点','你在网上专写书评骂人的，骂得准，一针见血。这一卷上了架，底下的留言会怎么骂？主角蠢不蠢、配角工具不工具、巧不巧、煽不煽情、硬不硬、装不装。一条一条写成读者的原话。'],
 ['重样','四十年老书虫。哪一场别的书、别的电影里见过；哪一招这一卷里使了两遍以上；哪几章收得一样；哪一句话、哪一样东西又“该回来了”才回来。'],
 ['张力','你专看一件事：放不放得下。读完以后五十一章一章一章过，问自己三句：这一章他非要不可的是啥、拿不到会咋样；读到哪一下我坐直了；读完我点不点下一章。只把**最平的那几章、最泄气的那几处**挑出来，写清楚同样这些事怎么一拧就叫人坐直，不添新东西、新规矩。张力不等于一直绷着，该松的地方松得好玩也是张力，松得不好玩才算毛病。'],
 ['合后卷','全书一共二百八十多章，第一卷只是头。照着全书的主梁，第一卷说出去的、做出去的，有没有哪一样叫后头接不住、提前漏了底、或者前后打架。'],
]
const F = {type:'object',required:['issues','clean'],properties:{clean:{type:'boolean'},issues:{type:'array',items:{type:'object',required:['ch','quote','problem','hurt','fix'],properties:{ch:{type:'string'},quote:{type:'string'},problem:{type:'string'},hurt:{type:'integer'},fix:{type:'string'}}}}}}
const V = {type:'object',required:['verdicts'],properties:{verdicts:{type:'array',items:{type:'object',required:['i','real','why'],properties:{i:{type:'integer'},real:{type:'boolean'},why:{type:'string'},fix:{type:'string'}}}}}}
phase('挑')
const found = (await parallel(EYES.filter(([k])=>!A.eyes||A.eyes.includes(k)).map(([k,w]) => () => agent(`一部探险小说的第一卷，正往满分里磨。这是第${A.round}轮审。你只盯一样：【${k}】${w}

要读的：
${A.files}
这是第一回读，先当一回读者，把五十一章从头到尾读完，再回头挑。读完以后可以翻六十个读者从前说过的毛病：${B}/问题总账.md，看哪一样又犯了。
${k==='合后卷' ? '全书主梁：/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/主梁.md（章号是旧号，只当路标），后头几卷：/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/加戏/出/ 里的卷02到卷10，要紧处去翻。' : ''}
${A.changed ? '这一轮改过的地方，格外看：'+A.changed : ''}
${A.settled ? '下头这几样是大家投过票定死的，可以说它哪儿没有演好，不许翻案：'+A.settled : ''}

${A.scope||'从头读到尾，一章不许跳。挑得越狠越好'}，可是只写真的：每一条要引原话（书里的那一句，一字不差，好拿去搜），说清楚读者会怎么想，hurt 给 1 到 10（10 是读者当场合书），fix 写到拿着就能改（最好直接写出换成哪几句），而且想清楚改了会不会在别处生出新的。真挑不出来就 clean=true，别拿小毛小刺凑数。${A.limit||''}`, {label:'挑:'+k, phase:'挑', schema:F}).then(r=>r&&({k,...r}))))).filter(Boolean)
const all = found.flatMap(r=>r.issues.map(x=>({eye:r.k,...x})))
log(`挑出 ${all.length} 条；说挑不出的：${found.filter(r=>r.clean).map(r=>r.k).join('、')||'没有'}`)
if (!all.length) return {found, kept:[]}
phase('核')
const N = A.nver||3, parts = Array.from({length:N},(_,i)=>all.map((x,j)=>({i:j,...x})).filter((_,j)=>j%N===i)).filter(p=>p.length)
const ver = (await parallel(parts.map((p,n)=>()=>agent(`一部探险小说第一卷第${A.round}轮审，下头是几个人挑出来的毛病。你来核：翻到那一章，看是不是真的。真的，real=true，再看它给的改法会不会在别处生出新毛病，有更好的改法就写在 fix 里；看岔了的、鸡毛蒜皮改了反而坏事的，real=false。
要读的：
${A.files}
毛病：
${JSON.stringify(p)}`, {label:'核:'+(n+1), phase:'核', schema:V})))).filter(Boolean).flatMap(v=>v.verdicts)
const m = new Map(ver.map(v=>[v.i,v]))
return {clean: found.filter(r=>r.clean).map(r=>r.k), kept: all.map((x,i)=>({...x, ...(m.get(i)||{real:null,why:'没有核'})})).filter(x=>x.real!==false), dropped: all.map((x,i)=>({...x, ...(m.get(i)||{})})).filter(x=>x.real===false)}

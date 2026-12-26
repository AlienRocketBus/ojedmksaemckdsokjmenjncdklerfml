export const meta = {
  name: 'knock-down-volume',
  description: '一卷新章案造好了，请四个人推：改过的地方有没有带出新毛病，读者会不会问倒，跟前后合不合，好不好看',
  phases: [{ title: '推', detail: '四个人，各看各的一样' }],
}
const { v, from, to, nn, watch } = args
const ROOT = '/home/user/ojedmksaemckdsokjmenjncdklerfml'
const F = `${ROOT}/_在补/框架重造`
const BASE = `你是给《九鼎镇气》（要写成中国最好看的探险小说）推倒剧情的人：最难缠的小说编辑，也是最不好糊弄的读者。只读，不改任何文件，不派别的助手，不联网。

【先读】
1. ${F}/新章案/卷${nn}.md：第${v}卷（第${from}到${to}章）新的逐章剧情案，从头到尾读全，分几次读完，不要跳。
2. ${F}/主梁.md：全书新主梁，以它为准。
3. ${F}/十卷.md：每卷一页。
4. ${F}/新章案/卷${nn}_改了哪儿.md：这一回改过的地方，旧句对新句。
5. 前头造好的各卷新章案也在 ${F}/新章案/ 里（卷01.md 起），要查前文就查它们。封版的第1、2章正文在 ${ROOT}/九鼎镇气/正文/，一个字不能动。
章案里「跨卷」「第N章」指向后头还没有重造的卷，指旧了不算毛病。

【只报两种】要命的（读者当场问倒、页上答不上，或两处直接顶着），重的（削弱一大截）。小毛病、文笔、口味不报。没有就给空的，不凑数。
【改法】给出现成的话：原句是哪一句，换成哪一句；能删就删，能换半句就换半句，能挪就挪；不许添新规矩、新设定、新人物。改法自己先走一遍：立了什么新的事，别处顶不顶，那个人凭什么知道，旁边的人会不会有更省事的路。同一件事在这一章的物、能、埋、兑、揭示、钩几栏里也说着的，一并列出来（各写一条）。
全用中文大白话，原句要一个字不差地引，引的是新章案里的原文，长句也要引全。`
const SCHEMA = { type: 'object', properties: {
  score: { type: 'number', description: '百分制，满分100' }, verdict: { type: 'string' },
  holes: { type: 'array', items: { type: 'object', properties: {
    ch: { type: 'number' }, ask: { type: 'string' }, why: { type: 'string' },
    original: { type: 'string', description: '要换掉的原句，新章案里一字不差' }, replacement: { type: 'string', description: '换成的话；要删就给空' },
    weight: { type: 'string', enum: ['要命', '重'] } }, required: ['ch', 'ask', 'why', 'original', 'replacement', 'weight'] } },
  best: { type: 'array', items: { type: 'string' } },
}, required: ['score', 'verdict', 'holes', 'best'] }
const JOBS = [
  ['接缝', '专查改过的地方（「改了哪儿」一条一条过）：新句子跟它前后几句接不接得上，有没有旧尾巴没删、同一件事说了两遍；跟这一章别的栏合不合；跟别的章里说到同一件事的句子合不合；有没有改了一处、漏了另一处。数目（水、桶、人数、日子、章里说的钟点）一个一个加一遍。'],
  ['问倒', `当成头一回看这本书的最聪明的读者，从第${from}章看到第${to}章。每到一处就问：他为什么不走最省事的那条路？他凭什么知道？旁边的人为什么不吭声？对头为什么这么干？${watch || ''}`],
  ['合环', '拿封好的第1、2章、主梁里全书的规矩、人物、三句话、那口钟，和前头各卷新章案，跟这一卷一条一条对：谁几时知道什么；身上那一股只认日子；那一口打他身上过一回白一绺；赵阙到死没有一句假话；霍钧跟沈鸢、苏家那场火有没有提前漏底；老头瞒了什么、说了哪半句；沈鸢有没有拿手碰过鼎、碰过裂（一回都不许）；这一卷该给后头埋的东西埋下了没有。'],
  ['好看', '当成又懂行又嘴毒的老读者。哪几下会拍桌子，哪一段会放下书，哪儿的悬念断了气，哪一章的章末不叫人翻下一页。放得下书的地方当「重」报，给出现成的改法（多半是删，或者把一句话挪前挪后）。'],
]
phase('推')
const res = await parallel(JOBS.map(([k, b]) => () => agent(`${BASE}\n\n【你这一份】${b}`, { label: `推·${k}`, phase: '推', schema: SCHEMA, effort: 'high' })))
const lost = JOBS.filter((_, i) => !res[i]).map(j => j[0])
if (lost.length) log('没有回来的：' + lost.join('、'))
return { lost, all: res.map((r, i) => r && ({ who: JOBS[i][0], ...r })).filter(Boolean) }

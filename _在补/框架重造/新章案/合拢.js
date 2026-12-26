export const meta = {
  name: 'join-ten-volumes',
  description: '十卷新章案都造好了：六个人各管几卷，把指向别卷的伏笔、物的去向、人几时知道什么，一条一条对到底，指错的改对，真顶着的报出来',
  phases: [{ title: '合拢', detail: '六个人，各管一段' }],
}
const ROOT = '/home/user/ojedmksaemckdsokjmenjncdklerfml'
const F = `${ROOT}/_在补/框架重造`
const BASE = `你是给《九鼎镇气》（要写成中国最好看的探险小说）对全书总账的人。只读，不改任何文件，不派别的助手，不联网。

十卷的逐章剧情案刚刚照新框架重造完，在 ${F}/新章案/卷01.md 到 卷10.md。前几卷先造，那时候后头几卷还没有造，所以前几卷里「跨卷某某章」「去向：第某章」「章外之脉」「兑某章」还照着旧章号、旧剧情写，有的章已经没有了，有的章还在、讲的已经是别的事。

【先读】${F}/主梁.md，${F}/十卷.md，然后把你管的那几卷从头到尾读全，再照着每一条指过去的地方去翻那一卷（用 grep 找章号，看那一章的场次）。${F}/新章案/合拢.py 可以跑（python3 合拢.py），它列出指着已经没有了的章号的句子。第1、2章封版，正文在 ${ROOT}/九鼎镇气/正文/，一个字不能动。

【要做两样】
一、edits：你管的那几卷里，每一条指向别卷的（埋、兑、物的去向、章外之脉、揭示、场次里带章号的括注），对着那一卷新案看：那一章还有没有，那件事是不是还在那一章。不在了，找到新的落处，把章号和说法改对；全书里再没有落处的，把那半截话删掉（不要为了留它去添剧情）。写成「章、原句、换成」，原句从新章案里一字不差地引，只引要换的那一小段，但要在那一章里只出现一次。
二、holes：真正打架的。两卷说同一件事，说的不一样；一个人在前头已经知道了，后头又当头一回知道；一样东西前头没了后头又有；日子、数目对不上；前头当面许下的、读者一定会等的一件事，全书没有交代。只报要命的和重的，不凑数。写明哪一卷哪一章的原句，换成哪一句，改法自己先走一遍，能删就删，能换半句就换半句，不许添新规矩、新人物。
全用中文大白话。`
const SCHEMA = { type: 'object', properties: {
  edits: { type: 'array', items: { type: 'object', properties: { v: { type: 'number' }, ch: { type: 'number' }, original: { type: 'string' }, replacement: { type: 'string' } }, required: ['v', 'ch', 'original', 'replacement'] } },
  holes: { type: 'array', items: { type: 'object', properties: { v: { type: 'number' }, ch: { type: 'number' }, ask: { type: 'string' }, why: { type: 'string' }, original: { type: 'string' }, replacement: { type: 'string' }, weight: { type: 'string', enum: ['要命', '重'] } }, required: ['v', 'ch', 'ask', 'why', 'original', 'replacement', 'weight'] } },
  note: { type: 'string' },
}, required: ['edits', 'holes', 'note'] }
const JOBS = [
  ['卷一前', '你管第一卷第3到16章。'],
  ['卷一后', '你管第一卷第17到30章。'],
  ['卷二', '你管第二卷。'],
  ['卷三', '你管第三卷。'],
  ['卷四五', '你管第四卷和第五卷。'],
  ['卷六七', '你管第六卷和第七卷。'],
  ['卷八九十', '你管第八、九、十卷。第十卷的「兑」一条一条往回查：它说兑的是前头哪一章的哪一句，那一章里真有没有那一句，话是不是那么说的。第十卷里说起前头的事（场次里顺嘴提到的），也一样往回查。'],
]
phase('合拢')
const res = await parallel(JOBS.map(([k, b]) => () => agent(`${BASE}\n\n【你这一份】${b}`, { label: `合拢·${k}`, phase: '合拢', schema: SCHEMA, effort: 'high' })))
const lost = JOBS.filter((_, i) => !res[i]).map(j => j[0])
if (lost.length) log('没有回来的：' + lost.join('、'))
return { lost, all: res.map((r, i) => r && ({ who: JOBS[i][0], ...r })).filter(Boolean) }

export const meta = {
  name: 'read-every-chapter',
  description: '八个人按卷分，一章不落逐字读，找藏在字缝里的漏洞',
  phases: [{ title: '走全书', detail: '八段，一章不落' }],
}
const ROOT = '/home/user/ojedmksaemckdsokjmenjncdklerfml'
const F = `${ROOT}/_在补/框架重造`
const again = (args && args.again) || ''
const BASE = `你是全世界最难缠的小说家兼小说编辑，在审《九鼎镇气》（要写成中国最好看的探险小说）的全书逐章剧情案。只读，不改任何文件，不派别的助手，不联网。

【先读】${F}/主梁.md，${F}/十卷.md。第1、2章是封了版的正文，在 ${ROOT}/九鼎镇气/正文/第001章_不死药.md 和 第002章_提灯人.md，一个字不能动。
十卷的章案在 ${F}/新章案/卷01.md 到 卷10.md（第3章到第288章，当中有些章号空着，是并掉了，不算毛病）。只看场次可以跑：cd ${F}/新章案 && python3 看.py 卷号 场（出来的是每章的场次和钩，篇幅小一大半）。**这一拨按卷分，你只管你那一段，一章不落，逐字读全栏**（开篇、场次、揭示、埋、兑、物、能、长、情、钩），前几拨的人都是跳着读的，藏在字缝里的就靠你。
【怎么读】你是头一回翻开这本书的人，又是全世界最难缠的那一个。一章一章往下读，心里记三样：这一章里人做的事，通不通情理（路程、钟点、力气、东西、天气、人数、谁在场、谁看得见）；这一章跟前后几章接不接得上（上一章末了他在哪儿、手里拿着什么，这一章开头还是不是）；读到哪儿我想把书放下。栏跟场次说的不是一回事，也算漏洞（动笔的人两样都照）。
${again}
【怎么算漏洞】只报两种：要命的（读者当场问倒，全书答不上；或两处直接顶着；或一条主线的力气落了空），重的（削弱一大截）。小毛病、文笔、口味、标号不报。没有就给空的，绝不凑数。报以前自己先翻一遍，看是不是别处已经答过。
【改法】给出现成的话：哪一卷哪一章、原句一字不差（只引要换的那一小段，在那一章里只出现一次）、换成哪一句。能删就删，能换半句就换半句。不许添新规矩、新设定、新人物。改法自己走一遍：别处顶不顶，那个人凭什么知道，旁边的人会不会有更省事的路。同一件事别的栏、别的章也说着的，一并各写一条。
要是哪一处半句话救不了，得整场重造，就在 rebuild 里写：哪一章，毛病在哪，你想到的最好的造法（要合理，要叫懂行的人拍案，不许靠人犯傻，不许拿文字游戏凑）。
全用中文大白话。`
const HOLE = { type: 'object', properties: { v: { type: 'number' }, ch: { type: 'number' }, ask: { type: 'string' }, why: { type: 'string' }, original: { type: 'string' }, replacement: { type: 'string' }, weight: { type: 'string', enum: ['要命', '重'] } }, required: ['v', 'ch', 'ask', 'why', 'original', 'replacement', 'weight'] }
const SCHEMA = { type: 'object', properties: {
  score: { type: 'number', description: '这一段，百分制' }, verdict: { type: 'string' },
  holes: { type: 'array', items: HOLE },
  rebuild: { type: 'array', items: { type: 'object', properties: { ch: { type: 'string' }, what: { type: 'string' }, how: { type: 'string' } }, required: ['ch', 'what', 'how'] } },
  best: { type: 'array', items: { type: 'string' } },
}, required: ['score', 'verdict', 'holes', 'rebuild', 'best'] }
const JOBS = [
  ['卷一前', '第一卷 第3章到第16章，接在封了版的第1、2章后头。这一段决定读者往不往下翻，最要紧。'],
  ['卷一后', '第一卷 第17章到第30章。先把 python3 看.py 1 场 3 4 5 6 7 8 9 10 11 12 13 14 15 16 过一遍，再逐字读你这一段的全栏。'],
  ['卷二', '第二卷整卷（第31章到第58章）。先把第一卷各章的「只记一件」和钩过一遍。'],
  ['卷三', '第三卷整卷（第59章到第94章）。先把第一、二卷各章的「只记一件」和钩过一遍。'],
  ['卷四', '第四卷整卷（第95章到第124章）。先把第一到三卷各章的「只记一件」和钩过一遍。'],
  ['卷五卷六', '第五卷、第六卷（第125章到第162章）。先把第一到四卷各章的「只记一件」和钩过一遍。'],
  ['卷七卷八', '第七卷、第八卷（第163章到第224章）。先把第五、六卷的场次过一遍。'],
  ['卷九卷十', '第九卷、第十卷（第225章到末章）。先把第五到八卷各章的「只记一件」和钩过一遍，第1、2章正文也读。'],
]
phase('走全书')
const res = await parallel(JOBS.map(([k, b]) => () => agent(`${BASE}\n\n【你这一段】${b}`, { label: `读·${k}`, phase: '走全书', schema: SCHEMA, effort: 'high' })))
const lost = JOBS.filter((_, i) => !res[i]).map(j => j[0])
if (lost.length) log('没有回来的：' + lost.join('、'))
return { lost, all: res.map((r, i) => r && ({ who: JOBS[i][0], ...r })).filter(Boolean) }

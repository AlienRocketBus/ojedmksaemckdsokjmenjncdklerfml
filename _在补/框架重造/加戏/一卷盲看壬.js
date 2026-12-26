export const meta = {
  name: 'vol1-read',
  description: '五个人读一本小说',
  phases: [{ title: 'Read' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/书/第一卷'
const S = { type: 'object', properties: {
  read_through: { type: 'string' },
  score: { type: 'integer', description: '整个第一卷的分' },
  score_why: { type: 'string', description: '为什么是这个分，不是更高；差的那几分差在哪儿' },
  next: { type: 'string', description: '看完第一卷，第二卷会不会马上接着看，会不会掏钱，照实说' },
  tension: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, t: { type: 'integer', description: '0到10，这一章抓不抓得住你' }, note: { type: 'string' } }, required: ['ch', 't', 'note'] } },
  versus: { type: 'string', description: '跟《鬼吹灯》头一部、《盗墓笔记》头一部的开头那一段比，强在哪儿，差在哪儿' },
  put_down: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, why: { type: 'string' }, would: { type: 'string', description: '要是你来，这儿该发生什么，说出人物做什么、说什么' } }, required: ['ch', 'why', 'would'] } },
  cannot_stop: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, why: { type: 'string' } }, required: ['ch', 'why'] } },
  confused: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, what: { type: 'string' } }, required: ['ch', 'quote', 'what'] } },
  not_believed: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, why: { type: 'string' } }, required: ['ch', 'quote', 'why'] } },
  repeats: { type: 'array', items: { type: 'string' } },
  people: { type: 'string', description: '几个人里你最喜欢谁、最烦谁、最怕谁，为什么' },
}, required: ['read_through', 'score', 'score_why', 'next', 'tension', 'versus', 'put_down', 'cannot_stop', 'confused', 'not_believed', 'repeats', 'people'] }
const base = who => `${who}
手上是长篇探险小说《九鼎镇气》的第一卷，41章。头两章是写好的正文；第3章往后是故事本子，一章一章把发生的事、说的话讲出来，正文写出来会比它长三四倍，景、动静、心里头的滋味都会铺开，你读的时候替它铺开着想。你当成有人坐在对面把这本书讲给你听。
在 ${D}/：先读 01章.txt、02章.txt，再读 03到41章.txt，照次序读到末了，一段也不要跳。文件长，拿 python3 -c "print(open('路径').read()[起:止])" 一段一段地看，一回两万字。别去翻别的目录，别的书稿、笔记都不要看。
像平常看书那样读，读完照实说。没有人等着听好话，说好听的没有用；也不必为了显得会挑刺硬找毛病。心里怎么想就怎么说。
分数照这把尺子：50 是网上随手翻到的一般小说；70 是能出版的；85 是《鬼吹灯》《盗墓笔记》里最好的那几卷；95 以上是你这辈子读过的最好的探险小说。给多少分都行，要跟你心里的感觉一致。
tension 每一章都要写。put_down：你真想放下、走神、想跳过去的地方。confused：看不明白的。not_believed：心里嘀咕「这不对吧」的，照抄原句。repeats：同样的桥段、同样的写法来了几回看腻的。没有就空着。回话用中文，平常话。`
const who = [
  ['夜市烤串摊的老板', '你在夜市上烤了十一年串，下半夜人少，就坐在炉子后头拿手机看小说，盗墓、悬疑、武侠都看，不好看的翻两页就关。'],
  ['银行柜员', '你在县城的银行坐了九年柜台，心细，对数对惯了，下班挤公交的时候看长篇，一本接一本，前后对不上的地方你一眼就看得见。'],
  ['装修水电工', '你干了十六年装修水电，工地上歇晌就看小说，《鬼吹灯》看过三遍，书里写干活写得不对，你当场就晓得。'],
  ['牙科医生', '你开着一间小牙科诊所，睡前非得看一个钟头小说才睡得着，国内国外的探险、推理看了二十年，嘴很刁。'],
  ['初中数学老师', '你教了十四年初中数学，班主任，寒暑假一天啃一本小说，最烦道理讲不通、人物忽然犯傻的书，碰着真好的会熬通宵。'],
]
const r = await parallel(who.map(([n, w]) => () => agent(base(w), { label: n, phase: 'Read', schema: S }).then(x => ({ who: n, ...x }))))
return r.filter(Boolean)

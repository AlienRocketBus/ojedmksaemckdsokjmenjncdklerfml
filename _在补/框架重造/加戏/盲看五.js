export const meta = {
  name: 'blind-read-round-5',
  description: '四个没读过的人，从头到尾读一整本，照实说哪儿想放下、哪儿放不下',
  phases: [{ title: 'Read' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/书稿五'
const S = { type: 'object', properties: {
  read_through: { type: 'string', description: '实际读到第几章；哪几章是跳着看的，照实说' },
  volumes: { type: 'array', items: { type: 'object', properties: {
    vol: { type: 'integer' }, score: { type: 'integer' }, one_line: { type: 'string' } }, required: ['vol', 'score', 'one_line'] } },
  overall: { type: 'integer' },
  versus: { type: 'string', description: '跟你读过的最好的几本探险小说比，排在哪儿，差在哪儿，强在哪儿，点名说' },
  put_down: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, why: { type: 'string' }, would: { type: 'string', description: '要是你来，这儿该发生什么，说出人物做什么、说什么' } }, required: ['ch', 'why', 'would'] } },
  cannot_stop: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, why: { type: 'string' } }, required: ['ch', 'why'] } },
  inside: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, why: { type: 'string' } }, required: ['ch', 'why'] } },
  confused: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, what: { type: 'string' } }, required: ['ch', 'quote', 'what'] } },
  not_believed: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, why: { type: 'string' } }, required: ['ch', 'quote', 'why'] } },
  repeats: { type: 'array', items: { type: 'string' }, description: '同一种桥段、同一种写法来了又来，看腻了的，列出是哪几章' },
  fights: { type: 'string', description: '打斗、跟反派正面对上的那几场，哪几场最好看，哪几场不过瘾，为什么' },
  laughs: { type: 'string', description: '哪儿笑出来了；整本松紧怎么样，累不累' },
  ending: { type: 'string' },
  buy: { type: 'string', description: '你会不会掏钱往下看、会不会推给朋友，照实说' },
}, required: ['read_through', 'volumes', 'overall', 'versus', 'put_down', 'cannot_stop', 'inside', 'confused', 'not_believed', 'repeats', 'fights', 'laughs', 'ending', 'buy'] }
const base = who => `${who}
手上是一部长篇探险小说《九鼎镇气》的书稿，十卷，279章。头两章是写好的正文，第3章往后是详细的故事本子，一章一章把发生的事讲出来，正文还没有写；你当成有人坐在对面把这本书讲给你听。
书稿在 ${D}/：先读 卷00_第1章.txt、卷00_第2章.txt，再读 卷01.txt（第3—28章）到 卷10.txt，照次序一直读到末一章。每个文件长，拿 python3 -c "print(open('路径').read()[起:止])" 这样一段一段地看，一回两万五千字，一段也不要跳。别去翻别的目录。读一卷记一卷笔记（可以记在 /tmp 底下你自己的文件里），免得后头忘了前头。
像平常看书那样读，读完照实说。没有人等着听好话，说好听的没有用，也不必为了显得会挑刺硬找毛病；你心里怎么想就怎么说。
分数照这把尺子：50 是网上随手翻到的一般小说；70 是能出版的；85 是《鬼吹灯》《盗墓笔记》里最好的那几卷；95 以上是你这辈子读过的最好的探险小说。想给高分低分都行，要跟你心里的感觉一致。
put_down：你真想放下、走神、想跳过去的地方，一处一处写。cannot_stop：你真放不下的地方。inside：你觉得自己就在里头，冷、黑、喘、怕都到了身上的地方。confused：看不明白的。not_believed：心里嘀咕「这不对吧」的，照抄原句。repeats：同样的桥段来了几回看腻的。没有就空着。回话用中文，平常话。`
const who = [
  ['刑警', '你干了十八年刑警，下了班只看悬疑跟探险，最烦人物犯傻、线索漏风，谁知道什么、什么时候知道的，你心里有本账。'],
  ['说书的', '你在茶馆说了三十年评书，《三侠五义》《鬼吹灯》都说过，一个故事搁到台上，哪儿该扣，哪儿底下人要出去上茅房，你一听就晓得。'],
  ['外卖骑手', '你送外卖，等餐的时候刷小说，一天看两三个钟头，看的多是爽文跟盗墓，节奏一慢就换下一本。'],
  ['历史研究生', '你念秦汉史的研究生，闲书看得杂，喜欢《长安十二时辰》那一路，也看《盗墓笔记》，史实错了会皱眉，写得好也会熬夜。'],
]
phase('Read')
const r = await parallel(who.map(([n, w]) => () => agent(base(w), { label: `盲看:${n}`, phase: 'Read', schema: S }).then(x => ({ who: n, ...x }))))
return r.filter(Boolean)

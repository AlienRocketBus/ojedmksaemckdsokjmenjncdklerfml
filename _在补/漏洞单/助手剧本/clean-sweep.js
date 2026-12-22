export const meta = {
  name: 'clean-sweep',
  description: '把整本书脑从头到尾筛一遍，挑出混在现行内容里的旧东西：旧稿的事、被推翻的旧说法、自夸的旧评分、指着旧稿当准绳的话，再由另一拨复核',
  phases: [{ title: '筛' }, { title: '复核' }],
}
/*ARGS*/const A = typeof args === 'string' ? JSON.parse(args) : args
const S = A.base
const K = ['旧稿的事当成现行的', '一件事两个说法并存', '指着旧稿当准绳', '旧评分或自夸', '改稿来由（读着不碍事）', '指向已不存在的东西']
const F = { type: 'object', required: ['read', 'lines', 'items'], properties: { read: { type: 'string', description: '实际通读了哪些文件' }, lines: { type: 'integer', description: '一共读了多少行' }, items: { type: 'array', items: { type: 'object', required: ['tag', 'ch', 'kind', 'original', 'now', 'proof', 'action', 'replacement'], properties: {
  tag: { type: 'string', description: '在哪一节，写题目后头〔〕里的标' }, ch: { type: 'integer', description: '在哪一章的剧情案里；不在章里写 0' }, kind: { type: 'string', enum: K }, original: { type: 'string', description: '要动的那一段，从文件里一字不差照抄；太长就抄够能在全书里唯一找到的一段' }, now: { type: 'string', description: '现行的说法是什么，在哪一节哪一章，照抄' }, proof: { type: 'string', description: '凭什么断定它是旧的' }, action: { type: 'string', enum: ['删掉', '改字', '移出封存', '不用动'] }, replacement: { type: 'string', description: '改字的写改成什么；别的写空' } } } } } }
const V = { type: 'object', required: ['verdicts'], properties: { verdicts: { type: 'array', items: { type: 'object', required: ['id', 'ok', 'reason', 'action', 'original', 'replacement', 'vol'], properties: { id: { type: 'integer' }, ok: { type: 'boolean', description: '确实是旧东西、确实该动' }, reason: { type: 'string' }, action: { type: 'string', enum: ['删掉', '改字', '移出封存', '不用动'] }, original: { type: 'string', description: '要动的那一段，一字不差，全书只此一处' }, replacement: { type: 'string' }, vol: { type: 'integer', description: '牵着哪一卷（1到10）；不牵着哪一卷写 0' } } } } } }
const HEAD = `书脑是一部中文长篇冒险小说《九鼎镇气》写作的唯一依据。作者的原话：「我们这套最新的才是一个最重要的，千万不要被污染，千万不要被其他东西被污染……确保我们这个书脑一定是干净的……反复确定。」整节整节的旧东西已经搬出去了，这一回要挑的是零散混在现行内容里的旧东西。
【只读】不许改任何文件，不许用 git。非要写小脚本，先跑 mktemp -d 新建一个只归你用的目录，写在那里头；除了你自己这样新建的目录，任何文件、任何目录都不许删、不许挪、不许改名。只读这个目录：${S}
- 筛/ 底下是把书脑从头到尾切成的份，你的那一份用 Read 分几次读完，一行不许跳。
- python3 ${S}/查.py '正则' 60 40 全书搜；python3 ${S}/章.py 64-66 打出那几章的剧情案；第001章_不死药.md、第002章_提灯人.md 是写成的正文，最大的准绳。
【先懂来历】书脑写了几个月，改过许多轮。现行的一套是：第1、2章写成的正文；十卷 288 章的剧情案（〔章·NNN〕）；册子（人物、物件、九鼎、规矩、地方、前史、日历、伏笔账）里跟剧情案合得上的说法。第3章起的正文是另一个 AI 写的旧稿，作者说已经淘汰，它里头的事、它的评分、它的自夸都不算数。早先的大纲（W189、W939、1208 以前）、1208 到 1214 之间被后来推翻的说法，也都是旧的。
【要挑的】一、把淘汰的旧稿里的事写成现行的（剧情案里没有这回事，或者跟剧情案说得不一样，读着又像是现行的）；二、同一件事，旧说法和新说法都还写着，翻的人分不出该照哪一个；三、叫人「以定稿为准」「照旧稿」「见正文第几章」而那一稿已经淘汰的；四、旧稿的评分、满分、封神、圆满之类自夸的话；五、点到已经不存在的章、节、人名、东西的；六、改稿来由写得太长，把现行说法埋住了的（来由短、读着不碍事的，action 写「不用动」，不必报）。
【不要挑的】剧情本身的对错、文笔、节奏；括号里（1222 …）（好3 …）这类记号本身；故事里的人说过后来又改口的话；作者的令（〔改·作者一二〇八令〕里一条一条的令）；评分与漏洞账（〔改·评分与同步〕）。拿不准是不是旧的，先去剧情案和正文里核，核不出来就不报。
每一条都要抄出原文、写清现行的说法在哪儿、凭什么断定它是旧的，给出处置：删掉、改字（写出改成什么）、移出封存。能删的删，能改字的改字，不许添新的事。你的最后输出是给程序读的数据，照给定的格式交。`
const run = X => parallel(X.map(([k, f]) => () => agent(`${HEAD}\n\n【你这一份】${S}/筛/${f}（${k}）。从头一行读到末一行。`, { label: `筛·${k}`, phase: '筛', schema: F }).then(x => x && x.items ? { k, ...x } : null).catch(() => null)))
let raw = (await run(A.parts)).filter(Boolean)
for (let t = 0; t < 2; t++) { const again = A.parts.filter(p => !raw.some(x => x.k === p[0])); if (!again.length) break; raw = raw.concat((await run(again)).filter(Boolean)) }
const lost = A.parts.map(p => p[0]).filter(k => !raw.some(x => x.k === k)); if (lost.length) log('没有交回的份：' + lost.join('、'))
const its = raw.flatMap(x => x.items.filter(i => i.action !== '不用动').map(i => ({ by: x.k, ...i }))).map((x, i) => ({ id: i + 1, ...x }))
log(`整本书脑 ${raw.length} 份筛完，共 ${raw.reduce((n, x) => n + x.lines, 0)} 行，挑出 ${its.length} 处，交另一拨复核`)
const bs = Array.from({ length: Math.ceil(its.length / 30) }, (_, i) => its.slice(i * 30, (i + 1) * 30))
const ver1 = (B, t) => parallel(B.map((x, i) => () => agent(`${HEAD}

【你这一路：复核】下面是别人挑出来说是旧东西的。一条一条去推翻它：它也许正是现行的说法，剧情案里正靠着它；删了它，别处就少了一条依据。到全书搜过，确实是旧的、确实该动的，ok 写 true，并把 original 核成一字不差、全书只此一处，replacement 写最稳的改法；是现行的、有用的、或者拿不准的，ok 写 false。每一个 id 都要有着落。

${JSON.stringify(x)}`, { label: `筛·复核${i + 1}${t}`, phase: '复核', schema: V }).then(r => r && r.verdicts ? r.verdicts : null).catch(() => null)))
let vs = await ver1(bs, ''); const miss = bs.filter((_, i) => !vs[i]); if (miss.length) vs = vs.concat(await ver1(miss, '·再'))
const ver = vs.filter(Boolean).flat(), judged = new Set(ver.map(x => x.id)), T = ver.filter(x => x.ok && x.action !== '不用动').map(x => ({ ...x, tag: its[x.id - 1]?.tag, ch: its[x.id - 1]?.ch, kind: its[x.id - 1]?.kind }))
log(`确实是旧东西、该动的 ${T.length} 处`)
return { whole: !lost.length && its.every(x => judged.has(x.id)), lost, found: its.length, unverified: its.filter(x => !judged.has(x.id)), T }

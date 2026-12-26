export const meta = {
  name: 'card-check',
  description: '册子对章案：人物、物件、奇人、怪物、机关、九鼎、地方、前史、规矩，一张卡一张卡拿去跟这一卷的剧情案对，再从剧情案倒回来看有没有漏立卡的',
  phases: [{ title: '册子对章案' }, { title: '章案对册子' }, { title: '复核' }],
}
/*ARGS*/const A = typeof args === 'string' ? JSON.parse(args) : args
const S = A.base, v = A.v, [a, b] = A.range
const ITEM = { type: 'object', required: ['ch', 'vol', 'card', 'quote', 'ask', 'evidence', 'searched', 'severity', 'fix'], properties: {
  ch: { type: 'integer', description: '打架的那一章；两张卡自己打架、不落在哪一章的写 0' }, vol: { type: 'integer', description: '该在哪一卷改：1到10' }, card: { type: 'string', description: '哪一张卡，写题目后头〔〕里的标' }, quote: { type: 'string', description: '打架的两句，都照抄' }, ask: { type: 'string', description: '照着写会写错什么，或者读的人会问哪一句' }, evidence: { type: 'string' }, searched: { type: 'string' }, severity: { type: 'string', enum: ['硬伤', '软伤'] }, fix: { type: 'string', description: '改哪一头、改成什么字' } } }
const F = { type: 'object', required: ['findings', 'read', 'checked', 'missing'], properties: { read: { type: 'string', description: '实际通读了哪些文件' }, checked: { type: 'integer', description: '一共对过多少张卡、多少行' }, missing: { type: 'array', description: '这一卷剧情里要紧、册子里却没有立卡的人、东西、怪物、机关、地方、规矩', items: { type: 'object', required: ['name', 'kind', 'chs', 'why'], properties: { name: { type: 'string' }, kind: { type: 'string', enum: ['人', '物', '奇人', '怪物奇景', '机关', '地方', '规矩', '前史'] }, chs: { type: 'string' }, why: { type: 'string', description: '为什么非立不可，不立会写错什么' } } } }, findings: { type: 'array', items: ITEM } } }
const V = { type: 'object', required: ['verdicts'], properties: { verdicts: { type: 'array', items: { type: 'object', required: ['ids', 'ch', 'vol', 'card', 'verdict', 'reason', 'original', 'replacement', 'checked'], properties: {
  ids: { type: 'array', items: { type: 'integer' } }, ch: { type: 'integer' }, vol: { type: 'integer' }, card: { type: 'string' }, verdict: { type: 'string', enum: ['真·硬伤', '真·软伤', '已有交代', '不成立', '不值得动'] }, reason: { type: 'string' }, original: { type: 'string', description: '要改的那一句，从快照里照抄，全书只此一处' }, replacement: { type: 'string', description: '改成什么，直接能用的字句' }, checked: { type: 'string', description: '五问' } } } } } }
const HEAD = `你在替一部中文长篇冒险小说《九鼎镇气》对账。书脑是写书唯一的依据，里头有两大块：一块是**册子**（人物、物件、奇人、怪物、机关、九鼎、地方、前史、世界规矩、伏笔账），一块是**剧情案**（一章一份，写明哪一场谁干了什么）。写书的人是照着这两块落笔的，两块说得不一样，写出来就是漏洞。作者的原话：「人物、物件、奇人怪物……所有东西都要能够合起来……前后绝对形成完美的闭环，不允许出现一丁点儿漏洞。」这一回只对第${v}卷（第${a}章到第${b}章）。

【只读】不许改任何文件，不许用 git。非要写小脚本，先跑 mktemp -d 新建一个只归你用的目录，写在那里头；除了你自己这样新建的目录，任何文件、任何目录都不许删、不许挪、不许改名。只读这个目录：${S}
- 册/ 底下是切好的册子，用 Read 分几次读完你那一份，一行不许跳。
- 卷${v}_场次.md 是这一卷的精简剧情案。python3 ${S}/章.py ${a + 3}-${a + 5} 打出完整剧情案（一次最多三章）。python3 ${S}/查.py '正则' 60 40 全书搜（第一个数是左右各打多少字，第二个数是最多几条）。
${v === 1 ? '- 第001章_不死药.md、第002章_提灯人.md：已经写成的正文，一个字也不能动，是最大的准绳。\n' : ''}- 必读.md：世界规矩、鼎怎么运转、日历。吃不准规矩的时候查它。
【哪一头为准】写成的正文最大，其次剧情案，再次册子。剧情案和册子打架，先看哪一头跟前后各章都合得上，合得上的留，另一头改；多数时候是改册子。两张卡自己打架，跟剧情案合得上的那一张为准。
【不用查的】〔改·…〕〔录·…〕是账；带「原作」「原案」「旧」「史录」的是历史记录；括号里（1222 …）（好3 …）是改稿的记号。伏笔去向里点到别卷的章，去那一章看一眼对不对得上；只在别卷里打架的，也报，vol 写那一卷，留到补那一卷的时候改。
【已经在补的不要再报】${A.known} 是核实过、正在补的单子，报之前先 grep 那一章。
【每一条都要做到】把打架的两句都照抄出来，写清各在哪一张卡、哪一章哪一场；报之前先搜过。只报真打架的：样子、大小、材料、颜色、数目、岁数、日子、来历、在谁手里、怎么用、有什么本事、什么时候头一回露面、什么时候知道什么、说过的原话、死活、去向；卡上写着在这一章办了事、这一章却没有它；这一章用了它、卡上的规矩却不许这样用；卡上许了的下场，后头没有来。说法不同、意思一样的不报；写法、文笔、节奏不报。分轻重：硬伤＝照着写出来，花钱买书的人当场看得出不对；软伤＝细对才看得出。真对得上就说对得上，不要硬凑。你的最后输出是给程序读的数据，照给定的格式交。`
const J = A.cards.map(([k, files, what]) => ['册子对章案', k, `【你这一路：册子对章案】你管的是「${k}」：${files.map(f => `${S}/册/${f}`).join('、')}。${what}
从头一行读到末一行。每碰到一张卡、一行表，凡是跟第${a}章到第${b}章有关的（写明在这几章露面、办事、埋下、兑出，或者说的是这几章里的人和东西），就把那几章用 章.py 打出来，一条一条对：卡上说的样子、数目、来历、在谁手里、能干什么、干过什么，剧情案里是不是也这样写。跟这一卷没有关系的行，只看它跟本卷、跟别的卡打不打架。checked 写你一共对过多少张卡、多少行。`])
for (const [p, q] of A.halves) J.push(['章案对册子', `第${p}到${q}章`, `【你这一路：从剧情案倒回来对册子】把第${p}章到第${q}章的完整剧情案用 章.py 三章三章打出来，从头读到尾。一章一章列出这一章里出现的每一个人、每一件东西、每一个奇人、每一样怪物和奇景、每一处机关、每一个地方、每一条用到的规矩、每一句说到的旧事，拿去 查.py 里搜它在册子（册/ 底下）里怎么说的：有没有卡；有卡的，两头说得一样不一样；没有卡的，是不是要紧（往后还要用到的、照着写容易写错的才算要紧；用一回就完的寻常东西不用立卡），要紧的写进 missing。同一件东西在两章里样子、数目、在谁手里不一样的，也报。checked 写你一共对过多少样。`])
const run = X => parallel(X.map(([ph, k, p]) => () => agent(`${HEAD}\n\n${p}`, { label: `卷${v}对册·${k}`, phase: ph, schema: F }).then(x => x && x.findings ? { k, ...x } : null).catch(() => null)))
let raw = (await run(J)).filter(Boolean)
for (let t = 0; t < 2; t++) { const again = J.filter(j => !raw.some(x => x.k === j[1])); if (!again.length) break; raw = raw.concat((await run(again)).filter(Boolean)) }
const lost = J.map(j => j[1]).filter(k => !raw.some(x => x.k === k)); if (lost.length) log('没有交回的路：' + lost.join('、'))
let fs = raw.flatMap(x => x.findings.map(f => ({ by: x.k, ...f }))); fs.sort((x, y) => x.ch - y.ch); fs = fs.map((f, i) => ({ id: i + 1, ...f }))
const missing = raw.flatMap(x => x.missing.map(m => ({ by: x.k, ...m }))), checked = raw.reduce((n, x) => n + x.checked, 0)
log(`第${v}卷册子对剧情案：${raw.length} 路一共对过 ${checked} 处，报上来 ${fs.length} 条对不上，漏立卡的 ${missing.length} 样，交另一拨复核`)
const bs = Array.from({ length: Math.ceil(fs.length / 22) }, (_, i) => fs.slice(i * 22, (i + 1) * 22))
const ver1 = (B, t) => parallel(B.map((x, i) => () => agent(`${HEAD}

【你这一路：复核】下面是别人报上来的「对不上」。你的差事是一条一条去推翻它：回到册子和剧情案的原文看它引的对不对，再到全书搜。
- 两头其实说的是一回事，或者书里另有一句已经说圆了的，判「已有交代」，把那一句抄出来。
- 引错了、看错了的，判「不成立」。
- 毛病是有一点，照着写也不会写错的，判「不值得动」。
- 推不翻的，判「真·硬伤」或「真·软伤」。几条说的是同一处，合成一条判。
- 判「真」的，写出最稳的改法：original 从 书脑快照.md 里照抄要改的那一句（一字不差，全书只此一处；要改几处的，拆成几条判），replacement 写改成什么。能删就删，能改字就改字，不得已才添。再拿五问查一遍自己的改法，写进 checked：立了什么新的事；全书搜过什么词；这个人凭什么知道；旁边的人和最省事的路；前后两章再走一遍顺不顺。
每一个编号（id）都要有着落，一条不许漏。

${JSON.stringify(x)}`, { label: `卷${v}对册·复核${i + 1}${t}`, phase: '复核', schema: V }).then(r => r && r.verdicts ? r.verdicts : null).catch(() => null)))
let vs = await ver1(bs, ''); const miss = bs.filter((_, i) => !vs[i]); if (miss.length) vs = vs.concat(await ver1(miss, '·再'))
const ver = vs.filter(Boolean).flat(), judged = new Set(ver.flatMap(x => x.ids)), unverified = fs.filter(f => !judged.has(f.id))
const T = ver.filter(x => x.verdict.startsWith('真')), hard = T.filter(x => x.verdict === '真·硬伤').length
log(`第${v}卷册子对剧情案：真对不上的 ${T.length} 条，硬伤 ${hard} 条${unverified.length ? `，还有 ${unverified.length} 条没复核到` : ''}`)
return { v, whole: !lost.length && !unverified.length, checked, found: fs.length, lost, unverified, hard, T, missing }

export const meta = {
  name: 'fix-once',
  description: '一卷的真漏洞一次补到底：归病根、三人想、合议、换进章案再拆、整卷合起来换人重读，读到没有新硬伤为止',
  phases: [{ title: '归病根' }, { title: '各想补法' }, { title: '合议' }, { title: '来拆' }, { title: '合成一卷' }, { title: '整卷重读' }, { title: '复核' }],
}
/*DATA*/const DATA = {}
const A = Object.assign({}, DATA, typeof args === 'string' ? JSON.parse(args) : args)
const ag = async (p, o) => { for (let i = 0; i < 3; i++) { let x = null; try { x = await agent(p, i ? { ...o, label: o.label + '·再' + i } : o) } catch (e) { x = null } if (x) return x } return null }
const QMAX = A.qmax || 2
const v = A.v, ROOT = A.root, RMAX = A.rmax || 4
const RULE = S => `你在替一部中文长篇冒险小说《九鼎镇气》补漏洞。作者的原话：「尽可能地直接一次性把它补到最好，不要再去留下什么，再改第二遍第三遍。」「如果说漏洞实在大，那我们就毁掉重造，造出更好的剧情，没有任何逻辑漏洞，没有任何剧情漏洞。」「再去修改的时候，千万不要再出现新的问题，这是最可怕的事情。」

【地方】只读这个目录：${S}。不许用 git，不许碰仓库；除了我点名叫你写的那一个文件，什么都不写。非要写小脚本，先跑 mktemp -d 新建一个只归你用的目录，写在那里头；除了你自己这样新建的目录，任何文件、任何目录都不许删、不许挪、不许改名。
- 必读.md：世界规律、鼎怎么运转、气、动机、日历。先读。
- 卷${v}_场次.md：整卷的精简本（用 Read 分几次读）。
- python3 ${S}/章.py 64-66　打出这几章的完整剧情案，一次最多三章（以它为准）。
- python3 ${S}/牵.py 64　要动哪一章，先看它牵着什么：本章的埋、兑、物、钩，和全书别处提到这一章的每一句。
- python3 ${S}/查.py '正则' 60 40　全书搜。凡是你要立的说法，都先搜一遍前头说过没有、后头用着没有。
${v === 1 ? '- 第001章_不死药.md、第002章_提灯人.md：已经写成的正文。第1章封版，一个字不能动；第2章在等作者定稿，也不动。\n' : ''}${A.ideas ? `- ${A.ideas}：主笔的人自己先想好的补法，当底子用。你有更好的就换掉，写明好在哪里。\n` : ''}
【补洞的规矩】
1. 先治病根。同一件东西、同一个人的一个念头、同一条规矩、同一场戏上冒出来的几条洞，合成一个补法，牵着的章一起改。
2. 改字能好的，就改字、就删，不添解释。
3. 一场戏身上压着几条硬伤、要添新规矩新人才圆得上的，不要再一句一句地堵，整场推倒重造。新的一场要比旧的好看：险更真，人更狠，话更疼，读者更放不下。旧场里已经埋下的伏笔、后面要兑的东西、日子、每件东西在谁手里，拿 牵.py 列出来一样一样接住；接不住的，连后面那几章一起改。
4. 每一个补法都要过五问：①立了什么新的事（谁、什么东西、什么时辰、谁知道）？②这件事拿去全书搜，前头有没有相反的话，后头有没有该跟着改的地方？③说话的人凭什么知道？④在场的旁人会怎样，最省事的那条路堵上没有？⑤从上一章末尾走到这一章，再走到下一章开头，还顺不顺？
5. 最好的补法是让洞自己变成戏：对手的算计、人的私心、当场的险、一句说到痛处的话。不要写成一句解释，也不要为了补一个小洞把好好的一场戏压平。
6. 人说话要像那个人：老头关中话，短、硬、不解释；钱满河南话，嘴碎算账；沈鸢话少；苏衍是「我」，二十三岁的记者。字句平实，一看就懂。
7. 剧情案里带「原作」「原案」「旧」的是历史记录，标着「四查」「三查」「照这一份」的为准。括号里（1222 …）（好3 …）是改稿的记号，不是正文，可以照留。〔改·…〕诸节是查漏洞的账，〔录·…〕是旧稿的记录，都不出补丁。第1、2章不出补丁。
8. 十卷正在同时补，别的卷由别的人管。要引、要改别卷说过的事，先搜 ${ROOT}/fo1/补/ 底下各卷各组的 改动.md（grep -l 就能找到，那是别卷眼下的改法，还没有定），照它的新说法写，不要两边各改一个样；别卷的文件只许看，不许动。
你的最后输出是给程序读的数据，照给定的格式交。`
const FMT = (S, k) => `【怎么写补丁】全部写进一个文件：${S}/补/卷${v}组${k}/定稿.txt（目录没有就先 mkdir -p）。每一条照这个样子，几条之间空一行：
=== 补 ch=64 holes=3,7
--- 原
章案里现在的原文，照抄，一字不差，在那一章里只出现一次。改在章案以外的节（人物卡、物总表、规律、知情表、伏笔总账），ch 写 0，那时原文要在全书里只出现一次。
--- 止
（只有要换掉一大段、一整场的时候才写：那一段最后一句的原文。「原」写开头一句，「止」写末尾一句，中间的连着一起换掉。小改动不写这一栏。）
--- 换
换成的全文。整句删掉就空着。
--- 好在
为什么这一种最好，一两句平常话。
--- 五问
立了＝…
搜过＝…
凭啥＝…
旁人＝…
前后＝…
认定不必改、或者一改反而更坏的，写成：
=== 不改 hole=12
理由
（格式里 === 和 --- 要顶格。同一句话上有几处改动，合成一条。一条补丁牵动别的章、人物卡、物总表的，那些地方也各写一条。）
写完跑 python3 ${S}/贴.py 补/卷${v}组${k} 。它把补丁真的换进章案，写出 ${S}/补/卷${v}组${k}/改后_第NNN章.md（换好以后的整章）和 改动.md（原句对新句）。它报 ✗ 就修好再跑，一直到 ✓。`
const ROOTS = { type: 'object', required: ['groups'], properties: { groups: { type: 'array', items: { type: 'object', required: ['title', 'holes', 'roots'], properties: {
  title: { type: 'string', description: '这一组管什么，例如「水与车：第31—36章」' }, holes: { type: 'array', items: { type: 'integer' } },
  roots: { type: 'array', items: { type: 'object', required: ['name', 'holes', 'size', 'chapters', 'why'], properties: { name: { type: 'string', description: '病根，一句话' }, holes: { type: 'array', items: { type: 'integer' } }, size: { type: 'string', enum: ['改字', '改一场', '重造'] }, chapters: { type: 'array', items: { type: 'integer' }, description: '牵着哪几章' }, why: { type: 'string', description: '为什么定这个大小' } } } } } } } } }
const PLAN = { type: 'object', required: ['fixes'], properties: { fixes: { type: 'array', items: { type: 'object', required: ['root', 'holes', 'options', 'best', 'text', 'check'], properties: {
  root: { type: 'string' }, holes: { type: 'array', items: { type: 'integer' } }, options: { type: 'string', description: '两三种候选补法，一种一句' }, best: { type: 'string', description: '取哪一种，好在哪里' },
  text: { type: 'string', description: '落到章案里的字句：第几章，原句→新句；重造的，把新的一场从头到尾写出来' }, check: { type: 'string', description: '五问逐条答；重造的，把旧场的埋、兑、物、日子怎么接住一样一样列出来' } } } } } }
const DONE = { type: 'object', required: ['ok', 'patches', 'covered', 'skipped', 'note'], properties: { ok: { type: 'boolean', description: '贴.py 最后一遍是不是 ✓' }, patches: { type: 'integer' }, covered: { type: 'array', items: { type: 'integer' } }, skipped: { type: 'array', items: { type: 'integer' } }, note: { type: 'string', description: '重造了哪几场、动了哪几处设定，几句话' } } }
const ATT = { type: 'object', required: ['read', 'problems'], properties: { read: { type: 'string', description: '实际读了哪些改后的章' }, problems: { type: 'array', items: { type: 'object', required: ['patch', 'severity', 'problem', 'evidence', 'suggest'], properties: {
  patch: { type: 'integer', description: '第几条补丁（改动.md 里的号码）；某个漏洞根本没有堵上，填 -1' }, severity: { type: 'string', enum: ['必须改', '小事'] }, problem: { type: 'string' }, evidence: { type: 'string', description: '两边的原句都抄出来，写明第几章' }, suggest: { type: 'string' } } } } } }
const MERGE = { type: 'object', required: ['ok', 'dir', 'chapters', 'changes', 'rulings'], properties: { ok: { type: 'boolean' }, dir: { type: 'string', description: '合贴.py 打印的新目录' }, chapters: { type: 'array', items: { type: 'string' }, description: `合贴.py 打印的「卷${v}_细…章.md」文件名，照抄` }, changes: { type: 'array', items: { type: 'string' }, description: '改动_1.md、改动_2.md……' }, rulings: { type: 'string', description: '各组打架的地方怎么定的，几句话' } } }
const F = { type: 'object', required: ['findings', 'read'], properties: { read: { type: 'string', description: '实际通读了哪些文件' }, findings: { type: 'array', items: { type: 'object', required: ['ch', 'quote', 'ask', 'evidence', 'searched', 'severity', 'fix', 'affects'], properties: {
  ch: { type: 'integer' }, quote: { type: 'string', description: '原句照抄，写清第几场' }, ask: { type: 'string', description: '读的人会问的那一句，或打架的两句' }, evidence: { type: 'string' }, searched: { type: 'string', description: '搜过什么词、看见什么' }, severity: { type: 'string', enum: ['硬伤', '软伤'] }, fix: { type: 'string' }, affects: { type: 'string' } } } } } }
const V = { type: 'object', required: ['verdicts'], properties: { verdicts: { type: 'array', items: { type: 'object', required: ['ids', 'ch', 'verdict', 'reason', 'original', 'replacement', 'checked'], properties: {
  ids: { type: 'array', items: { type: 'integer' } }, ch: { type: 'integer' }, verdict: { type: 'string', enum: ['真·硬伤', '真·软伤', '已有交代', '不成立', '不值得动'] }, reason: { type: 'string' }, original: { type: 'string', description: '要改的那一句，照抄' }, replacement: { type: 'string', description: '最好的改法，直接能用的字句' }, checked: { type: 'string', description: '五问' } } } } } }

const holeText = (S, holes, ids) => holes ? `这一组的漏洞（全文）：\n${JSON.stringify(holes.filter(h => ids.includes(h.id)))}` : `这一组的漏洞，全文这样看：python3 ${S}/洞.py ${v} ${ids.join(',')}（一次最多十五条，分几次看完，一条不许漏）。`

async function round(S, r, holes, all) {
  // 归病根
  let gs = null
  const g0 = await ag(`${RULE(S)}

【你的差事：归病根】${holes ? `下面是这一卷换人重读以后，复核过的真漏洞：\n${JSON.stringify(holes)}` : `读 ${S}/卷${v}_真漏洞_简.md：这一卷复核过的真漏洞，一条一条都在。`}
先把整卷的精简本读完，再把每一条漏洞归到它的病根上：同一件东西、同一个人的一个念头、同一条规矩、同一场戏。然后给每个病根定大小：
- 改字：改几个字、删一句就好。
- 改一场：一场戏里几处一起动。
- 重造：这一场或这一段身上压着三条以上硬伤，或者非添新规矩、新人才圆得上，或者人物最省事的那条路怎么也堵不住。整场推倒，重新造一场更好看的。
最后把病根分成 ${Math.max(1, Math.ceil(all.length / 42))} 组上下，交给几拨人同时去补：每组不超过五十条；挨着的章尽量放在一组；一个病根横跨几章的，整个放进一组；两组之间动到同一章的越少越好。每一条漏洞的号码都要有着落，恰好在一组里，一条不许漏。`, { label: `归病根·${r}`, phase: '归病根', schema: ROOTS })
  gs = (g0 && g0.groups || []).filter(g => g.holes.length)
  if (!gs.length) return { err: '归病根没有交回' }
  const seen = new Set(); gs.forEach(g => { g.holes = g.holes.filter(h => all.includes(h) && !seen.has(h) && seen.add(h)) })
  const miss = all.filter(h => !seen.has(h)); if (miss.length) { log(`归病根漏了 ${miss.length} 条，补进各组`); miss.forEach((h, i) => gs[i % gs.length].holes.push(h)) }
  const big = gs.flatMap(g => g.roots.filter(x => x.size === '重造').map(x => x.name)); log(`第${v}卷第${r}轮：${all.length} 条归成 ${gs.reduce((n, g) => n + g.roots.length, 0)} 个病根、${gs.length} 组；要重造的 ${big.length} 处`)
  const ANG = [
    ['根治', '你这一路只想一件事：病根在哪儿，怎么动最少的地方把整串洞一起治掉。先看删掉哪几个字、换掉哪几个字，这一串就都没了；定了「重造」的，想哪一场、哪一个安排是多余的，推掉它，后面几章反而更顺。'],
    ['成戏', '你这一路只想一件事：怎么让这个洞自己变成戏。读者问「他为什么不这么做」，就叫人物当场去做，做不成；读者问「他怎么知道」，就让「知道」这件事本身变成一个险、一句顶嘴、一个人的底牌。定了「重造」的，把新的一场从头到尾写出来：谁先动、谁被逼到哪儿、哪一下翻过来、章末悬着什么，要比旧的好看得多。'],
    ['前后', '你这一路只想一件事：前后几十章接不接得上。每一个补法都拿到全书里去搜、去走：前头哪一句已经把它堵死了，后头哪一章正等着它，哪几处要跟着改。定了「重造」的，先跑 牵.py，把旧场身上牵着的埋、兑、物、日子列成清单，再造一场每一样都接得住的。'],
  ]
  const res = await pipeline(gs.map((g, i) => ({ ...g, k: i + 1 })),
    async g => (await parallel(ANG.map(([k, a]) => () => ag(`${RULE(S)}\n\n【你的差事】${a}\n这一组管的是：${g.title}。病根与大小（定大小的人的看法，你可以改）：${JSON.stringify(g.roots)}\n${holeText(S, holes, g.holes)}\n给每一个病根拿出补法，漏洞一条都不许漏；你要是认定哪一条不是洞，也写明凭据。`, { label: `${r}轮组${g.k}·${k}`, phase: '各想补法', schema: PLAN }).then(x => ({ k, ...x }))))).filter(x => x && x.fixes),
    async (plans, g) => ag(`${RULE(S)}

【你的差事：合议】这一组管的是：${g.title}。三个人各自交了补法，都在下面。一个病根一个病根地比，挑最好的那一种，也可以取两家之长，写成定稿。
${holeText(S, holes, g.holes)}

${FMT(S, g.k)}

跑出 ✓ 以后，把 改后_第NNN章.md 一章一章从头读一遍：人在哪儿、东西在谁手里、谁知道什么、天色钟点，不许互相打架；重造的那一场要比旧的好看。不满意就改定稿、再跑、再读。漏洞号码 ${g.holes.join(',')} 每一条都要么堵上、要么写进「不改」。

三个人的补法：${JSON.stringify(plans)}`, { label: `${r}轮组${g.k}·合议`, phase: '合议', schema: DONE }),
    async (d, g) => {
      const dir = `${S}/补/卷${v}组${g.k}`; let left = []; const hist = []
      if (!d) return { k: g.k, err: '合议没有交回' }
      for (let q = 0; q < QMAX; q++) {
        const L = [['读者', `你是最挑剔的读者，花钱买的书。把 ${dir}/改后_第NNN章.md 一章一章连着读，前一章、后一章用 章.py 打出来接着读。专找补丁自己带进来的新毛病：人不可能知道、东西凭空出来、时辰对不上、旁人该有反应没有、更省事的路又冒出来、把一场好戏压平了、话不像那个人说的。整场重造的，拿旧场（章.py 打得出）跟新场比：新场不如旧场好看，也算「必须改」。`], ['账房', `你是最较真的账房。照 ${dir}/改动.md 一条一条，把新立的事实（人、物、时间、数目、谁知道）拿到全书里去搜，找相反的说法、找该跟着改而没有改的地方；旧场里的埋、兑、物，用 牵.py 对着看有没有丢；再看每一条漏洞是不是真的堵上了。`], ['常人', `你坐在每一个人的位子上走一遍：主角这几个人、对手、旁边看热闹的人，每一个都是脑子清楚的常人。看 ${dir}/改后_第NNN章.md，每走一步就问：换了我，最省事的一步是什么？他为什么没有那么做，页上说没说？对手此刻知道什么、最稳当的一步是什么？老头这一句，后头有没有哪一章证明它是假的（他可以说一半、可以不答，不能说假话）？这几句话是不是这个人说得出来的？`]]
        const got = await parallel(L.map(([k, p]) => () => ag(`${RULE(S)}\n\n【你的差事：来拆】${p}\n这一组管的是：${g.title}。\n${holeText(S, holes, g.holes)}\n补丁已经换进章案：改了什么在 ${dir}/改动.md，换好的整章在 ${dir}/ 底下 改后_第NNN章.md，设定诸节在 改后_设定.md。${q ? `前头已经拆过 ${q} 轮，你是没有看过的人，从头看。` : ''}你的本事就是拆它，拆不动才算过关。只报真毛病，每一条拿出凭据；真拆不动就交一张空表，不要硬凑。`, { label: `${r}轮组${g.k}·拆${q + 1}${k}`, phase: '来拆', schema: ATT })))
        const gone = got.filter(x => !x).length; if (gone) return { k: g.k, hist, pend: got.filter(Boolean).flatMap(x => x.problems), err: `第${q + 1}遍拆有 ${gone} 路没有交卷，不算过关` }
        const a = got.flatMap(x => x.problems)
        hist.push(a.length); left = a
        if (!a.length) break
        const hard = a.some(x => x.severity === '必须改')
        const z = await ag(`${RULE(S)}

【你的差事：退回重想】补丁叫人拆出了毛病，都在下面。大的小的都要治好；你认定拆的人看错了的，在那一条的「好在」里写明凭据。换一种补法也行，退回原文只删不添也行。${q >= 1 ? '同一处已经拆过不止一回还站不住的，不要再打补丁，把那一场推倒重造。' : ''}
${holeText(S, holes, g.holes)}

直接改 ${dir}/定稿.txt（先读它，再用 Edit 改，没有毛病的不动）。${FMT(S, g.k)}
跑出 ✓ 以后，把动过的那几章 改后_第NNN章.md 从头读一遍，前后接得上才交。

拆出来的毛病：${JSON.stringify(a)}`, { label: `${r}轮组${g.k}·重想${q + 1}`, phase: '来拆', schema: DONE })
        if (!z) return { k: g.k, hist, pend: a, err: `第${q + 1}遍重想没有交卷` }
        if (!hard && q >= 1) { left = []; break }
      }
      return { k: g.k, hist, left: left.length }
    })
  return { gs: gs.map(g => ({ title: g.title, n: g.holes.length, big: g.roots.filter(x => x.size === '重造').map(x => x.name) })), res }
}
const mend = (S, r, P) => parallel(P.map(p => () => ag(`${RULE(S)}

【你的差事：退回重想】这一组管的是：${p.title}。补丁叫人拆出了毛病，都在下面。大的小的都要治好；你认定拆的人看错了的，在那一条的「好在」里写明凭据。换一种补法也行，退回原文只删不添也行。同一处已经拆过不止一回还站不住的，不要再打补丁，把那一场推倒重造。
${holeText(S, p.full, p.holes)}

直接改 ${S}/补/卷${v}组${p.k}/定稿.txt（先读它，再用 Edit 改，没有毛病的不动）。${FMT(S, p.k)}
跑出 ✓ 以后，把动过的那几章 改后_第NNN章.md 从头读一遍，前后接得上才交。

拆出来的毛病：${JSON.stringify(p.problems)}`, { label: `${r}轮组${p.k}·接着重想`, phase: '来拆', schema: DONE })))
const merge = (S, r, next) => ag(`${RULE(S)}

【你的差事：合成一卷】几组人同时补了第${v}卷，各自的定稿在 ${S}/补/卷${v}组1、组2……底下。跑：python3 ${S}/合贴.py ${v} ${next}
它会报哪几条叠在一起、哪几条贴不上。然后把 ${S}/补/卷${v}_改动合.md 从头读到尾（各组的改动照章排好了），找两样：一样是叠在一起的，一样是没有叠、可是两组说法打架的（同一件东西两个去处、同一句话两种说法、同一个钟点两个数、这一组删掉的那一组还在用）。
每一处你来定，取最好的那一种，写进 ${S}/补/卷${v}统稿.txt，写法：
=== 撤 组2:5
（撤掉第2组第5条；要合成一条的，先把两条都撤掉，再写一条新的）
=== 补 ch=64 holes=3
--- 原
…
--- 换
…
--- 好在
…
--- 五问
立了＝…
搜过＝…
凭啥＝…
旁人＝…
前后＝…
（原文照现在快照里的原文，不是某一组改过的。）写完再跑 合贴.py，一直到它打印「✓ 新的一份在……」。新目录就是 ${next}。它会打印 卷${v}_细…章.md 的名字和 改动_N.md 有几份，照抄交回。`, { label: `合成一卷·${r}`, phase: '合成一卷', schema: MERGE })

const HUNT = S => `你在替一部中文长篇冒险小说《九鼎镇气》挑逻辑漏洞、剧情漏洞。作者的原话：「用最极度苛刻的眼光去寻找一切的逻辑问题、剧情漏洞……前后对不上的地方、让人细想就觉得不合理的地方，千万不要出现。」这一卷刚补过一遍，你没有看过以前的稿子，从头读。

【只读】不许改、不许删、不许挪任何文件，不许用 git；非要写小脚本，先跑 mktemp -d 新建一个只归你用的目录，写在那里头，别处一概不碰。只读这个目录：${S}
- 必读.md：世界规律、鼎怎么运转、气、动机、日历。先读完（用 Read 分几次读）。
${v === 1 ? '- 第001章_不死药.md、第002章_提灯人.md：已经写成的正文（不能动）。\n- 已知待作者定.md：这几处已经列给作者，不要再报。\n' : ''}- 卷N_场次.md：那一卷的精简本。python3 ${S}/章.py 64-66 打出完整剧情案（一次最多三章）。python3 ${S}/查.py '正则' 60 40 全书搜。
【先懂再挑】故事的前提（有气、有望气的眼、鼎是泵、玉能认血、秦代的人躺着没死）是设定，不算漏洞；同一条设定前后说得不一样、规矩用了又破，才是漏洞。括号里（1222 …）（好3 …）是改稿的记号。带「原作」「原案」「旧」的是历史记录，标着「四查」「三查」「照这一份」的为准；两处都还是活的说法而互相打架，算漏洞。〔改·…〕〔录·…〕诸节是账，不用查。正文还没有写，剧情案是写作的依据；「这一句怎么写还没写细」不是漏洞。
【每一条都要做到】引出原句，写清第几章第几场；说清楚读的人会问哪一句话，或者把打架的两句都抄出来；报之前先在快照里搜过，已经答清楚的不要报；不报文笔、节奏、好坏。只报：前后对不上（时间、地点、东西在谁手里、谁在场、伤在哪、数目、称呼、引文不是原话）；人不可能知道的事他却知道；该知道的却忘了；正常人当场会走的最省事的路他没走而书里没有交代；旁边的人看见了却没反应；对手放着更省事的办法不用；世界规律自己破了自己；物理和生活常识不通；太巧；说了要兑的没有兑。
分轻重：硬伤＝花钱买书的人读到这里当场就会停下来、出戏；软伤＝合上书细想才觉得别扭。真读不出毛病，就少报，不要硬凑。你的最后输出是给程序读的数据，照给定的格式交。`
async function reread(S, m, r) {
  const ch = m.chapters.map(f => f.split('/').pop()), cg = m.changes.map(f => f.split('/').pop())
  const J = ch.map((f, i) => [`读者${i + 1}`, `【你这一路：一个最挑剔的普通读者】逐场通读 ${f}（前面的先看 卷${v}_场次.md${v > 1 && i === 0 ? ` 与 卷${v - 1}_场次.md 的最后三章` : ''}）。你花钱买书，脑子清楚，爱较真。一句一句往下走，每走一步都停下来问：这个人此刻看得见什么、知道什么、怕什么、想要什么？换了我，我会怎么做？他为什么没有那么做？旁边那个人为什么不拦、不问、不喊？对手为什么不用更省事的法子？这件事有没有太巧？上一场末尾到这一场开头，人、东西、天色、伤口接不接得上？有人死了、有人救了他、家叫人砸了，在场的人有没有该有的反应？`])
  for (let i = 0; i < ch.length; i += 2) J.push([`账房${i / 2 + 1}`, `【你这一路：一个最较真的账房】逐场通读 ${ch.slice(i, i + 2).join(' 与 ')}（前面的先看 卷${v}_场次.md）。给每一场记一笔账：日子、钟点、天光、天气、在哪儿、几个人在场、每一件东西此刻在谁手里、身上哪儿有伤、灯里有没有油、几天没吃、钱、数目，一场接一场对：东西有没有凭空出现、凭空没了；人有没有分身；从甲地到乙地的钟点够不够；引别章的话是不是原话；日子跟 必读.md 的日历合不合；物理和生活常识通不通。`])
  J.push(['对手与知情', `【你这一路：对手的椅子，和谁在什么时候知道什么】通读 卷${v}_场次.md。一、替每一个对手把这一卷从头走一遍：他此刻知道什么、要什么、手里有什么人什么钱，最省事最稳当的一步是什么，为什么没有走；他的几道安排有没有互相拆台；他怎么那么快就知道。二、一章一章记主角这几个人各自此刻知道哪些事、从哪儿知道的：有没有说出他还不可能知道的事，有没有忘了刚听过的事，有没有哪一章说「头一回」而前头已经有过。`])
  J.push(['东西与规矩', `【你这一路：一条线从头拽到尾】通读 卷${v}_场次.md 与 必读.md。一、每一件要紧的东西从头一回露面追到卷末（再用 查.py 追到后面各卷）：从哪儿来、在谁手里、怎么没的、有没有同时在两处。二、把每条规矩拆成能验的句子，拿这一卷每一场去量：哪一场破了规矩，哪一件事照规矩应当发生而没有发生。三、卷首的麻烦到卷尾是不是真靠前头埋下的东西解开的。`])
  cg.forEach((f, i) => J.push([`专查改动${i + 1}`, `【你这一路：专拆这一回的改动】读 ${f}，每一条都有原句和改后的句子。逐条拿到章案里，连着上一场末尾、下一场开头读，问五问：①它立了什么新事实？②全书别处（用 查.py 搜）有没有相反的说法、有没有该跟着改而没有改的地方？③说话的人凭什么知道？④在场的旁人会怎样，最省事的那条路堵上没有？⑤从上一章末尾走到这一章，再走到下一章开头，还顺不顺？通不过任何一问的都报。整场换过的，看旧场埋下的东西新场接住了没有。`]))
  J.push(['接头', `【你这一路：跟前后两卷的接头】${v > 1 ? `先读 卷${v - 1}_场次.md 的最后四章，再读 卷${v}_场次.md 的头四章` : `先读第1、2章正文，再读 卷1_场次.md 的头四章`}；${v < 10 ? `然后读 卷${v}_场次.md 的最后四章，接着读 卷${v + 1}_场次.md 的头四章` : `然后把 卷10_场次.md 的最后四章跟第1、2章正文对着读`}。把跨过接头的每一样列成一张账：人在哪儿、身上的伤、手里的东西、剩多少钱、谁知道什么、谁跟谁正闹着什么、日子差几天、上一卷末尾许下的那一问下一卷头上接没接。再把这一卷改过的事实（${cg.join('、')}）里牵到别的卷的，一样一样到那一章去读，看那一章还站不站得住。`])
  J.push(['设定对账', `【你这一路：章案跟设定对账】把 ${cg.join('、')} 里每一处改过的事实（谁在哪儿、什么东西什么时候交给谁、谁知道了什么、哪句话换了说法、哪样东西删掉了、哪一场换了）拿关键的词到书脑快照里全书搜，凡是现行的设定节、别的章的章案里还留着旧说法的，一处一处报出来，写清在第几行、原句是什么、应改成什么。`])
  const hunt1 = (JJ, t) => parallel(JJ.map(([k, p]) => () => ag(`${HUNT(S)}\n\n${p}`, { label: `重读${r}·${k}${t}`, phase: '整卷重读', schema: F }).then(x => x && ({ k, ...x }))))
  let raw = (await hunt1(J, '')).filter(x => x && x.findings)
  const again = J.filter(j => !raw.some(x => x.k === j[0])); if (again.length) raw = raw.concat((await hunt1(again, '·再')).filter(x => x && x.findings))
  const lost = J.map(j => j[0]).filter(k => !raw.some(x => x.k === k)); if (lost.length) log('重读没有交回的路：' + lost.join('、'))
  let fs = raw.flatMap(x => x.findings.map(f => ({ by: x.k, ...f }))); fs.sort((a, b) => a.ch - b.ch); fs = fs.map((f, i) => ({ id: i + 1, ...f }))
  const n = Math.ceil(fs.length / 22), bs = Array.from({ length: n }, (_, i) => fs.slice(i * 22, (i + 1) * 22))
  const vers = await parallel(bs.map((b, i) => () => ag(`${HUNT(S)}

【你这一路：复核】下面是别人报上来的漏洞。你的差事是一条一条去推翻它：回到章案原文看它引的对不对，再到书脑快照里搜。
- 书里已有清楚交代，读者读到那一章时已经知道，或者随后就会知道的，判「已有交代」，把那一句抄出来。交代只写在设定里、读者在页上看不到的，不算交代。
- 报的人看错了、问得没有道理的，判「不成立」。
- 毛病是有一点，可是读者不会在意，补了反倒叫戏变啰嗦的，判「不值得动」。
- 推不翻的，判「真·硬伤」（花钱买书的人当场停下来）或「真·软伤」。几条说的是同一个洞，合成一条判。
- 判「真」的给出最好的改法，直接写出能替换进章案的字句，再拿五问把自己的改法查一遍，写进 checked。
每一个编号（id）都要有着落，一条不许漏。

${JSON.stringify(b)}`, { label: `复核${r}·${i + 1}`, phase: '复核', schema: V })))
  const ver = vers.filter(Boolean).flatMap(x => x.verdicts), judged = new Set(ver.flatMap(x => x.ids)), unv = fs.filter(f => !judged.has(f.id))
  const T = ver.filter(x => x.verdict.startsWith('真')).map((x, i) => ({ id: i + 1, ch: x.ch, verdict: x.verdict, reason: x.reason, original: x.original, replacement: x.replacement, checked: x.checked }))
  return { err: lost.length || unv.length ? `重读少 ${lost.length} 路、没有复核到的 ${unv.length} 条` : null, unverified: unv, found: fs.length, lost, T, hard: T.filter(x => x.verdict === '真·硬伤').length }
}

let S = A.base, holes = null, all = A.ids || Array.from({ length: A.n || 0 }, (_, i) => i + 1), logs = [], m = null
for (let r = A.from || 1; r <= RMAX; r++) {
  const next = `${ROOT}/${A.tag}_${r + 1}`
  let rd = null
  const first = r === (A.from || 1)
  if (first && A.start === 'fix') { const z = await mend(S, r, A.pend); if (z.some(x => !x || !x.ok)) return { v, err: '接着重想没有交齐', S, r, z, logs } }
  else if (!(first && A.start === 'merge')) { rd = await round(S, r, holes, all); if (rd.err) return { v, err: rd.err, S, logs }; if (rd.res.some(x => !x || x.err)) return { v, err: '有的组没有拆完', S, r, rd, holes, logs } }
  m = await merge(S, r, next)
  if (!m || !m.ok) return { v, err: '合成一卷没有成', S, r, m, rd, logs }
  const h = await reread(next, m, r)
  if (h.err) return { v, err: h.err, S: next, r, h, logs }
  if (r === (A.from || 1) && A.extra && A.extra.length) { h.T = h.T.concat(A.extra).map((x, i) => ({ ...x, id: i + 1 })); h.hard = h.T.filter(x => x.verdict === '真·硬伤').length; log(`并进全书线上另核实的 ${A.extra.length} 条`) }
  logs.push({ r, dir: next, groups: rd && rd.gs, tear: rd && rd.res, rulings: m.rulings, found: h.found, lost: h.lost, real: h.T.length, hard: h.hard })
  log(`第${v}卷第${r}轮合成以后换人重读：报 ${h.found} 条，真的 ${h.T.length} 条，硬伤 ${h.hard} 条`)
  S = next; holes = h.T; all = h.T.map(x => x.id)
  if (!holes.length) break
  if (!h.hard && r > (A.from || 1)) { // 只剩软伤：最后补一遍、拆过、合上就交
    const e = await round(S, r + 1, holes, all); if (e.err || e.res.some(x => !x || x.err)) return { v, err: '末一轮没有拆完', S, r: r + 1, e, holes, logs }
    const nx = `${ROOT}/${A.tag}_${r + 2}`; const mm = await merge(S, r + 1, nx)
    logs.push({ r: r + 1, dir: nx, groups: e.gs, tear: e.res, last: true }); if (mm && mm.ok) { S = nx; holes = [] }
    break
  }
}
return { v, final: S, left: holes, logs }

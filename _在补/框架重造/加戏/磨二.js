export const meta = {
  name: 'vol1-recheck',
  description: '第一卷重修以后，两个人查新改的地方有没有新漏洞',
  phases: [{ title: 'Check' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/读本'
const R = '/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造'
const S = { type: 'object', properties: {
  items: { type: 'array', items: { type: 'object', properties: {
    ch: { type: 'integer' },
    level: { type: 'string', enum: ['塌', '穿', '小'], description: '塌：不改就站不住。穿：读者当场会问、会放下书。小：对不上或不顺，不碍大局' },
    quote: { type: 'string', description: '照抄原文，要能一字不差搜到' },
    against: { type: 'string', description: '跟它顶着的那一句或那件事，写明第几章；不是漏洞就写读者心里会怎么想' },
    why: { type: 'string' },
    fix: { type: 'string', description: '能直接替换 quote 的话，照原文口气写；要删就写「删」；要动一整场就说清楚怎么动' } },
    required: ['ch', 'level', 'quote', 'against', 'why', 'fix'] } },
  keep: { type: 'array', items: { type: 'string' }, description: '千万别动的地方' },
  big: { type: 'string', description: '从整卷看，最该动的三样，照要紧的次序说' },
}, required: ['items', 'keep', 'big'] }
const head = `长篇探险小说《九鼎镇气》第一卷的新稿，41章。头两章是写好的正文，第3章往后是逐章的剧情本子，正文以后照着它铺开写，会长三四倍。作者要的是世界上最好看、最上瘾、没有一处逻辑漏洞和剧情漏洞的探险小说。
在 ${D}/：01章.txt 到 41章.txt。照次序一章一章从头读到末了，一段也不跳。一回读两万字左右，用 python3 -c 分段打印。
`
const tail = `
报以前自己先推翻一遍：往前往后找找，书里是不是已经答了；查不实的不报。每一条都要能照着改，fix 写成能直接替换进去的话，照原文的口气，短，不许为了补一处又立出新的事来。能删能改字就不添。没有毛病的地方别硬找。只许读，不许改任何文件。回话用中文，平常话。`
const logic = part => head + `你查漏洞。先读 ${R}/主梁.md（全书的底牌，跟这份新稿对不上的地方以新稿为准，只留意底牌本身：谁点的火、谁是谁、鼎和赵阙到底怎么回事），再读完41章，重点一场一场走：${part}。
替每一拨人坐到椅子上想：他手里有什么，晓得什么，他为什么不走最省事的那条路？苏衍、老头、钱满、陈队、沈鸢、联络员、阎把头、短夹克、端饭盒的、黎东来、婶子、豁子他叔、丁家后生，一个都不许为了剧情犯傻。
手里拿着账往下记：人在哪儿、谁在场；身上手里有什么，什么时候到手、什么时候没了；伤；谁在什么时候知道了什么；日子钟点、天黑天亮、路要走多久；立过的规矩（血按门要自愿；铜、血、四步；蛾子；鼎学人；死气在低处；端饭盒的搁下碗才动手、没有判不动命；赵阙只晓得苏衍身上的事、从不撒谎）后头守没守；开过的口子合上没有。` + tail
const more = `
这一稿刚照五个读者的意见大改过一遍，新写或者动得多的是：第5章（煤检站那一段）、16、19（钻柜子）、24（贼洞、河倒着流）、27、28（后半截）、29（灭灯以后的林子、走回原地）、30、31（六枚钱、塑料裹指头、为啥要开石门）、32、33（后半截，六顶帽子）、34（借着那口气往上爬、摸夯窝的底）、37（邮政所的女人）、38、39、40、41。改过的地方最容易改出新毛病，一句一句对。
还要替读者看一样：主角为了剧情犯傻没有；对头为了剧情放水没有；同一个招数又来没有；读一遍能不能懂。`
const who = [
  ['查漏前半', logic('第1章到第25章') + more],
  ['查漏后半', logic('第24章到第41章') + more],
]
const r = await parallel(who.map(([n, p]) => () => agent(p, { label: n, phase: 'Check', schema: S }).then(x => ({ who: n, ...x }))))
return r.filter(Boolean)

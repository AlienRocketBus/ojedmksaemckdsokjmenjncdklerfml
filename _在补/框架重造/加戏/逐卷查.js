export const meta = {
  name: 'logic-by-volume',
  description: '十卷每一章都从头走一遍，专找逻辑漏洞、剧情漏洞、指错的章号',
  phases: [{ title: 'Check' }],
}
const D = '/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造'
const S = { type: 'object', properties: {
  holes: { type: 'array', items: { type: 'object', properties: {
    ch: { type: 'integer' }, level: { type: 'string', enum: ['塌', '穿', '小'] }, quote: { type: 'string' }, against: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } },
    required: ['ch', 'level', 'quote', 'against', 'why', 'fix'] } },
  refs: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, fix: { type: 'string' }, proof: { type: 'string' } }, required: ['ch', 'quote', 'fix', 'proof'] } },
  loops_open: { type: 'array', items: { type: 'string' } },
  walked: { type: 'string', description: '哪些章逐场走过，哪些没有，照实说' },
}, required: ['holes', 'refs', 'loops_open', 'walked'] }
const base = `你查的是长篇探险小说《九鼎镇气》的逐章剧情案，正文照它写。作者要的是从头到尾没有一处逻辑漏洞、剧情漏洞，环环合上。
先读全书主梁 ${D}/主梁.md（一定读完，它讲的是全书的底牌；里头个别细处没有跟上新改的戏，以逐章案为准，这种不用报），再把分给你的章从头到尾，一章一章，一场一场走一遍。
看章的命令：cd ${D}/加戏 && python3 看.py 卷 全 章 章 …（卷是数字；全＝全章，场＝只看场次跟钩，栏＝揭示、埋、兑、物那几栏；不写章号＝整卷）。一回输出有长短限制，分几回看。别的卷随时查，也可以 grep ${D}/加戏/出/卷*.md。章号是文件里的号，301 往上的是新添的章，先后以文件里的次序为准。
走的时候，手里拿着这几本账，一场一场往下记：人在哪儿、谁在场；手里身上有什么（灯、刀、玉、本子、绳、鞋、药、钱、水、油、吃的）；哪儿伤了、好了没有；谁知道了什么、什么时候知道的；日子、钟点、天黑天亮、月亮、潮水、路要走多久；每一股烫了几天、剩几股；前头立过的规矩（怎么招它、怎么避它、什么救得了什么救不了）后头守没守。再替每一个在场的人问一句：他为什么不走最省事的那条路？
报三样：
一、holes：level 填 塌（不改剧情就站不住）、穿（读者当场会问）、小（对不上，不碍大局）。quote 照抄原句，要能在 出/ 那份文件里一字不差搜到、只搜到一处；against 抄出跟它顶着的那一句，写明第几章；fix 是能直接替换 quote 的整句，照原文的口气写，一句话能补上的不写两句，不许为了补一处又立出新的事来。报以前自己先推翻一遍：翻别的章看有没有已经交代过。查不实的不报。
二、refs：埋、兑、物、去向里指的章号，对过去看一眼，那一章里真有这件事没有（拆过章的，事情可能挪到了旁边那一章）。指错的，quote 照抄那一小段，fix 写改好的，proof 写新指的那一章里的原句。
三、loops_open：这几章里开了口子、到全书末了也没有合上的。
只许读，不许改任何文件。回话用中文，平常话。`
const jobs = [
  ['卷1', '卷1 全卷（第3章到末一章），对着正文第1、2章：/home/user/ojedmksaemckdsokjmenjncdklerfml/九鼎镇气/正文/第001章_不死药.md、第002章_提灯人.md'],
  ['卷2', '卷2 全卷，接头看卷1末三章'],
  ['卷3', '卷3 全卷，接头看卷2末三章'],
  ['卷4', '卷4 全卷，接头看卷3末三章'],
  ['卷5-6', '卷5、卷6 全卷，接头看卷4末三章'],
  ['卷7-8', '卷7、卷8 全卷，接头看卷6末三章'],
  ['卷9', '卷9 全卷，接头看卷8末三章'],
  ['卷10前', '卷10 从头到第276章（照文件次序，连 301、302、303），接头看卷9末四章、卷5第127—134章和351、353'],
  ['卷10后', '卷10 从第276章到末一章（照文件次序，连 304—309），接头看第257—275章的场次；再拿全书十卷的钩和埋，对一对末了哪些口子没有合上'],
]
phase('Check')
const r = await parallel(jobs.map(([n, w]) => () => agent(`${base}\n\n分给你的：${w}`, { label: `查:${n}`, phase: 'Check', schema: S }).then(x => ({ who: n, ...x }))))
return r.filter(Boolean)

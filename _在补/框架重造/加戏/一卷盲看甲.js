export const meta = {
  name: 'vol1-blind-and-logic-a',
  description: '五个没读过的人只看第一卷，两个查漏的人从头走一遍',
  phases: [{ title: 'Read' }, { title: 'Check' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/书稿_一甲'
const R = '/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造'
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
手上是长篇探险小说《九鼎镇气》的第一卷，28章。头两章是写好的正文；第3章往后是故事本子，一章一章把发生的事、说的话讲出来，正文写出来会比它长两三倍，景、动静、心里头的滋味都会铺开。你当成有人坐在对面把这本书讲给你听。
在 ${D}/：先读 01章.txt、02章.txt，再读 03到28章.txt，照次序读到末了，一段也不要跳。文件长，拿 python3 -c "print(open('路径').read()[起:止])" 一段一段地看，一回两万字。别去翻别的目录，别的书稿、笔记都不要看。
像平常看书那样读，读完照实说。没有人等着听好话，说好听的没有用；也不必为了显得会挑刺硬找毛病。心里怎么想就怎么说。
分数照这把尺子：50 是网上随手翻到的一般小说；70 是能出版的；85 是《鬼吹灯》《盗墓笔记》里最好的那几卷；95 以上是你这辈子读过的最好的探险小说。给多少分都行，要跟你心里的感觉一致。
tension 每一章都要写。put_down：你真想放下、走神、想跳过去的地方。confused：看不明白的。not_believed：心里嘀咕「这不对吧」的，照抄原句。repeats：同样的桥段、同样的写法来了几回看腻的。没有就空着。回话用中文，平常话。`
const who = [
  ['老书虫', '你看了十五年网络小说，盗墓、悬疑、末日都看，书架上一千多本，看过的都记得，三章不抓人就换，最烦主角被人牵着鼻子走。'],
  ['地理老师', '你在县中教地理，关中人，爱看探险、纪实，山沟河流、天气路程写错了你一眼就看得出来，人情世故写假了也难受。'],
  ['退伍工兵', '你当过八年工兵，下过坑道，排过险，塌方缺氧都见过。闲了看小说，要的是真险，假把式一看就穿。'],
  ['全职妈妈', '你带两个娃，晚上娃睡了才有一个钟头，看小说图的是忘了自己在哪儿，要心疼得起来、怕得起来，看不懂的、要记一堆规矩的，你就不看了。'],
  ['图书编辑', '你在出版社做了十二年类型小说，手上出过几本卖得好的探险小说，看一卷就晓得能不能爆，哪儿留得住人，哪儿要丢人。'],
]
const L = { type: 'object', properties: {
  holes: { type: 'array', items: { type: 'object', properties: {
    ch: { type: 'integer' }, level: { type: 'string', enum: ['塌', '穿', '小'] }, quote: { type: 'string' }, against: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } },
    required: ['ch', 'level', 'quote', 'against', 'why', 'fix'] } },
  refs: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, fix: { type: 'string' }, proof: { type: 'string' } }, required: ['ch', 'quote', 'fix', 'proof'] } },
  loops_open: { type: 'array', items: { type: 'string' } },
  walked: { type: 'string' },
}, required: ['holes', 'refs', 'loops_open', 'walked'] }
const chk = part => `你查的是长篇探险小说《九鼎镇气》第一卷的逐章剧情案，正文照它写。作者要的是没有一处逻辑漏洞、剧情漏洞，环环合上。
先读全书主梁 ${R}/主梁.md（全书的底牌，细处以逐章案为准），再读第1、2章新写的正文 ${R}/正文新/第001章_不死药.md、第002章_提灯人.md，然后把 ${R}/加戏/稿/卷01.md 整卷读一遍，重点一场一场走：${part}
看章的命令：cd ${R}/加戏 && python3 看.py 1 全 章 章 …（全＝全章，场＝只看场次跟钩，栏＝揭示、埋、兑、物那几栏）。别的卷随时查，也可以 grep ${R}/加戏/稿/卷*.md。
这一回大改过：第4章「还有一拨，要你走不到」；第6章一一〇改成就一辆车、明早八点回来，灌沙是要拖到八点，人家抢在八点以前开了门；第8章土缝顶上有个人立着吃饭，饭盒搁下又端起来，雪里一道窄口子；第9章钱满在崖畔上看见他抽了刀，老头说「搁下碗，就是要动刀咧」「当家的没有发话」；第10、11章两句；第13章塌方一架带一架追着人塌到门跟前，门跟前是一间三步见方的石头屋子；第15章门在吸屋里的气，灯灭了才按上去；第18章铜碗当烟灰缸，靴子那一场删了；第19章靴子那一场改了；第26章开篇「直了」；第29章门口那个人端着饭盒，「我搁下过一回了」；第30章红马甲删了；第3、4、5、9、12、15、21、22、25—30章都有减。第1、2章正文也重写过。后头跟着改的：第124、125、127、128、171章的饭盒，第34、51、58、126、355章指的章号。
手里拿着这几本账，一场一场往下记：人在哪儿、谁在场；手里身上有什么；伤；谁知道了什么、什么时候知道的；日子、钟点、天黑天亮、月亮、路要走多久；每一股烫了几天；立过的规矩后头守没守。再替每一个在场的人问一句：他为什么不走最省事的那条路？删掉的东西，后头还有没有人提起它。
报三样：一、holes：level 填 塌（不改就站不住）、穿（读者当场会问）、小（对不上，不碍大局）。quote 照抄原句，要能在 稿/ 那份文件（或第1、2章正文）里一字不差搜到、只搜到一处；against 抄出跟它顶着的那一句，写明第几章；fix 是能直接替换 quote 的整句，照原文的口气写，能一句话补上的不写两句，不许为了补一处又立出新的事来。报以前自己先推翻一遍，查不实的不报。二、refs：埋、兑、物、去向里指的章号，对过去看一眼，那一章里真有这件事没有；指错的，quote 照抄那一小段，fix 写改好的，proof 写新指的那一章里的原句。三、loops_open：第一卷里开了口子、到全书末了也没有合上的。
只许读，不许改任何文件。回话用中文，平常话。`
const r = await parallel([
  ...who.map(([n, w]) => () => agent(base(w), { label: `盲看:${n}`, phase: 'Read', schema: S }).then(x => ({ who: n, ...x }))),
  () => agent(chk('第1、2章正文，第3、4、5、6、7、8、9、10、11、12、311章，连它们指到后头各卷去的那些'), { label: '查漏:前半', phase: 'Check', schema: L }).then(x => ({ who: '查漏前半', ...x })),
  () => agent(chk('第311、13、15、17、18、19、21、22、23、24、25、26、27、28、29、30章，连它们指到后头各卷去的那些，和后头跟着改的那几章'), { label: '查漏:后半', phase: 'Check', schema: L }).then(x => ({ who: '查漏后半', ...x })),
])
return r.filter(Boolean)

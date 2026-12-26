export const meta = {
  name: 'vol1-blind-and-logic-e',
  description: '五个没读过的人只看第一卷，两个查漏',
  phases: [{ title: 'Read' }, { title: 'Check' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/书稿_一戊'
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
手上是长篇探险小说《九鼎镇气》的第一卷，30章。头两章是写好的正文；第3章往后是故事本子，一章一章把发生的事、说的话讲出来，正文写出来会比它长三四倍，景、动静、心里头的滋味都会铺开，你读的时候替它铺开着想。你当成有人坐在对面把这本书讲给你听。
在 ${D}/：先读 01章.txt、02章.txt，再读 03到30章.txt，照次序读到末了，一段也不要跳。文件长，拿 python3 -c "print(open('路径').read()[起:止])" 一段一段地看，一回两万字。别去翻别的目录，别的书稿、笔记都不要看。
像平常看书那样读，读完照实说。没有人等着听好话，说好听的没有用；也不必为了显得会挑刺硬找毛病。心里怎么想就怎么说。
分数照这把尺子：50 是网上随手翻到的一般小说；70 是能出版的；85 是《鬼吹灯》《盗墓笔记》里最好的那几卷；95 以上是你这辈子读过的最好的探险小说。给多少分都行，要跟你心里的感觉一致。
tension 每一章都要写。put_down：你真想放下、走神、想跳过去的地方。confused：看不明白的。not_believed：心里嘀咕「这不对吧」的，照抄原句。repeats：同样的桥段、同样的写法来了几回看腻的。没有就空着。回话用中文，平常话。`
const who = [
  ['夜班出租车司机', '你开夜班出租，后半夜趴活的时候听书、看书，探险盗墓的听了十来年，听到没劲的地方你就切歌。'],
  ['高中语文老师', '你教了二十年高中语文，学生上课偷看的探险小说你没收了一抽屉，没收完自己都看了，哪本真好、哪本唬人，你心里有数。'],
  ['修古建的木匠', '你跟着师傅修了二十多年古建，榫卯、夯土、撑架都上过手，爱看探险小说，书里写到手艺和机关，对不对你一眼就看得出来。'],
  ['十年书龄的网文老读者', '你在网上追了十年小说，订阅花过好几万，弃过的书比看完的多得多，套路见得多，开头三章不行就走人。'],
  ['剧本医生', '你给影视公司看本子，专挑哪儿塌腰、哪儿不信、哪个人物立不住，经手过两部卖得很好的探险片。'],
]
const L = { type: 'object', properties: {
  holes: { type: 'array', items: { type: 'object', properties: {
    ch: { type: 'integer' }, level: { type: 'string', enum: ['塌', '穿', '小'] }, quote: { type: 'string' }, against: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } },
    required: ['ch', 'level', 'quote', 'against', 'why', 'fix'] } },
  refs: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, fix: { type: 'string' }, proof: { type: 'string' } }, required: ['ch', 'quote', 'fix', 'proof'] } },
  loops_open: { type: 'array', items: { type: 'string' } },
  walked: { type: 'string' },
}, required: ['holes', 'refs', 'loops_open', 'walked'] }
const chk = part => `你查的是长篇探险小说《九鼎镇气》第一卷的逐章剧情案，正文照它写。作者要的是没有一处逻辑漏洞、剧情漏洞，环环合上。这一卷是推倒重写的新稿，场次里的「¶」是另起一段。
先读全书主梁 ${R}/主梁.md（全书的底牌，细处以逐章案为准），再读第1、2章新写的正文 ${R}/正文新/第001章_不死药.md、第002章_提灯人.md，然后把 ${R}/加戏/稿/卷01.md 整卷读一遍，重点一场一场走：${part}
看章的命令：cd ${R}/加戏 && python3 看.py 1 场 章 章 …（章号是旧号：3 4 5 401 7 8 403 404 9 11 12 311 13 15 17 18 19 402 21 23 24 25 405 26 27 29 28 30，就照这个次序读；旧第6章并进了401）。别的卷随时查，也可以 grep ${R}/加戏/稿/卷*.md。旧的第一卷在 ${R}/加戏/出_丙前/卷01.md，只拿来对照，不算数。栏（揭示、埋、兑、物那几栏）还空着，不用报。后九卷里跟新第一卷对不上的话另有人在找，你只管第一卷自己站不站得住、跟主梁跟底牌打不打架。
这一卷对头的打算是：头天夜里把坑清空，留灯、留梯子、留大衣和创可贴，等苏衍自己按门；他没有按，第二天早起就把两个民工搁在门口逼他，他应了，停泵的话没有传到，门就塌了；于是改「外线」，悬赏四面封，只留西南，叫他去投奔老头，由老头领他从外头把门按开；廿七夜在鼎跟前等他。要杀他的那一拨（端饭盒的严七）没有得着判词，不动刀，只拿刀割塌了土檐、锯了木头堵路；这条规矩苏衍他们到第27章才晓得。对头不是样样算得到，第18章的值班单上看得见他们一路在改。新添的是：第403、404章钱满太爷民国十八年打的洞，一屋子铜器压着的秤，墙那头豁子敲铁；考古队的陈队（陈长庚）从第13章起跟着下去，第23章死在鼎跟前；第405章把他背出去交给学生小周。老头在第4章就说明白，有三样不说，别的问啥答啥。你替这几拨人一个一个坐到椅子上想：他手里有什么，他晓得什么，他为什么不走最省事的那条路？
手里拿着这几本账，一场一场往下记：人在哪儿、谁在场；手里身上有什么（钥匙、公函、悬赏、相机、手机、井绳、灯、刀、铜的东西、那把铝壶、罩子、老婆婆那把锹、蓝边的布鞋、陈队的本子和小铲、那一块钱）；伤；谁知道了什么、什么时候知道的；日子、钟点、天黑天亮、月亮、路要走多久；立过的规矩后头守没守（两拨人的规矩，血按门，铜，四步，蛾子怕热气也怕吸，它咽走、它停憋，一口气四十、三十三，头发一绺一绺白，老头那三样在第30章还了一样）。\n后九卷已经跟着改过一回（第50、51、53、62、64、101、110、121、124、125、128、134、135、157、171、240、249、257、305、306、314、322、353、355、357、385这些章；这一稿新添的陈队、那间屋、敲三下、五毛钱、那把锹，后头还没有跟着改，这几样后头没有提到的不用报，只报跟它们顶着的），第一卷里新埋的东西到后头合不合得上，也顺手查一查，后九卷里对不上的一样报，ch 写那一章的号。
报三样：一、holes：level 填 塌（不改就站不住）、穿（读者当场会问）、小（对不上，不碍大局）。quote 照抄原句，要能在 稿/ 那份文件（或第1、2章正文）里一字不差搜到、只搜到一处；against 抄出跟它顶着的那一句，写明第几章；fix 是能直接替换 quote 的整句，照原文的口气写，能一句话补上的不写两句，不许为了补一处又立出新的事来。报以前自己先推翻一遍，查不实的不报。二、refs：空着就行。三、loops_open：第一卷里开了口子、到全书末了也没有合上的。
只许读，不许改任何文件。回话用中文，平常话。`
const r = await parallel([
  ...who.map(([n, w]) => () => agent(base(w), { label: `盲看:${n}`, phase: 'Read', schema: S }).then(x => ({ who: n, ...x }))),
  () => agent(chk('第1、2章正文，第3、4、5、401、7、8、403、404、9、11、12、311、13、15章'), { label: '查漏:前半', phase: 'Check', schema: L }).then(x => ({ who: '查漏前半', ...x })),
  () => agent(chk('第13、15、17、18、19、402、21、23、24、25、405、26、27、29、28、30章'), { label: '查漏:后半', phase: 'Check', schema: L }).then(x => ({ who: '查漏后半', ...x })),
])
return r.filter(Boolean)

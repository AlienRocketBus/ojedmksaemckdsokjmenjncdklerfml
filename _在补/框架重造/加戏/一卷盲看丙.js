export const meta = {
  name: 'vol1-blind-and-logic-c',
  description: '五个没读过的人只看第一卷，两个查漏，两个去后九卷找对不上的话',
  phases: [{ title: 'Read' }, { title: 'Check' }, { title: 'Echo' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/书稿_一丙'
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
手上是长篇探险小说《九鼎镇气》的第一卷，28章。头两章是写好的正文；第3章往后是故事本子，一章一章把发生的事、说的话讲出来，正文写出来会比它长三四倍，景、动静、心里头的滋味都会铺开，你读的时候替它铺开着想。你当成有人坐在对面把这本书讲给你听。
在 ${D}/：先读 01章.txt、02章.txt，再读 03到28章.txt，照次序读到末了，一段也不要跳。文件长，拿 python3 -c "print(open('路径').read()[起:止])" 一段一段地看，一回两万字。别去翻别的目录，别的书稿、笔记都不要看。
像平常看书那样读，读完照实说。没有人等着听好话，说好听的没有用；也不必为了显得会挑刺硬找毛病。心里怎么想就怎么说。
分数照这把尺子：50 是网上随手翻到的一般小说；70 是能出版的；85 是《鬼吹灯》《盗墓笔记》里最好的那几卷；95 以上是你这辈子读过的最好的探险小说。给多少分都行，要跟你心里的感觉一致。
tension 每一章都要写。put_down：你真想放下、走神、想跳过去的地方。confused：看不明白的。not_believed：心里嘀咕「这不对吧」的，照抄原句。repeats：同样的桥段、同样的写法来了几回看腻的。没有就空着。回话用中文，平常话。`
const who = [
  ['高中语文老师', '你在县城教高中语文，学生上课偷看的小说你都没收来看完再还，《鬼吹灯》《盗墓笔记》《藏海花》都是这么看完的，看得出哪句是真话哪句是硬写。'],
  ['保安队长', '你当过兵，如今在商场带夜班保安，后半夜拿手机看小说，盗墓、探险、悬疑一年几十部，最烦主角犯傻、坏人犯傻。'],
  ['网站编辑', '你在小说网站当了十年编辑，一天看几十个开头，最清楚读者在第几章跑掉、在哪一章掏钱，也看得多了，寻常的惊吓吓不着你。'],
  ['开民宿的宝妈', '你白天带娃看店，娃睡了才有一个钟头是自己的，看小说图个揪心、图个掉眼泪，人不真你就看不下去。'],
  ['修手机的小伙', '你在街边开摊修手机，没活的时候就看小说，《盗墓笔记》能背出来，天天跟人争哪本最好看，最想看见没见过的地方、没见过的怪东西。'],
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
看章的命令：cd ${R}/加戏 && python3 看.py 1 场 章 章 …（章号是旧号：3 4 5 6 401 7 8 9 11 12 311 13 15 17 18 19 402 21 23 24 25 29 26 27 28 30，就照这个次序读）。别的卷随时查，也可以 grep ${R}/加戏/稿/卷*.md。旧的第一卷在 ${R}/加戏/出_丙前/卷01.md，只拿来对照，不算数。栏（揭示、埋、兑、物那几栏）还空着，不用报。后九卷里跟新第一卷对不上的话另有人在找，你只管第一卷自己站不站得住、跟主梁跟底牌打不打架。
这一卷对头的打算是：头天夜里把坑清空，留灯、留梯子、留大衣和创可贴，等苏衍自己按门；他没有按，第二天早起就把两个民工搁在门口逼他，他应了，停泵的话没有传到，门就塌了；于是改「外线」，悬赏四面封，只留西南，叫他去投奔老头，由老头领他从外头把门按开；廿七夜在鼎跟前等他。要杀他的那一拨（端饭盒的严七）没有得着判词，不动刀，只锯了木头堵路。老头头一夜就说明白，有三样不说，别的问啥答啥。你替这几拨人一个一个坐到椅子上想：他手里有什么，他晓得什么，他为什么不走最省事的那条路？
手里拿着这几本账，一场一场往下记：人在哪儿、谁在场；手里身上有什么（钥匙、公函、悬赏、相机、手机、井绳、灯、刀、铜的东西、那把铝壶、罩子）；伤；谁知道了什么、什么时候知道的；日子、钟点、天黑天亮、月亮、路要走多久；立过的规矩后头守没守（两拨人的规矩，血按门，铜，四步，蛾子怕热气也怕吸，它咽走、它停憋，一口气四十、三十三）。
报三样：一、holes：level 填 塌（不改就站不住）、穿（读者当场会问）、小（对不上，不碍大局）。quote 照抄原句，要能在 稿/ 那份文件（或第1、2章正文）里一字不差搜到、只搜到一处；against 抄出跟它顶着的那一句，写明第几章；fix 是能直接替换 quote 的整句，照原文的口气写，能一句话补上的不写两句，不许为了补一处又立出新的事来。报以前自己先推翻一遍，查不实的不报。二、refs：空着就行。三、loops_open：第一卷里开了口子、到全书末了也没有合上的。
只许读，不许改任何文件。回话用中文，平常话。`
const E = { type: 'object', properties: { fixes: { type: 'array', items: { type: 'object', properties: {
  ch: { type: 'integer' }, quote: { type: 'string', description: '后九卷里要改的原句，照抄，一字不差，在那一章里只搜得到一处' }, fix: { type: 'string', description: '能直接替换 quote 的整句；整条该删就写空字符串' }, why: { type: 'string', description: '跟新第一卷哪一章哪一句对不上' } }, required: ['ch', 'quote', 'fix', 'why'] } },
  chances: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string', description: '在哪一句后头接' }, add: { type: 'string', description: '接上去的话，一两句' }, why: { type: 'string' } }, required: ['ch', 'quote', 'add', 'why'] } }, walked: { type: 'string' } }, required: ['fixes', 'chances', 'walked'] }
const echo = part => `长篇探险小说《九鼎镇气》的逐章剧情案，第一卷刚刚推倒重写，后九卷里还引着旧第一卷的话。你把后头对不上的一句一句找出来，给出能直接换上去的话。
先读新第一卷：cd ${R}/加戏 && python3 看.py 1 场（一章不落，场次里的「¶」是另起一段）；再读旧第一卷：${R}/加戏/出_丙前/卷01.md 的场次。然后把 ${part} 从头到尾读一遍（看章：python3 看.py 卷 全 章 …；整卷：python3 看.py 卷 全），凡是说到第一卷里的事、话、物、章号的地方，都拿新第一卷去对。
新旧两稿最大的变动：旧第10章并进了第9章（章号指10的改指9）；旧第22章没有了，换成第402章《柏林》（白蛾子、它咽走它停憋、沈鸢借他一口气三个数、先人趴着凿出来的沟），指22的要看说的是什么，改指402、21或24；旧第6章夜里那几场挪到了第401章《创可贴》（三把沙、一一〇、豁子的照片都在401）；第311章不再是围宅翻后墙，是苏衍穿着爷爷的棉袄扮成爷爷的鬼救钱满，婶子喊一院子人磕头，抬棺的后生替他们推车，说「你爷的坟，我给你看着」；井绳带走了，往后几个人拴的是井绳；第18章墙上不是四道工序，是一张值班的单子（「门前留两人。已应，未及。」），还有一个贴着「苏」字的罩子；第23章领头的说「早到，没有这一栏」；第24章不再一枚一枚按钉，是按进两个窝、跟着它憋四十一个数，〇三的弟弟在背后喊；第25章赵阙多说了一句「他看见了」，末了三个字是「下一处」；第26章〇三的弟弟隔着车窗写了一个「丁」字，白蛾子从坟头涌出来死在雪里；老头第4章头一夜就说了有三样不说（「动手的人还活着。是谁，你嫑问」这一句也挪到了第4章），别的问啥答啥；第27章端饭盒的严七当面坐下来吃饭，说「头一绺，是门拿的……第二绺，就是他自己要的……再白一绺，我来」；糖盒头一格是一片柏树叶子；第28章是岗亭里的老民警拿烟盒记下那六个人在哪条沟，黎东来在电话里说「您走到下一处，我当面给您交代」，问「几点几分」，苏衍报了一个假的：十一点二十说成十一点四十；第29章挪到了第25章后头；第30章的图「作业人员，一名。随行人员，不计」，跟那一个罩子是一回事；老头没有再说「先给你当中一截」。
报两样：一、fixes：对不上、非改不可的（场次、开篇、钩、只记、栏里都算）。quote 照抄，那一章里只搜得到一处；fix 照原文口气，能改字就不改句，不许添新事。章号指错的也报在这里。二、chances：新第一卷埋下的东西，后头哪一处顺手接一两句就能响（比如第二绺白头发出来的时候想起「再白一绺，我来」；三样一样一样给出来的时候从本子上划掉；沈鸢那一口气；假的十一点四十出现在总账上；柏树叶子；那个丁字；老民警的烟盒纸；第322章黎东来应下的当面交代；第314章封土上长出来的是柏树苗子）。一处只接一两句，不硬接，拣最响的，别超过十处。
只许读，不许改任何文件。回话用中文，平常话。`
const r = await parallel([
  ...who.map(([n, w]) => () => agent(base(w), { label: `盲看:${n}`, phase: 'Read', schema: S }).then(x => ({ who: n, ...x }))),
  () => agent(chk('第1、2章正文，第3、4、5、6、401、7、8、9、11、12、311、13章'), { label: '查漏:前半', phase: 'Check', schema: L }).then(x => ({ who: '查漏前半', ...x })),
  () => agent(chk('第13、15、17、18、19、402、21、23、24、25、29、26、27、28、30章'), { label: '查漏:后半', phase: 'Check', schema: L }).then(x => ({ who: '查漏后半', ...x })),
  () => agent(echo('卷2、3、4、5'), { label: '后头对不上:二到五卷', phase: 'Echo', schema: E }).then(x => ({ who: '回响2-5', ...x })),
  () => agent(echo('卷6、7、8、9、10'), { label: '后头对不上:六到十卷', phase: 'Echo', schema: E }).then(x => ({ who: '回响6-10', ...x })),
])
return r.filter(Boolean)

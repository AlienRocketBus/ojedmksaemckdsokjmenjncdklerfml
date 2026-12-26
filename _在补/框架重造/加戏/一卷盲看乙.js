export const meta = {
  name: 'vol1-blind-and-logic-b',
  description: '五个没读过的人只看第一卷，两个查漏的人从头走一遍',
  phases: [{ title: 'Read' }, { title: 'Check' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/书稿_一乙'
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
  ['夜班护士', '你在县医院上夜班，后半夜不忙的时候看小说提神，盗墓、悬疑看了几十部，看得起劲能忘了困，一没劲马上就困。'],
  ['剧本杀老板', '你开剧本杀店，一年读几百个本子，最看重的是谁知道什么、反转公不公道、坐在桌上的人哪一刻会起鸡皮疙瘩，漏洞一眼就揪出来。'],
  ['大货司机', '你跑长途，在服务区、装卸货的时候听书看书，陕西、河南、甘肃都跑过，喜欢痛快、有人味的，磨叽的、装神弄鬼讲不清的，你就换台。'],
  ['考研的大学生', '你考研期间拿小说当奖赏，一天只准自己看一个钟头，《鬼吹灯》《盗墓笔记》《龙族》都看过两遍以上，好看的你会熬夜偷着看。'],
  ['老编剧', '你写了二十年电视剧，手上有几部收视很高的探险、刑侦剧，看一卷就晓得观众在哪一分钟换台，在哪一分钟把遥控器放下。'],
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
这一回整卷重写过，要紧的变动：第3章席上那双悬着的脚后跟（原来蹲在路边高塄上），坟前只留一件事；第4章他爬上煤车，司机说前头有人把钱给过了，在公路上拿眼够了骊山一下，九股一齐咬；老头头一夜就把开门的法子说了（划指头、血按门缝），只叮嘱「我不到，你嫑按」；第5章钱满隔着围挡卖他一句话；第6章兜里一片刀片、夜里坑口有人拦；第7章他划开指头往门跟前跑，差十几步，联络员只看他的手，拿手绢给他缠上；第10章草帘真叫人撩开了；第11章轮子当场拨给他看；第12章明知道还是去了坟上；第311章门叫人踹开，喊「麻袋」，追出来，车横在巷子口；第13章洞口的方印子，沈鸢说「我没叫他下去」，塌方歇一歇又来；第15章两个人认账，灯灭了才按；第18章墙上四道工序，说清对头为什么要绕这一圈；第21章鼎咽一口、吃了铜碗、黄丝追着铜走、四步、留出来的那一道沟；第22章站着躲那股气、钱满到读墙那一岔打水；第23章短夹克拿钱满的血指头逼他；第24章后生喊「〇三是俺哥」；第25章赵阙说「你欠一个娃的名字」；第26章章末换了；第27章窗口、有人钻进来、白头发叫沈鸢收了；第28章他没有往下看，是那个人勾了他一下，岗亭里的电话响了；第29章整章换成端饭盒那个人的眼睛；后头跟着改的：第34、76、122（掉出来那一绺白头发）、249（〇三）、301、306、314、355、394、397章。栏（揭示、埋、兑、物、能、在场、望气之验）还没有跟着新场次改，栏里对不上的不用报，只报场次、开篇、钩、只记里的。第二到十卷刚做过减法，并掉了二十章（48并47，57并58，61并62，72并71，81并80，83并332，97并96，105并99，351并131，352并135，138并139，144并142，190并191，382并209，229并230，245并391，250并392，268并270，283并284，309并308）。
手里拿着这几本账，一场一场往下记：人在哪儿、谁在场；手里身上有什么；伤；谁知道了什么、什么时候知道的；日子、钟点、天黑天亮、月亮、路要走多久；每一股烫了几天；立过的规矩后头守没守。再替每一个在场的人问一句：他为什么不走最省事的那条路？删掉的东西，后头还有没有人提起它。
报三样：一、holes：level 填 塌（不改就站不住）、穿（读者当场会问）、小（对不上，不碍大局）。quote 照抄原句，要能在 稿/ 那份文件（或第1、2章正文）里一字不差搜到、只搜到一处；against 抄出跟它顶着的那一句，写明第几章；fix 是能直接替换 quote 的整句，照原文的口气写，能一句话补上的不写两句，不许为了补一处又立出新的事来。报以前自己先推翻一遍，查不实的不报。二、refs：空着就行。三、loops_open：第一卷里开了口子、到全书末了也没有合上的。
只许读，不许改任何文件。回话用中文，平常话。`
const r = await parallel([
  ...who.map(([n, w]) => () => agent(base(w), { label: `盲看:${n}`, phase: 'Read', schema: S }).then(x => ({ who: n, ...x }))),
  () => agent(chk('第1、2章正文，第3、4、5、6、7、8、9、10、11、12、311章，连它们指到后头各卷去的那些'), { label: '查漏:前半', phase: 'Check', schema: L }).then(x => ({ who: '查漏前半', ...x })),
  () => agent(chk('第311、13、15、17、18、19、21、22、23、24、25、26、27、28、29、30章，连它们指到后头各卷去的那些，和后头跟着改的那几章'), { label: '查漏:后半', phase: 'Check', schema: L }).then(x => ({ who: '查漏后半', ...x })),
])
return r.filter(Boolean)

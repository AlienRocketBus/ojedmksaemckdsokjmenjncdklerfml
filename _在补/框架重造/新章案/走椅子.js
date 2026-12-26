export const meta = {
  name: 'walk-in-each-chair',
  description: '八个人各坐一把椅子，从那个人自己的眼睛里把整部书走一遍，看有没有哪一步是为了剧情才走的',
  phases: [{ title: '走全书', detail: '八把椅子' }],
}
const ROOT = '/home/user/ojedmksaemckdsokjmenjncdklerfml'
const F = `${ROOT}/_在补/框架重造`
const again = (args && args.again) || ''
const BASE = `你是全世界最难缠的小说家兼小说编辑，在审《九鼎镇气》（要写成中国最好看的探险小说）的全书逐章剧情案。只读，不改任何文件，不派别的助手，不联网。

【先读】${F}/主梁.md，${F}/十卷.md。第1、2章是封了版的正文，在 ${ROOT}/九鼎镇气/正文/第001章_不死药.md 和 第002章_提灯人.md，一个字不能动。
十卷的章案在 ${F}/新章案/卷01.md 到 卷10.md（第3章到第288章，当中有些章号空着，是并掉了，不算毛病）。只看场次可以跑：cd ${F}/新章案 && python3 看.py 卷号 场（出来的是每章的场次和钩，篇幅小一大半）。**十卷都要走到**，要紧的章看全栏。\n【怎么走】不当读者，当书里那个人。从他头一回露面（没有露面的时候也算）一章一章往下走，每到一章，只拿他这会儿晓得的、想要的、怕的、手里有的，问三句：我凭什么这么做？我有没有更省事的路？换了我，真会说这句话么？走不通的那一步，才是漏洞。
${again}
【怎么算漏洞】只报两种：要命的（读者当场问倒，全书答不上；或两处直接顶着；或一条主线的力气落了空），重的（削弱一大截）。小毛病、文笔、口味、标号不报。没有就给空的，绝不凑数。报以前自己先翻一遍，看是不是别处已经答过。
【改法】给出现成的话：哪一卷哪一章、原句一字不差（只引要换的那一小段，在那一章里只出现一次）、换成哪一句。能删就删，能换半句就换半句。不许添新规矩、新设定、新人物。改法自己走一遍：别处顶不顶，那个人凭什么知道，旁边的人会不会有更省事的路。同一件事别的栏、别的章也说着的，一并各写一条。
要是哪一处半句话救不了，得整场重造，就在 rebuild 里写：哪一章，毛病在哪，你想到的最好的造法（要合理，要叫懂行的人拍案，不许靠人犯傻，不许拿文字游戏凑）。
全用中文大白话。`
const HOLE = { type: 'object', properties: { v: { type: 'number' }, ch: { type: 'number' }, ask: { type: 'string' }, why: { type: 'string' }, original: { type: 'string' }, replacement: { type: 'string' }, weight: { type: 'string', enum: ['要命', '重'] } }, required: ['v', 'ch', 'ask', 'why', 'original', 'replacement', 'weight'] }
const SCHEMA = { type: 'object', properties: {
  score: { type: 'number', description: '这根线，百分制' }, verdict: { type: 'string' },
  holes: { type: 'array', items: HOLE },
  rebuild: { type: 'array', items: { type: 'object', properties: { ch: { type: 'string' }, what: { type: 'string' }, how: { type: 'string' } }, required: ['ch', 'what', 'how'] } },
  best: { type: 'array', items: { type: 'string' } },
}, required: ['score', 'verdict', 'holes', 'rebuild', 'best'] }
const JOBS = [
  ['苏衍', '你就是苏衍。二十三岁的记者，从第1章守灵到末一章点灯。'],
  ['沈鸢', '你就是沈鸢。册子上那些短句、第7章起袖子里那把刀、你跟师父的往来，全从你这头看。你不在场的那几段（离队、二十天没亮以后），也要算你在哪儿、在干什么。'],
  ['老头', '你就是老头。从十四岁听见师父那句话，到除夕夜背起师兄。你晓得的比谁都多，回回只说一半：每一回为什么这会儿不说，都要站得住。'],
  ['钱满', '你就是钱满。为十万块来，留下来算账的那个人。每一回该走的时候你为什么没有走，你晓得什么、瞒了什么、拿什么算出来的。'],
  ['霍钧和严七', '你就是霍钧，再走一遍，你就是严七。两个人各要什么，每一章不在场的时候人在哪儿、在干什么，每一回该下手没有下手、不该下手下了手，凭的什么。'],
  ['赵阙和先人', '你就是赵阙，躺着，攥着；再走一遍，你就是先人。你晓得什么、不晓得什么，每一回通线你为什么说那一句、不说那一句。除夕夜，一步一步，你有没有更省事的一条路没有走。你到死没有一句假话。'],
  ['黎东来和他手底下的人', '你就是黎东来，再走一遍常老板、葛四（两个脚后跟悬着的短夹克）、联络员，还有对着你的贺斌。钱、人、车、泵、消息，每一章你手里有什么；你要的那个人就在眼前，每一回为什么放、为什么抓。贺斌手里几时有了什么凭据，为什么那会儿才动手。'],
  ['别的人', '婶子、东头、阿禾、刘二、谭幺娘、渡口老汉、哨婆、罗师傅、罗三、罗婶、海柱、礁老爷、陈桂英和她女儿、豁子、陈队、管档的老人、当年写那一行的那个女人。一个一个坐到他们的椅子上：他们每一回开口、帮忙、放人、不吭声，凭的什么；苏衍走了以后，他们往后的日子过得通不通。'],
]
phase('走全书')
const res = await parallel(JOBS.map(([k, b]) => () => agent(`${BASE}\n\n【你坐的这把椅子】${b}`, { label: `椅·${k}`, phase: '走全书', schema: SCHEMA, effort: 'high' })))
const lost = JOBS.filter((_, i) => !res[i]).map(j => j[0])
if (lost.length) log('没有回来的：' + lost.join('、'))
return { lost, all: res.map((r, i) => r && ({ who: JOBS[i][0], ...r })).filter(Boolean) }

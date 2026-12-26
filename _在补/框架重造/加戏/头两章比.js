export const meta = {
  name: 'compare-first-two-chapters',
  description: '两个版本的头两章，蒙了名给没读过的人比；另一个人专查漏洞和丢了的伏笔',
  phases: [{ title: 'Compare' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/头两章比'
const S = { type: 'object', properties: {
  first: { type: 'object', properties: { score: { type: 'integer' }, hooked: { type: 'string', description: '看到哪儿被抓住了；看完第2章会不会接着看第3章' }, skipped: { type: 'string', description: '哪儿走神、想跳过去，照抄几个字' }, best: { type: 'string', description: '最抓人的三处' } }, required: ['score', 'hooked', 'skipped', 'best'] },
  second: { type: 'object', properties: { score: { type: 'integer' }, hooked: { type: 'string' }, skipped: { type: 'string' }, best: { type: 'string' } }, required: ['score', 'hooked', 'skipped', 'best'] },
  prefer: { type: 'string', enum: ['头一份', '第二份', '一样'] },
  why: { type: 'string', description: '为什么，讲具体的地方' },
  lost: { type: 'string', description: '你更喜欢的那一份里，有没有哪儿不如另一份：少了什么好东西，哪一处吓人的劲儿弱了' },
  more: { type: 'string', description: '更喜欢的那一份，再往上走，还该动哪儿，照抄原句，说怎么改' },
}, required: ['first', 'second', 'prefer', 'why', 'lost', 'more'] }
const L = { type: 'object', properties: {
  holes: { type: 'array', items: { type: 'object', properties: { ch: { type: 'integer' }, quote: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } }, required: ['ch', 'quote', 'why', 'fix'] } },
  lost_plants: { type: 'array', items: { type: 'object', properties: { what: { type: 'string' }, needed_in: { type: 'string' }, fix: { type: 'string' } }, required: ['what', 'needed_in', 'fix'] } },
}, required: ['holes', 'lost_plants'] }
const who = [
  ['夜班保安', '你在小区值夜班，一晚上看手机小说，《鬼吹灯》听过三遍。', '甲', '乙'],
  ['高中语文老师', '你教高中语文，睡前看小说，最烦啰嗦，也最烦没有人味。', '乙', '甲'],
  ['网文编辑', '你在网文平台做了六年编辑，一天看二十个开头，三千字以内不抓人就关掉。', '甲', '乙'],
  ['退休工人', '你退休了，爱听书，字看多了眼睛累，看不懂的地方会往回翻。', '乙', '甲'],
  ['大二女生', '你念大二，胆子小又爱看吓人的，看到半夜不敢关灯的那种。', '甲', '乙'],
  ['跑长途的司机', '你跑长途，服务区歇脚的时候看小说，喜欢《盗墓笔记》，节奏慢了就换一本。', '乙', '甲'],
]
const p = (w, a, b) => `${w}
这儿有一部探险小说的头两章，写了两份，讲的是同一件事，写法不一样。先把头一份从头到尾读完：${D}/${a}.txt；再把第二份从头到尾读完：${D}/${b}.txt。长，拿 python3 -c "print(open('路径').read()[起:止])" 一段一段看，一回一万二千字，一段不要跳。别的文件别翻。
像平常看小说那样看，看完照实说。没有人告诉你哪份是先写的、哪份是谁写的，也不用猜。分数：50 是网上随手翻到的一般小说；70 是能出版的；85 是《鬼吹灯》《盗墓笔记》最好的那几卷的开头；95 是你这辈子读过的最好的开头。回话用中文，平常话。`
phase('Compare')
const r = await parallel([
  ...who.map(([n, w, a, b]) => () => agent(p(w, a, b), { label: `比:${n}`, phase: 'Compare', schema: S }).then(x => ({ who: n, first_is: a, second_is: b, ...x }))),
  () => agent(`探险小说《九鼎镇气》头两章重写了一遍，短了一半。你专挑毛病。新稿：${D}/乙.txt；旧稿：${D}/甲.txt；这两章跟第3、4章的章案（伏笔、物件要用的都在里头）：${D}/章案.md。三样都从头到尾读完。
查三样：一、新稿自己前后顶不顶（谁站在哪儿、手里拿着什么、灯亮着没有、他这会儿看得见什么、数目、日子、谁怎么知道的），正常人会不会这么做，读的人会当场问什么；二、旧稿里有、章案说后头要用的东西，新稿里丢了没有（一样一样对着〔伏·001〕〔伏·002〕、物、可回扣的话看）；三、意思绕、看不懂、有语病的句子。只报真的，不凑数。quote 照抄新稿原句，fix 给出能直接换上去的话，口气照旧稿。只许读。回话用中文。`, { label: '查漏', phase: 'Compare', schema: L }).then(x => ({ who: '查漏', ...x })),
])
return r.filter(Boolean)

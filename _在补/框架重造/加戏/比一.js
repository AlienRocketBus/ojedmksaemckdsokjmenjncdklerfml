export const meta = {
  name: 'vol1-compare',
  description: '五份隐去名字的第一卷剧情，四个人挑毛病、取长补短',
  phases: [{ title: '挑毛病' }],
}
const D = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/比'
const 共 = `
有五个人各自单独造了一份长篇探险小说第一卷的整卷剧情，名字都隐去了，叫甲、乙、丙、丁、戊。作者要的是全中国最好看、最叫人上瘾的探险小说，逻辑绝对闭环。你的活：一份一份挑毛病，再取长补短。

先从头到尾读完：${D}/甲.md 乙.md 丙.md 丁.md 戊.md；${D}/必守.md（底牌，跟卷末必须成立的事）；${D}/病账.md（这一卷前后八回重写，回回犯的毛病）；${D}/嫌.md（最近一回五个读者的原话）。只读这个目录，不改动任何文件。

谁写的不要猜，也不要替谁留面子。好就是好，坏就是坏。每一条都落到「哪一份、第几章、哪一句」，不说空话。
`
const 眼 = [
  ['逻辑', '你是最难哄的那一双眼：破案的、下过墓的、干过工地的、种过地的，你都当过。你坐到每一个人的椅子上走一遍：他这会儿晓得什么、手里有什么、最省事的路是哪一条、为什么没有走。只要有一处读者会当场喊「那你为啥不……」，这一处就算塌。'],
  ['火候', '你是最好的编辑。你看快慢、轻重、先后：哪儿塞得太满，哪儿该歇一口气，谜底哪一层放早了，同一个招使了几回，哪一章拿掉也没有人想它。你要的是正好，不是越多越好。'],
  ['上瘾', '你是最难伺候的读者，这一类书看过上千部。你只问：我在哪儿停不下来，在哪儿想放下；哪一场我十年以后还记得，哪一场我在别的书里见过；我馋没有，我笑没有，我疼没有。'],
  ['人', '你是最好的剧本师，专看人。主角每一章拿没拿主意，主意有没有后果；沈鸢、钱满、陈队、豁子、婶子、老头，一出场是不是就叫人记住；坏人是不是一人一个腔、一人一个心思；人死的时候疼不疼，凭的是什么。'],
]
const 段 = ['守灵、地窖（第1、2章）', '出殡、头一夜跑（3、4章前后）', '工地、那道门、塌方', '满村撵他', '头一回到底下看见宝贝', '回家、院子里那一夜', '再下去、河跟石门', '料间、墙、林子', '鼎、陈队、修好', '线那头那个人', '出来以后到剪头发', '骊山、火车、收卷']
const 式 = { type: 'object', required: ['segments', 'gems', 'deadly', 'repeats', 'missing', 'order'], properties: {
  segments: { type: 'array', minItems: 12, items: { type: 'object', required: ['seg', 'best', 'why', 'graft', 'avoid'], properties: { seg: { type: 'string' }, best: { type: 'string', description: '哪一份的这一段最好（甲乙丙丁戊，只挑一份作底）' }, why: { type: 'string' }, graft: { type: 'string', description: '别的几份里，哪一样要接过来，接在哪儿，怎么接才不生窟窿' }, avoid: { type: 'string', description: '哪一份在这一段写坏了，坏在哪儿' } } } },
  gems: { type: 'array', items: { type: 'object', required: ['plan', 'ch', 'what', 'why'], properties: { plan: { type: 'string' }, ch: { type: 'integer' }, what: { type: 'string' }, why: { type: 'string' } } }, description: '五份里头非留不可的好东西，最多十五样，按好排' },
  deadly: { type: 'array', items: { type: 'object', required: ['plan', 'ch', 'hole', 'fix'], properties: { plan: { type: 'string' }, ch: { type: 'integer' }, hole: { type: 'string' }, fix: { type: 'string' } } }, description: '一问就穿的地方，跟最省事的补法' },
  repeats: { type: 'array', items: { type: 'string' }, description: '合起来以后会重样的地方，提醒合的人' },
  missing: { type: 'array', items: { type: 'string' }, description: '五份都没有，可这一卷该有的' },
  order: { type: 'string', description: '要是你来合，全卷一章一章怎么排（每章一句话，写清取自哪一份）' } } }
phase('挑毛病')
const r = await parallel(眼.map(([n, p]) => () => agent(`${p}\n${共}\n这一卷分成这十二段来比：${段.join('；')}。`, { label: `挑:${n}`, phase: '挑毛病', schema: 式 }).then(x => ({ eye: n, r: x }))))
return r.filter(Boolean)

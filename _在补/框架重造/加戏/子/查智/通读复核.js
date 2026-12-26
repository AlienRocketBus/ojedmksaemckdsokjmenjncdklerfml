export const meta = {
  name: 'whole-novel-silliness-audit',
  description: '整本小说从头到尾查一遍：弱智的、不信的、糊弄人的剧情和怪物设计，再逐条复核',
  phases: [{ title: '通读' }, { title: '复核' }],
}
const S = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/查智'
const parts = { '01': 1, '02': 3, '03': 4, '04': 4, '05': 3, '06': 3, '07': 3, '08': 3, '09': 3, '10': 5 }
const files = v => Array.from({ length: parts[v] }, (_, i) => `${S}/卷${v}_${i + 1}.txt`)
const G = [['01', '02'], ['03'], ['04'], ['05', '06'], ['07', '08'], ['09'], ['10']]
const FIND = { type: 'object', required: ['read', 'findings', 'inventory', 'best'], properties: {
  read: { type: 'string', description: '从头到尾读全了没有，读到哪一章为止' },
  findings: { type: 'array', items: { type: 'object', required: ['章', '哪一处', '看的人会说', '为啥站不住', '类别', '轻重', '怎么改'], properties: {
    '章': { type: 'string' }, '哪一处': { type: 'string', description: '原话摘一句，加一句说明' }, '看的人会说': { type: 'string' },
    '为啥站不住': { type: 'string' }, '类别': { type: 'string', enum: ['怪物设计', '打斗对抗', '人物犯傻', '太凑巧', '临时添规矩', '说不通', '煽情过头', '跟前头重样', '旁的'] },
    '轻重': { type: 'string', enum: ['毁书', '伤', '小'] }, '怎么改': { type: 'string' } } } },
  inventory: { type: 'array', description: '这一卷每一样神奇的东西、奇人、对头、每一场对抗', items: { type: 'object', required: ['章', '东西', '来头', '信不信', '眼熟不眼熟'], properties: {
    '章': { type: 'string' }, '东西': { type: 'string' }, '来头': { type: 'string', description: '书里给的理，一句话' }, '信不信': { type: 'string', enum: ['信', '半信', '不信'] }, '眼熟不眼熟': { type: 'string', description: '别的书、戏、游戏里见过没有，见过写是啥' } } } },
  best: { type: 'array', items: { type: 'string' }, description: '叫你拍案叫绝的，最多四处，章号加一句' } } }
const ask = (vs) => `你是一个看了二十年探险小说的老读者，《鬼吹灯》《盗墓笔记》看了好几遍，也看硬科幻。你最烦的一件事，是写书的把看书的人当傻子：随便编个怪物吓唬人，人物为了剧情犯傻，规矩临时现编，打不过了就冒出一招。你一眼就看得出来，也从来不客气。

这是一本中国探险长篇的剧情稿（不是正文，每一章是一场一场的梗概，字句糙一点不算毛病）。你读第${vs.map(v => parseInt(v)).join('、')}卷。
${vs.filter(v => v !== '01').map(v => `先读前情：${S}/前情_卷${v}.txt`).slice(0, 1).join('\n')}
再一份一份、从头到尾读完：
${vs.flatMap(files).map((f, i) => `${i + 1}. ${f}`).join('\n')}
只读上面这几个文件，别的文件一概不看、不搜。全部读完了，才开始判。

你要找的只有一种毛病：**看的人会觉得弱智、不信、糊弄人、侮辱智商的地方**。包括：怪物或者神奇的东西没有来头、来头说不通、像游戏里的小怪；对抗的赢法靠作者放水；聪明人忽然犯傻；太凑巧；为了救场临时添一条规矩；一样的招又使一回；煽情煽到叫人尴尬。
不要挑字句，不要挑错字，不要因为梗概写得短就说没有交代；你没有看懂的，先回头再读一遍那几章，前情里已经说过的规矩不算临时现编。
宁缺毋滥：真站不住的才报，没有就老实说没有，不要凑数。每一条都要说清是第几章、哪一句，照原话摘。轻重照实标：「毁书」是看到这儿会把书撂下的，「伤」是会皱眉头、对作者减信任的，「小」是一笔带过的。
再把这几卷里每一样神奇的东西、奇人、对头、每一场对抗列成一张单子，一样一行，写书里给的来头是啥，你信不信，在别处见过没有。
末了写最多四处叫你拍案叫绝的，这些是不能动的。用中文，平常话。`
phase('通读')
const R = await parallel(G.map(vs => () => agent(ask(vs), { label: `读第${vs.map(v => parseInt(v)).join('、')}卷`, phase: '通读', schema: FIND }).then(r => ({ vs, r }))))
const ok = R.filter(x => x && x.r)
log(`读完 ${ok.length}/7 份，挑出 ${ok.reduce((n, x) => n + x.r.findings.length, 0)} 条`)
phase('复核')
const VER = { type: 'object', required: ['verdicts'], properties: { verdicts: { type: 'array', items: { type: 'object', required: ['号', '判', '理由', '最好的改法'], properties: {
  '号': { type: 'integer' }, '判': { type: 'string', enum: ['真', '半真', '不真'] }, '理由': { type: 'string', description: '翻过原文以后说，引原话' }, '最好的改法': { type: 'string', description: '判真、半真的写；要用书里已经有的人和东西改，不另添规矩；不真的写「不动」' } } } } } }
const all = ok.flatMap(x => x.r.findings.map(f => ({ 卷: x.vs, ...f }))).map((f, i) => ({ 号: i + 1, ...f }))
const half = all.reduce((n, f) => n + (parseInt(f['卷'][0]) <= 4 ? 1 : 0), 0)
const sets = [all.slice(0, half), all.slice(half)].filter(x => x.length)
const V = await parallel(sets.map((fs, k) => () => agent(`一本探险长篇的剧情稿，有几个读的人挑出来一批「看着弱智、不信、糊弄人」的地方。你来逐条复核：翻开原文，把那一章连着前后两章读一遍，看这一条是真的站不住，还是读的人漏看了书里已经给的交代。先试着替书辩一回，辩得过去就判「不真」；辩不过去才判「真」；有交代可是太弱、太迟，判「半真」。
判真、半真的，写一个最好的改法：要能叫人拍案叫绝，用书里已经有的人、东西、规矩改，改完不能带出新毛病，不另添新规矩。改法写具体，哪一章哪一场，换成啥。
剧情在 ${S}/ 底下，文件名是 卷NN_份.txt（NN 是卷号），前情是 前情_卷NN.txt。可以拿 grep 找章号（每章开头是「## 第N章」）。只看这个目录，别的一概不看。每一条都要判，不许漏。
要复核的（JSON）：
${JSON.stringify(fs)}`, { label: `复核${k + 1}`, phase: '复核', schema: VER })))
return { reads: ok.map(x => ({ 卷: x.vs, read: x.r.read, inventory: x.r.inventory, best: x.r.best })), findings: all, verdicts: V.filter(Boolean).flatMap(v => v.verdicts), missing: 7 - ok.length }

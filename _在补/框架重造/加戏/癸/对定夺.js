export const meta = { name: 'align-rest-2', description: '主坐定夺的二十二条，落到后九卷和册子', phases: [{ title: '落' }] }
const ROOT = '/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造'
const S = { type: 'object', properties: {
  edits: { type: 'array', items: { type: 'object', properties: {
    file: { type: 'string' }, old: { type: 'string', description: '原文里要换掉的那一截，一字不差，在这个文件里只出现一次，不跨行' }, new: { type: 'string' }, why: { type: 'string', description: '照定夺第几条' },
  }, required: ['file', 'old', 'new', 'why'] } },
  unsure: { type: 'array', items: { type: 'string' } }, note: { type: 'string' } }, required: ['edits', 'unsure', 'note'] }
const HEAD = `长篇小说《九鼎镇气》的第一卷换了新稿，后九卷和设定册正在跟它对齐。先读 ${ROOT}/加戏/癸/后卷要补.md 和 ${ROOT}/加戏/癸/定夺.md（主坐已经定了的二十二条），需要的时候翻第一卷新稿 ${ROOT}/加戏/癸/章_末稿/NN.txt（NN 是新章号；在稿和册子里第一卷第3到47章写成第503到547章）。
然后照「定夺」一条一条落到分给你的文件里：先用 Grep 把每一条牵着的地方全找出来（正文、场次、揭示、埋、兑、物、章外之脉、钩都要看，不要只改头一处），再一处一处写改法。改得越少越好，口气照原文那一段，不要添定夺里没有的情节。别的跟第一卷新稿顶着、上一遍漏掉的，看见了也一并改。
不要改任何文件，把改法写在 edits 里交回来：old 必须原样抄、在那个文件里只出现一次、不跨行。交以前自己用程序验一遍。
你分到的文件：`
const JOBS = [
  ['卷二到六', `${ROOT}/加戏/稿/ 里的 卷02.md、卷03.md、卷04.md、卷05.md、卷06.md`],
  ['卷七到十', `${ROOT}/加戏/稿/ 里的 卷07.md、卷08.md、卷09.md、卷10.md`],
  ['八册', `${ROOT}/进书脑/册本/ 里的八本 .md`],
]
phase('落')
return await parallel(JOBS.map(([k, p]) => () => agent(HEAD + p, { label: `落:${k}`, phase: '落', schema: S }).then(x => ({ k, ...x }))))

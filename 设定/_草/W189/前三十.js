export const meta = {
  name: 'W189-first30',
  description: 'W189 第一卷（第1—30章）剧情之设计择优（设计是活案，正文读测之病可回头改）：Fable 三席异角各造全卷逐章之设计 → 十六读者盲读逐章判留去 ＋ 二攻 → Fable 裁合 → 新十六读者复验与二核',
  phases: [{ title: '造' }, { title: '读' }, { title: '裁' }, { title: '验' }],
}
// 作者 1203 令：第1—30章剧情 100 分；读完第3章 10 人留 10 人；读完第10章 100 人至少留 98 人；前十章绝对完美。
// 料俱在仓（圣经须先由 W940 落盘）；果由主环存 设定/_草/W189/果.json。
const 愿 = `作者之令（1203）：主线第一人称「我」（苏衍）；「另一头」之章（第三人称近身·新纲第12、29章）只在其确令读者更想往下读时用，否则并入主线或删——设计中须书其去留之由。《九鼎镇气》要成中国第一、最好看的小说。第一卷「守灵」（第1—30章）是读者去留之根据地：读完第3章，十个读者十个都要留下；读完第10章，一百个读者至少九十八个还要追；三十章要连贯、紧凑、让人上瘾、逻辑零漏洞。剧情尽全力造到最好；设计是活案，正文写成后读测所见之病可回头改设计。书名只是书名。`
const 料 = `必读全文（Read 分页读至档尾；先读齐再动笔）：\`设定/全书新纲_W939.md\`（全书裁定之纲·尤 ①②③④⑤⑥⑩ 与附之读者大纲——第一卷诸大事须在本卷之内：首句、第2章说破先人、第4章鼎与次序之律、第10章九鼎之罪半版、第21章亲见雍鼎、第24章安雍鼎、第25章赵阙通线当面、第28章以身试次序；所列章号是最晚之限，许提前）；\`设定/00_九鼎镇气_圣经.md\`（二稿唯一圣经·人、律、物、地、日俱以之为准；尤 A§一、A 之雍鼎、B1、B2 之前三十章诸人、C 之全书之钟与柏冢老宅、D 部之秦与禹）。参考之料（只作参考：可全读、可 grep，随需；句子重写不抄，其架构与旧禁不承，旧稿不点名、不说破之处一律不取）：\`设定/_草/W937/料_前三十.md\`（一稿前三十章之诊与可用之拍）、\`设定/剧情庭_W930_第1-3章之骨.md\`、\`二稿/\` 下第1—3章之旧稿（新纲之前的旧试稿，只取场面之精）。`
const 章S = {type:'object', properties:{
  ch:{type:'integer'}, title:{type:'string'}, date:{type:'string', description:'书中之日（农历）'},
  open:{type:'string', description:'开章第一段要做什么（怎么一下抓住）'},
  scenes:{type:'array', items:{type:'string'}, description:'逐场：何地、谁、发生何事、谁要什么、冲突与转折（每场两三句，具体到可写）'},
  reveal:{type:'string', description:'本章读者新得知之事（信息）'},
  setups:{type:'array', items:{type:'string'}, description:'本章所埋之伏笔（注兑现於何章）'},
  payoffs:{type:'array', items:{type:'string'}, description:'本章所兑之前伏（注埋於何章）'},
  emotion:{type:'string', description:'本章之情感之核（读者心里哪一下动）'},
  hook:{type:'string', description:'章末之钩（最後一两句写什么、读者为何非翻下一章不可）'},
  words:{type:'integer', description:'字数之估（非约）：一章一事、厚由事出、不凑字'}}, required:['ch','title','date','open','scenes','reveal','setups','payoffs','emotion','hook','words']}
const 设S = {type:'object', properties:{
  pitch:{type:'string', description:'本设计一段话：第一卷读者读到的是一个什么故事、凭什么上瘾'},
  units:{type:'array', items:{type:'object', properties:{range:{type:'string'}, arc:{type:'string'}, climax:{type:'string'}, end_hook:{type:'string'}}, required:['range','arc','climax','end_hook']}, description:'三单元（1—10、11—20、21—30）'},
  chapters:{type:'array', items:章S, description:'约三十章，可并可拆（并拆书由於 risks）'},
  first3:{type:'string', description:'第1—3章逐场之细案（对白之要句、动作、画面、节奏——执笔可直接据之）'},
  ledger:{type:'string', description:'伏笔与兑现总账（卷内闭环；跨卷者注其章）'},
  risks:{type:'string', description:'本设计自查：读者最可能在哪章犹豫、你如何堵住'}},
  required:['pitch','units','chapters','first3','ledger','risks']}
const 角 = [
  ['钩', '钩与悬念至上：每章末之钩必须狠到不翻不行；信息之放如抽丝，每章给一个答案、抛一个更大之问；开篇三章以最强之谜与最直接之危险锁人'],
  ['情', '人与情至上：苏衍与爷爷、与老头、与沈鸢之情从第1章就抓心；读者为人物而留；每章必有一下心里动；悬疑长在人身上'],
  ['紧', '节奏与紧凑至上：零水分，每章推进主线，每三章一个小高潮，第10、20、30章各一个大爆点；动作、危险、代价落在身上；对白短、场面硬'],
]
phase('造')
const 稿 = await parallel(角.map(([名, 指]) => () => agent(`你是《九鼎镇气》第一卷（第1—30章）之剧情总设计·席「${名}」——全中国最顶尖的网文作者与故事架构师，写过多部一章不弃的爆款。三席异角各出一份完整设计，交读者盲读择优。${愿}\n${料}\n你之角：${指}（他角亦须到最高，只是你以此为先）。\n所交：全卷逐章之设计（约三十章，可并可拆；一章一事、厚由事出、不凑字），新纲之拍可调细节与次序，上列诸大事须在第一卷之内，章号为最晚之限、许提前；人物、规矩、物、日期俱合圣经；第1—3章另交逐场之细案。凡与新纲 ⑥ 之拍不同处，於 risks 末注「改拍：何章、何改、为何更好」。⛔改任何档、⛔git。只交结构化之答。`, {label: `造·${名}`, phase: '造', schema: 设S, model: 'fable', effort: 'xhigh'})))
const 有 = 角.map(([名], i) => [名, 稿[i]]).filter(([, s]) => s)
if (有.length < 2) return {稿, 读: null, 裁: null, 验: null}
const 述 = s => `【一段话】${s.pitch}\n【三单元】\n${s.units.map(u => `${u.range}：${u.arc}｜高潮：${u.climax}｜单元末之钩：${u.end_hook}`).join('\n')}\n【逐章】\n${s.chapters.map(c => `第${c.ch}章 ${c.title}（${c.date}）\n开：${c.open}\n${c.scenes.map((x, k) => `  ${k + 1}. ${x}`).join('\n')}\n读者新知：${c.reveal}\n情：${c.emotion}\n章末：${c.hook}`).join('\n\n')}`
const 全述 = s => `${述(s)}\n【逐章之埋与兑、字估】\n${s.chapters.map(c => `第${c.ch}章（约${c.words}字）埋：${(c.setups || []).join('；') || '无'}｜兑：${(c.payoffs || []).join('；') || '无'}`).join('\n')}\n【第1—3章细案】\n${s.first3}\n【伏笔账】\n${s.ledger}\n【自查】\n${s.risks}`
const 号 = ['甲', '乙', '丙'].slice(0, 有.length)
const 留S = {type:'object', properties:{
  per:{type:'array', items:{type:'object', properties:{book:{type:'string', enum:号}, first_hesitate:{type:'integer', description:'第一次犹豫要不要往下看之章（无则 0）'}, drop_at:{type:'integer', description:'会弃书之章（读完此章不再看；一直追则 0）'}, best:{type:'string'}, worst:{type:'string'}}, required:['book','first_hesitate','drop_at','best','worst']}, minItems:号.length, maxItems:号.length},
  rank:{type:'array', items:{type:'string', enum:号}, minItems:号.length, maxItems:号.length, uniqueItems:true}, why:{type:'string'}}, required:['per','rank','why']}
const 型 = ['读了十年盗墓与民俗悬疑网文的老书虫，挑剔、没耐心，三章不上头就弃', '每天地铁上用手机追更的上班族，图爽、图钩子', '女性读者，爱看人物与感情，讨厌纯打怪', '常读严肃文学与推理小说的读者，看重逻辑与人物', '起点付费老读者，看过上千本开篇，对套路极敏感', '十九岁大学生，短视频时代的注意力，开头不抓人立刻划走', '四十岁的历史迷，喜欢秦汉与考古，讨厌胡编史实', '眼光最挑、弃书最快的网文编辑']
phase('读')
const 读 = await parallel(Array.from({length: 16}, (_, k) => () => {
  const 序 = 有.map((_, i) => (i + k) % 有.length)
  return agent(`下面是同一部长篇悬疑小说第一卷（第1—30章）的${有.length}份逐章剧情设计（去名·各当作独立之书而判）。你是一位读者：${型[k % 8]}。请设想每份都已写成小说、你从第1章读起：逐份判你第一次犹豫之章、会弃书之章（一直追则 0）、最抓你之处、最弱之处；再排你最会一口气追下去之序。⛔调用任何工具，读毕直接交结构化之答。\n\n${序.map(i => `〈${号[i]}〉\n${述(有[i][1])}`).join('\n\n')}`, {label: `读·${k + 1}`, phase: '读', schema: 留S, model: 'opus'})
}))
const 读果 = 读.filter(Boolean)
const 分 = {}
for (const r of 读果) r.rank.forEach((h, i) => { 分[h] = (分[h] || 0) + 号.length - i })
const 胜号 = Object.keys(分).sort((a, b) => 分[b] - 分[a])[0]
const 胜 = 有[号.indexOf(胜号)]
log(`读：${号.map(h => `${h}(${有[号.indexOf(h)][0]})=${分[h] || 0}`).join('、')}；胜 ${胜号}（${胜[0]}）`)
const 留述 = 读果.map((r, k) => r.per.map(p => `读${k + 1}·${p.book}(${有[号.indexOf(p.book)][0]})：犹豫 ${p.first_hesitate}、弃 ${p.drop_at}｜最抓：${p.best}｜最弱：${p.worst}`).join('\n')).join('\n')
const 攻S = {type:'object', properties:{issues:{type:'array', items:{type:'object', properties:{book:{type:'string'}, ch:{type:'integer'}, severity:{type:'string', enum:['致命','重','轻']}, problem:{type:'string'}, fix:{type:'string'}}, required:['book','ch','severity','problem','fix']}}, grafts:{type:'array', items:{type:'string'}}}, required:['issues','grafts']}
const 攻 = await parallel([['闭环', '逻辑与圣经：因果、动机、谁何时知何事、律之演法、日期与股数、与新纲之骨'], ['钩', '逐章之钩与节奏：哪章水、哪章钩不响、哪章信息给多或给少、开篇三章能否十人留十人']].map(([名, 指]) => () =>
  agent(`你是《九鼎镇气》第一卷设计之攻者·${名}（只读·⛔改档）。${愿}\n全读 \`设定/全书新纲_W939.md\` 与 \`设定/00_九鼎镇气_圣经.md\` 中第一卷所涉诸域（Read 分页读全，另可 grep）。三份设计全文：\n${有.map(([n, s], i) => `〈${号[i]}·${n}〉\n${全述(s)}`).join('\n\n')}\n审之指：${指}。逐份逐章书真病与其治（⛔凑），并书他份最该嫁接入胜者之物。只交结构化之答。`, {label: `攻·${名}`, phase: '读', schema: 攻S, model: 'fable', effort: 'xhigh'})))
phase('裁')
const 裁 = await agent(`你裁《九鼎镇气》第一卷（第1—30章）之定稿设计。${愿}\n${料}\n读者盲读十六席之果：胜者＝${胜号}（${胜[0]}）；各份之分：${号.map(h => `${h}=${分[h] || 0}`).join('、')}。读者逐份之犹豫、弃、最抓、最弱：\n${留述}\n\n三份设计：\n${有.map(([n, s], i) => `〈${号[i]}·${n}〉\n${述(s)}\n〈第1—3章细案〉\n${s.first3}\n〈伏笔账〉\n${s.ledger}\n〈自查〉\n${s.risks}`).join('\n\n')}\n\n二攻之病与嫁接：\n${攻.filter(Boolean).map(a => a.issues.map(x => `〔${x.book}·第${x.ch}章·${x.severity}〕${x.problem}｜治：${x.fix}`).join('\n') + '\n嫁接：' + a.grafts.join('；')).join('\n')}\n\n法：以胜者为骨（分差小于误差时可自择其骨，书由）；读者与二攻之见逐条判「真、不真、治、不治」并书由，许驳回；他份之长嫁接（注所自）；上列诸大事若读者之犹豫指向来得太晚，可提前并书由。所交为本程之择优稿（活案，正文读测之病可回头改）：逐章、第1—3章逐场细案、伏笔账、自查。⛔改任何档、⛔git。只交结构化之答。`, {label: '裁', phase: '裁', schema: 设S, model: 'fable', effort: 'xhigh'})
if (!裁) return {稿, 读: 读果, 攻, 裁: null, 验: null}
phase('验')
const 二 = [['定', 裁], ['胜', 胜[1]]]
const 验 = await parallel(Array.from({length: 16}, (_, k) => () => {
  const 序 = k % 2 ? [1, 0] : [0, 1]
  const H = ['甲', '乙']
  return agent(`下面是同一部长篇悬疑小说第一卷（第1—30章）的两份逐章剧情设计（去名·各当作独立之书而判）。你是一位读者：${型[(k + 3) % 8]}。设想都已写成小说、你从第1章读起：逐份判你第一次犹豫之章、会弃书之章（一直追则 0）、最抓你之处、最弱之处；再排序。⛔调用任何工具，读毕直接交结构化之答。\n\n${序.map((i, j) => `〈${H[j]}〉\n${述(二[i][1])}`).join('\n\n')}`, {label: `验·${k + 1}`, phase: '验', schema: {...留S, properties: {...留S.properties, per: {...留S.properties.per, items: {...留S.properties.per.items, properties: {...留S.properties.per.items.properties, book: {type:'string', enum: H}}}, minItems: 2, maxItems: 2}, rank: {type:'array', items:{type:'string', enum:H}, minItems:2, maxItems:2, uniqueItems:true}}}, model: 'opus'})
    .then(r => r && {...r, 配: 序.map(i => 二[i][0])})
}))
const 核 = await parallel([['闭环', '逻辑、因果、动机、知情时序、律、日期、与圣经与新纲之合；伏笔账逐条核：埋在何章、兑在何章、中间谁知道'], ['钩', '逐章之钩与节奏、开篇三章之留人']].map(([名, 指]) => () =>
  agent(`你复核《九鼎镇气》第一卷定稿设计·${名}（只读）。${愿}\n全读 \`设定/00_九鼎镇气_圣经.md\` 与 \`设定/全书新纲_W939.md\` 中第一卷所涉诸域（Read 分页读全，另可 grep）。择优稿全文：\n${全述(裁)}\n审之指：${指}。只列致命与重之病（无即空、⛔凑）。只交结构化之答。`, {label: `核·${名}`, phase: '验', schema: 攻S, model: 'fable', effort: 'xhigh'})))
return {稿: 有.map(([n, s]) => ({角: n, 设: s})), 读: 读果, 分, 胜号, 攻, 裁, 验: 验.filter(Boolean), 核}

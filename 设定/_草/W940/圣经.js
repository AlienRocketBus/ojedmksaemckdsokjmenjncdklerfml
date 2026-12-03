export const meta = {
  name: 'W940-bible',
  description: 'W940 二稿圣经：Fable 四席分域造（A 世界与九鼎／B1 要角／B2 余角／C 时空前史与物）→ 三席复核（闭环、执笔、覆盖）→ 诸域逐节治 → 一席终核',
  phases: [{ title: '预审' }, { title: '造' }, { title: '核' }, { title: '治' }, { title: '终核' }],
}
// 方案：设定/方案/W940.md（预审 wf_3a6ee661-583 之十七险俱治）。args.预审 → 只跑预审。果由主环存 设定/_草/W940/圣经_果.json、合.py 合档。
const 愿 = `作者之愿（1203）：《九鼎镇气》（旧名《镇冢秘术》）成中国第一、最好看的小说。二稿依 \`设定/全书新纲_W939.md\`（裁定版·读者盲读 8/8 首选）从头重写，十章一单元。本程造二稿之唯一圣经：执笔者写每一章都要翻它、信它；总站、人物册、动机图由它自动生成。旧圣经 340 万字，九成是一稿逐章之记，写时查不过来；新圣经须精、全、准、可查：凡写书要用的设定一条不缺，一稿之史、旧章号、旧裁之争、闸与流程一字不入。作者令：旧书之优质设定⛔扔，此番主在写好；改一条须有足由（新纲 ⑩ 之改单、W937 之约即足由），无足由即照旧。书名只是书名，⛔影响剧情。`
const 共料 = `共料（必读全文，Read 分页读至档尾；先一回读齐诸料再动笔，读料之间⛔长思）：\`设定/全书新纲_W939.md\`（全书之纲·尤 ②④⑤⑥⑧⑩）；\`设定/设定升级_W937.md\` 与 \`设定/设定升级_W937_约.json\`；旧圣经 \`设定/00_镇冢秘术_唯一总圣经.md\` 之 第 2746—2820 行（十四、废案；十六、终局校验句）、第 8011—8245 行（两层血图影像）、第 11494 行至档尾（大升级之要、D6、D3、余章、势诸裁、二稿总裁）。旧圣经全档另许 grep（其第 1—744 行开卷诸批之定案，以本域之关键词 grep）。`
const 规 = `规矩：
1. 新纲与旧圣经相抵者以新纲为准（新纲 ⑩ 改单逐条落入）；W937 之约逐条落入；旧圣经同一事有前後两说者以後裁为准；与新纲不抵之优质旧设定照留，以白话重述（⛔照抄旧档之号、旧章号、改单号、裁号、闸名、「第3xx章」之类一稿之痕）。
2. 章号只许出自新纲 ②③④⑥⑩ 之明文，或依 ② 之卷章区间推出而注「推」；无据即填 0 并入 open；⛔取料中一稿之章号。
3. 唯一之主：前史之事与其揭示之章、日期、节令、股数、余温之日、潮期、物之样用律去向——归 C；人之岁、谁何章知何事、动机——归 B1/B2；世界之律、九鼎、术语之义——归 A。非主之域只引（如「见 C·先人之匣」），⛔写其数与细。
4. 凡数（岁、年、日、里、股数）须与新纲一致、前後一致。凡改旧设定或新增无旧据之细，俱列 changes（新增者 old 书「新增·无旧据」）。
5. md 为执笔者读之全文（以「## 」分节，节名稳定、⛔重名，节下可「### 」，表用 markdown 表；白话、精确、可直接据以执笔，⛔空话）；data 只放索引（名、章号、一句话），其名与章号须在 md 中原样可见。
6. 新纲 ⑥（第1—30章逐章之拍与钩）所涉之人、地、物、律，凡属本域者逐个须有条目；新纲无据而须补者补之而入 changes，补不了者入 open。
⛔改任何档、⛔git。只交结构化之答。`
const S = (p, r) => ({type:'array', items:{type:'object', properties:p, required:r}})
const I = {type:'integer'}, T = {type:'string'}
const 域 = [
  {k: 'A', 名: '世界之机与九鼎', 料: `旧圣经第 745—1699 行（一—六）读全；\`设定/书脑/线料/\` 之 九股拉力全书行走引擎.md、九鼎之去.md、长生之价在路不在量.md、死地抽寿元.md、望气异眼.md 读全；门后之物.md、两半玉.md、禹之得道与禹册.md、禹启世袭与亡秦账.md、气祸账五胡盛唐安史.md 只许 grep。`,
    要: `①一页之要（九鼎是什么、被谁改成什么、不死药为何只够一人、苏衍身上九股、一鼎一问、骊山三条路）；②九鼎之谱（逐座：名、所在、原职、病、物、安之法与代价、安後松几股〔股数之日见 C〕、当面一问之题与答、卷章）；③世界之律（次序之律〔管接不管站〕、续命之律、一弦两用、余温之律〔日数见 C〕、潮之律、望气、碰手开眼与认位、四脉…逐条：律文、页上首演之章、代价、⛔什么）；④术语表；⑤古史之真相（禹、启、秦、泗水、楼兰一凿、赵阙与苏玄微当年、匠人之账——只书真相是什么；何年见 C、何章揭见 C）；⑥废案之⛔（旧圣经十四节逐条判：仍废者转为「⛔」之约，新纲已翻者注之）。⛔写：物之样与去向（C）、人之档（B）、日期（C）。`,
    S: {terms: S({name:T, def:T, first_ch:I, payoff_ch:I}, ['name','def','first_ch','payoff_ch']), rules: S({name:T, statement:T, first_shown_ch:I, cost:T, forbid:T}, ['name','statement','first_shown_ch','cost','forbid']), ding: S({name:T, place:T, vol:I, ch_from:I, ch_to:I, duty:T, sickness:T, creature:T, cost:T, question:T, answer:T}, ['name','place','vol','ch_from','ch_to','duty','sickness','creature','cost','question','answer'])}},
  {k: 'B1', 名: '要角七人', 料: `旧圣经第 1700—2179 行（七、人物唯一档案；八；九）与第 2572—2706 行（九站动机总表、按卷知情阶梯）读全；\`设定/03_人物新册.md\` 读全；\`设定/剧情庭题/D3_真拦之敌_主案.md\` 读全（新纲 ⑩·18 管章的人之线须对照之）；\`设定/书脑/线料/\` 之 赵阙.md、霍钧.md、玄微.md 读全。`,
    要: `只写七人：苏衍、沈鸢、老头（樗里闩）、赵阙、苏玄微、霍钧、黎东来。逐人唯一档案：外貌与声口（可写之细节三两样）、岁（丙戌年）、所欲、所惧、所瞒、病根、口头之习、与诸人之系、知情之时序（何章知何事）、逐卷之弧、终局；并动机之图（七人×十卷：此卷所欲、所为、所瞒——凭什么这样做，写实）与人物之约（谁⛔知何事於何章前、谁⛔死於何章前）。余人见 B2、⛔写。`,
    S: {characters: S({name:T, aliases:T, role:T, age:T, first_ch:I, look:T, voice:T, want:T, fear:T, secret:T, flaw:T, arc:T, fate:T}, ['name','aliases','role','age','first_ch','look','voice','want','fear','secret','flaw','arc','fate']), relations: S({a:T, b:T, how:T}, ['a','b','how']), motives: S({who:T, vol:I, want:T, does:T, hides:T}, ['who','vol','want','does','hides']), knowledge: S({who:T, ch:I, learns:T}, ['who','ch','learns'])}},
  {k: 'B2', 名: '余角与前三十章诸人', 料: `旧圣经第 1700—2179 行（七、人物唯一档案；八；九）读全；\`设定/03_人物新册.md\` 读全；\`设定/书脑/线料/\` 之 爷爷.md、樗里之名.md、活路账九站动机.md 读全。`,
    要: `写七要角（苏衍、沈鸢、老头、赵阙、苏玄微、霍钧、黎东来——B1 写）之外之诸人：钱满、刘二、东头、阿禾、爷爷、苏衍父母、管章的人、公输后人、樗里枢、陈队、寨老、渡口旧人、婶子，及新纲 ⑥ 第1—30章出场之一切次要人（无名者定其称呼）。逐人：外貌与声口、岁、所欲、所瞒、与要角之系、知情之时序、出场之卷章、终局；动机之图（诸人×其出场之卷）。`,
    S: {characters: S({name:T, aliases:T, role:T, age:T, first_ch:I, look:T, voice:T, want:T, fear:T, secret:T, flaw:T, arc:T, fate:T}, ['name','aliases','role','age','first_ch','look','voice','want','fear','secret','flaw','arc','fate']), relations: S({a:T, b:T, how:T}, ['a','b','how']), motives: S({who:T, vol:I, want:T, does:T, hides:T}, ['who','vol','want','does','hides']), knowledge: S({who:T, ch:I, learns:T}, ['who','ch','learns'])}},
  {k: 'C', 名: '时空、前史与物', 料: `旧圣经第 1616—1699 行（地点物件）、第 2123—2179 行、第 2396—2571 行（九站总蓝图）读全；旧硬时间线读 \`设定/_草/W940/旧时间线_短行.md\`（已切短行·只许 grep）；\`设定/书脑/线料/\` 之 地窖.md、血图.md、两半玉.md 读全。史实（2006 丙戌年月历：闰七月、腊月、除夕；2006 年夏川渝大旱；三峡 2006 年 9 月 20 日起蓄至 156 米；骊山、楼兰、罗布泊、贺兰山、连云港、南京之地理）可用 WebSearch 核，注「已核（出处）」或「未核」。`,
    要: `①全书之钟（逐卷起止之日〔农历与公历〕、节令、苏衍身上之股数、先人余温之十九日、除夕子时、潮期——与新纲 ⑤ 一致）；②前史年表（禹—启—秦—两千年—四十八年前青溪—苏家那一夜—爷爷守窖—二十年之藏—柏冢之悬赏：逐条何年、何人、何事、何章揭於页）；③地之册（十卷诸地：样子之可写细节、何章、何事；老宅、地窖、柏冢、骊山北坡入缝、坑沿、三台尤须细）；④物之册（两半玉、血图、先人之匣、钥、镇物、灯、朱红粉、沈鸢之刀、匠人之账、判词、末片摹本……逐物：样、用、律、首上页之章、去向）；⑤史实核表。⛔写：律之文（A）、人之档（B）。`,
    S: {calendar: S({vol:I, start:T, end:T, season:T, strands:T, notes:T}, ['vol','start','end','season','strands','notes']), prehistory: S({when:T, event:T, who:T, revealed_ch:I}, ['when','event','who','revealed_ch']), places: S({name:T, vol:I, ch_from:I, ch_to:I, look:T, events:T}, ['name','vol','ch_from','ch_to','look','events']), items: S({name:T, look:T, use:T, rules:T, first_ch:I, fate:T}, ['name','look','use','rules','first_ch','fate'])}},
]
const 稿S = d => ({type:'object', properties:{
  md:{type:'string', description:'本域之圣经全文 markdown'},
  changes:S({what:T, old:T, new:T, why:T}, ['what','old','new','why']),
  data:{type:'object', properties:d.S, required:Object.keys(d.S)},
  open:{type:'array', items:T}}, required:['md','changes','data','open']})
const 治S = d => ({type:'object', properties:{
  sections:S({title:{type:'string', description:'所替之「## 」节名（与前稿同名即整节替；新名即添於末）'}, md:{type:'string', description:'该节全文，含「## 」节首'}}, ['title','md']),
  changes_add:S({what:T, old:T, new:T, why:T}, ['what','old','new','why']),
  data:{type:'object', properties:d.S, required:Object.keys(d.S), description:'治後之全份 data（索引级、体小）'},
  open:{type:'array', items:T}, unfixed:{type:'array', items:T}}, required:['sections','changes_add','data','open','unfixed']})
if (args && args.预审) {
  phase('预审')
  const 险S = {type:'object', properties:{risks:S({ring:T, risk:T, fix:T}, ['ring','risk','fix']), verdict:{type:'string', enum:['可施','须改']}}, required:['risks','verdict']}
  const r = await parallel([['质', '圣经之质：分域会否漏、重、相抵；料够否；所交能否直接据以执笔第1—30章；终核能否逮住致命'], ['费与流', '费、时、止损、坑（缓存过期、席读料过多、续跑、schema）、所交之合与落盘、总站之生成、汰旧之险（删而断器、删而失真设定）']].map(([名, 指]) => () =>
    agent(`你预审《九鼎镇气》之方案 W940（只读·⛔改档）。读 \`设定/方案/W940.md\` 与其工作流脚本 \`设定/_草/W940/圣经.js\`。${愿}\n审之指：${指}。只书真险（无即空、⛔凑），每险书其环、其险、其防。只交结构化之答。`, {label: `预审·${名}`, phase: '预审', schema: 险S, model: 'opus'})))
  return {预审: r}
}
const 只 = (args && args.只域) || null   // 只重跑某域（续跑时他域取缓存）
phase('造')
const 稿 = await parallel(域.map(d => () => agent(`你是《九鼎镇气》二稿圣经之造者·${d.k}（${d.名}）——全中国最顶尖的小说设定师与故事架构师。四席分域同造一部圣经：A 世界之机与九鼎、B1 要角七人、B2 余角与前三十章诸人、C 时空前史与物；你只写本域，他域之事只引、⛔重写。${愿}
${共料}
本域之料：${d.料}
本域所交：${d.要}
${规}`, {label: `造·${d.k}`, phase: '造', schema: 稿S(d), model: 'fable', effort: 'xhigh'})))
const 缺 = 域.filter((d, i) => !稿[i]).map(d => d.k)
if (缺.length) { log(`造缺：${缺.join('、')}——以 resumeFromRunId 续跑补之`); return {稿, 缺, 核病: null, 治: null, 终: null} }
const 文 = (i, s) => `〈${域[i].k}·${域[i].名}〉\n${s.md}\n〈${域[i].k}·所改〉\n${s.changes.map(c => `- ${c.what}：${c.old} → ${c.new}（${c.why}）`).join('\n')}\n〈${域[i].k}·待定〉\n${s.open.join('\n')}`
const 全稿 = 稿.map((s, i) => 文(i, s)).join('\n\n')
const 病S = {type:'object', properties:{issues:S({domain:{type:'string', enum:['A','B1','B2','C']}, severity:{type:'string', enum:['致命','重','轻']}, where:T, problem:T, fix:T}, ['domain','severity','where','problem','fix'])}, required:['issues']}
const 主 = `每病归其「唯一之主」之域（日、股数、节令、余温之日、潮期、物、前史与其揭章→C；岁、知情时序、动机→B1〔七要角〕或 B2〔余人〕；律、九鼎、术语→A）。同一事两域说法不同者一律算致命。`
phase('核')
const 核 = await parallel([
  ['闭环', `四域之间、四域与新纲之间之相抵与断：数（岁、日、股数、章号——章号逐条对新纲之明文或卷章区间）、因果、动机之实、谁何时知何事、律之自洽；读 \`设定/设定升级_W937.md\` 与其约 json，逐约判落於何域何节、落得对否；新纲 ⑩ 改单逐条判之；新纲所引之 圣经:527、751、1040、1706、1846、1851、11608、11624（旧圣经之行）逐条 grep 其原文，判其设定已落入新圣经否`],
  ['执笔', `假你是执笔者，依新纲 ⑥ 逐章写第1—30章，只能查此圣经与新纲：逐章列你缺的、含糊的、两说的设定（人之貌与声口、地之样、物之律、谁知何事、日与时、规矩之边界），并查有无一稿之史、旧章号、改单号、流程之语混入`],
  ['覆盖', `读 \`设定/_草/W940/覆盖单.md\`（旧圣经三—七节诸条、十四节废案、W937 之约），逐项判「已入（何域何节）」「已改（changes 有由）」「丢失」——丢失者须 grep 旧圣经其行，判其为优质之设定（照留之）抑或一稿之史（可弃），优质而丢失者书为「重」病`],
].map(([名, 指]) => () => agent(`你复核《九鼎镇气》二稿圣经之稿·${名}（只读·⛔改档）。${愿}\n新纲：读 \`设定/全书新纲_W939.md\` 全文。旧圣经许 grep。\n四域之稿如下：\n${全稿}\n\n审之指：${指}。${主}每病书其处、其病、其治（治须具体到可照改）。只列真病、⛔凑。只交结构化之答。`, {label: `核·${名}`, phase: '核', schema: 病S, model: 'fable', effort: 'xhigh'})))
const 病 = 核.filter(Boolean).flatMap(r => r.issues)
log(`核得病 ${病.length}（致命 ${病.filter(x => x.severity === '致命').length}、重 ${病.filter(x => x.severity === '重').length}）；核席之空 ${核.filter(x => !x).length}`)
const 病单 = 病.map((x, n) => `${n + 1}.〔${x.domain}·${x.severity}〕${x.where}：${x.problem}｜治：${x.fix}`).join('\n')
phase('治')
const 治 = await parallel(域.map((d, i) => () => {
  const 我 = 病.filter(x => x.domain === d.k)
  if (!我.length) return Promise.resolve(null)
  return agent(`你是《九鼎镇气》二稿圣经之造者·${d.k}（${d.名}），治你之稿。${愿}
${共料}（只须为治病而查，⛔重读全料。）
你之前稿：
${文(i, 稿[i])}
〈data〉${JSON.stringify(稿[i].data)}
他域之前稿（只供对齐，⛔改他域）：
${域.map((e, j) => j === i ? '' : `〈${e.k}〉\n${稿[j].md}`).join('\n\n')}
全部病单（他域亦同时各治其病——凡他域将改之数与事，以病单之治为准对齐）：
${病单}
你只治属 ${d.k} 之病（逐条治；治不了者入 unfixed 书其由）。所交：sections＝须改之节之全文（节名与前稿同即整节替，新节即添），⛔交未改之节；changes_add＝新增之改；data＝治後全份；open＝治後仍待定者。${规}`, {label: `治·${d.k}`, phase: '治', schema: 治S(d), model: 'fable', effort: 'xhigh'})
}))
const 治败 = 域.filter((d, i) => 病.some(x => x.domain === d.k) && !治[i]).map(d => d.k)
if (治败.length) log(`治败：${治败.join('、')}——用前稿；主环须补治`)
const 套 = (s, t) => {
  if (!t) return s
  let md = s.md
  for (const x of t.sections) {
    const re = new RegExp(`(^|\\n)## ${x.title.replace(/^##\s*/, '').replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*\\n[\\s\\S]*?(?=\\n## |$)`)
    const body = x.md.startsWith('## ') ? x.md : `## ${x.title}\n${x.md}`
    md = re.test(md) ? md.replace(re, (m, p) => `${p}${body.trimEnd()}\n`) : `${md.trimEnd()}\n\n${body}`
  }
  return {md, changes: s.changes.concat(t.changes_add), data: t.data, open: t.open, unfixed: t.unfixed}
}
const 终稿 = 稿.map((s, i) => 套(s, 治[i]))
phase('终核')
const 终 = await agent(`你终核《九鼎镇气》二稿圣经（只读·⛔改档）。${愿}\n新纲：\`设定/全书新纲_W939.md\`（可 grep 或读）。复核之病单（已交诸域治）：\n${病单}\n\n四域治後之稿：\n${终稿.map((s, i) => 文(i, s)).join('\n\n')}\n\n只列仍在之致命与重之病（四域相抵、与新纲相抵、病单之治未落、执笔第1—30章必缺），无即空、⛔凑。${主}只交结构化之答。`, {label: '终核', phase: '终核', schema: 病S, model: 'opus'})
return {稿: 终稿, 前稿: 稿, 核病: 病, 治败, 终}

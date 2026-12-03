export const meta = {
  name: 'W940-bible',
  description: 'W940 二稿圣经：Fable 三席分域造（世界与九鼎／人物与动机／时空与物）→ 二席 Fable 复核（闭环、执笔可用）→ 三席各治 → 一席终核',
  phases: [{ title: '预审' }, { title: '造' }, { title: '核' }, { title: '治' }, { title: '终核' }],
}
// 方案：设定/方案/W940.md。args.预审 → 只跑预审二攻（读方案与本脚本）。
const 愿 = `作者之愿（1203）：《九鼎镇气》（旧名《镇冢秘术》）成中国第一、最好看的小说。二稿依 \`设定/全书新纲_W939.md\`（裁定版·读者盲读 8/8 首选）从头重写，十章一单元。本程造二稿之唯一圣经：执笔者写每一章时都要翻它、信它。旧圣经 340 万字，九成是一稿逐章之记，写时查不过来；新圣经须精、全、准、可查：凡写书要用的设定一条不缺，一稿之史、旧章号、旧裁之争、闸与流程一字不入。作者令：旧书之优质设定⛔扔，此番主在写好；改一条须有足由（新纲 ⑩ 之改单、W937 之约即足由），无足由即照旧。书名只是书名，⛔影响剧情。`
const 共料 = `必读全文（Read 分页读至档尾）：\`设定/全书新纲_W939.md\`（全书之纲·十节·尤 ②④⑤⑥⑧⑩）；\`设定/设定升级_W937.md\` 与 \`设定/设定升级_W937_约.json\`（已审之设定升级十六约）；旧圣经 \`设定/00_镇冢秘术_唯一总圣经.md\` 第 11635 行至档尾（二稿总裁：一稿诸律之作废）。`
const 规 = `规矩：新纲与旧圣经相抵者，以新纲为准（新纲之 ⑩ 改单逐条落入）；W937 之约逐条落入；旧圣经中与新纲不抵之优质设定照留（以白话重述，⛔照抄旧档之号、旧章号、改单号、裁号、闸名）。凡数（岁、年、日、里、斤、股数）须前後一致。凡你所改旧设定，列入 changes（何物、旧、新、由）。⛔改任何档、⛔git。md 以「## 」分节，节下可「### 」，表用 markdown 表；文字白话、精确、可直接据以执笔，⛔空话。只交结构化之答。`
const 域 = [
  {k: 'A', 名: '世界之机与九鼎', 料: `旧圣经第 745—1699 行（一、这本书讲什么；二、权威规则；三、世界的底层机制；四、望气与古玉；五、地点物件与原场；六、四脉）须读全；\`设定/书脑/线料/\` 之 九股拉力全书行走引擎.md、九鼎之去.md、长生之价在路不在量.md、死地抽寿元.md、望气异眼.md 读全；门后之物.md、两半玉.md、禹之得道与禹册.md、禹启世袭与亡秦账.md、气祸账五胡盛唐安史.md 只许 grep。`,
    要: `写出：①一页之要（这本书的世界一页说清：九鼎是什么、被谁改了、改成什么、为什么不死药只够一人、苏衍身上九股、一鼎一问、骊山三条路）；②九鼎之谱（九座逐座：名、所在、原职、病、物〔浸卒、挂壳、翻花、鼓皮、错影、稠人…〕、安之法与代价、安时苏衍松几股、当面问答之题与答、所在卷章）；③世界之律（次序之律〔管接不管站〕、续命之律、一弦两用、余温十九日、潮、望气、玉与血图、碰手开眼与认位、四脉…——逐条：律之文、页上如何演出〔首演之章〕、代价、⛔什么）；④术语表（逐词：义、首上页之章、兑现之章）；⑤古史之底（禹、九鼎、启、秦、泗水、楼兰一凿、赵阙与苏玄微当年、匠人之账——只书新纲所用之真相与其揭示之章）。`,
    数: `data.terms[{name,kind,def,first_ch,payoff_ch}]、data.rules[{name,statement,first_shown_ch,cost,forbid}]、data.ding[{name,place,vol,chapters,duty,sickness,creature,how_to_set,cost,strands_after,question,answer}]`},
  {k: 'B', 名: '人物与动机', 料: `旧圣经第 1700—2179 行（七、人物唯一档案；八、两条旧案之夜；九、柏冢诱捕）与第 2572—2706 行（九站动机总表、按卷知情阶梯）须读全；\`设定/03_人物新册.md\` 读全；\`设定/书脑/线料/\` 之 赵阙.md、霍钧.md、玄微.md、爷爷.md、樗里之名.md、活路账九站动机.md 读全或分页读（每档至少读其首末与所涉新纲之段）。`,
    要: `写出：①人物总表（谁、何身、首上页之章、全书之弧一句、终局之命）；②逐人之唯一档案（主角苏衍、沈鸢、老头〔樗里闩〕、赵阙、苏玄微、霍钧、黎东来、钱满、刘二、东头、阿禾、爷爷、苏衍父母、管章的人、公输后人、樗里枢、陈队等新纲所用诸人，及前三十章出场之次要人）：外貌与声口（三两样可写之细节）、岁（丙戌年）、所欲、所惧、所瞒、病根、口头之习、与诸人之系、知情之时序（何章知何事）、全书之弧（逐卷之变）、终局；③动机之图（逐卷×主要人物：此卷所欲、所为、所瞒；赵阙、霍钧、黎东来、老头、沈鸢 五人尤须逐卷写实——他们凭什么这样做）；④人物之约（⛔之事：谁⛔知何事於何章前、谁⛔死於何章前…）。`,
    数: `data.characters[{name,aliases,role,age,first_ch,look,voice,want,fear,secret,flaw,arc,fate,relations:[{to,how}]}]、data.motives[{who,vol,want,does,hides}]、data.knowledge[{who,ch,learns}]`},
  {k: 'C', 名: '时空、前史与物', 料: `旧圣经第 1616—1699 行（地点物件）、第 2123—2179 行（两条旧案之夜、柏冢诱捕）、第 2396—2571 行（九站总蓝图）须读全；第 2180—2226 行（旧硬时间线·行极长）只许 grep；\`设定/书脑/线料/\` 之 地窖.md、血图.md、两半玉.md 读全或分页读。史实（2006 丙戌年月历：闰七月、腊月、除夕；2006 年夏川渝大旱；三峡 2006 年 9 月 20 日起蓄至 156 米；骊山、楼兰、罗布泊、贺兰山、连云港、南京之地理）可用 WebSearch 核，核得者注「已核」，未核者注「未核」。`,
    要: `写出：①全书之钟（丙戌年正月至除夕：逐卷之起止日、节令、苏衍身上之股数、先人余温之十九日、除夕子时、潮期——与新纲 ⑤ 一致，日期⛔自相抵）；②前史年表（禹—启—秦—两千年—四十八年前青溪—苏家那一夜—爷爷守窖—二十年之藏—柏冢之悬赏：逐条何年、何人、何事、何章揭於页）；③地之册（十卷诸地：何地、何样子〔可写之细节〕、何章、在此发生何事；老宅、地窖、柏冢、骊山北坡入缝与坑沿与三台尤须细）；④物之册（两半玉、血图、先人之匣、钥、镇物、灯、朱红粉、沈鸢之刀、匠人之账、判词、末片摹本……逐物：何样、何用、律、首上页之章、去向）；⑤史实核表（新纲所依之史实逐条：已核／未核、出处）。`,
    数: `data.calendar[{vol,start,end,season,strands,notes}]、data.prehistory[{when,event,who,revealed_ch}]、data.places[{name,vol,chapters,look,events}]、data.items[{name,look,use,rules,first_ch,fate}]`},
]
const 稿S = {type:'object', properties:{
  md:{type:'string', description:'本域之圣经全文 markdown'},
  changes:{type:'array', items:{type:'object', properties:{what:{type:'string'}, old:{type:'string'}, new:{type:'string'}, why:{type:'string'}}, required:['what','old','new','why']}},
  data:{type:'object', description:'本域之结构化数据（键见令）'},
  open:{type:'array', items:{type:'string'}, description:'本域仍须他域或主环定之事'}},
  required:['md','changes','data','open']}
if (args && args.预审) {
  phase('预审')
  const 险S = {type:'object', properties:{risks:{type:'array', items:{type:'object', properties:{ring:{type:'string'}, risk:{type:'string'}, fix:{type:'string'}}, required:['ring','risk','fix']}}, verdict:{type:'string', enum:['可施','须改']}}, required:['risks','verdict']}
  const r = await parallel([['质', '圣经之质：分域会否漏、重、相抵；料够否；所交能否直接据以执笔第1—30章；终核能否逮住致命'], ['费与流', '费、时、止损、坑（缓存过期、席读料过多、续跑、schema）、所交之合与落盘、总站之生成、汰旧之险（删而断器、删而失真设定）']].map(([名, 指]) => () =>
    agent(`你预审《九鼎镇气》之方案 W940（只读·⛔改档）。读 \`设定/方案/W940.md\` 与其工作流脚本 \`设定/_草/W940/圣经.js\`。${愿}\n审之指：${指}。只书真险（无即空、⛔凑），每险书其环、其险、其防。只交结构化之答。`, {label: `预审·${名}`, phase: '预审', schema: 险S, model: 'opus'})))
  return {预审: r}
}
phase('造')
const 稿 = await parallel(域.map(d => () => agent(`你是《九鼎镇气》二稿圣经之造者·${d.k}（${d.名}）——全中国最顶尖的小说设定师与故事架构师。三席分域同造一部圣经：A 世界之机与九鼎、B 人物与动机、C 时空前史与物；你只写本域，他域之事只引（如「见 B·赵阙」）、⛔重写。${愿}
${共料}
本域之料：${d.料}
本域所交：${d.要}
结构化之数据：${d.数}（章号用整数；无则 0）。
${规}`, {label: `造·${d.k}`, phase: '造', schema: 稿S, model: 'fable', effort: 'xhigh'})))
if (稿.some(x => !x)) return {稿, 核: null, 治: null, 终: null}
const 全稿 = 域.map((d, i) => `〈${d.k}·${d.名}〉\n${稿[i].md}\n〈${d.k}·所改〉\n${稿[i].changes.map(c => `- ${c.what}：${c.old} → ${c.new}（${c.why}）`).join('\n')}\n〈${d.k}·待定〉\n${稿[i].open.join('\n')}`).join('\n\n')
const 病S = {type:'object', properties:{issues:{type:'array', items:{type:'object', properties:{domain:{type:'string', enum:['A','B','C']}, severity:{type:'string', enum:['致命','重','轻']}, where:{type:'string'}, problem:{type:'string'}, fix:{type:'string'}}, required:['domain','severity','where','problem','fix']}}}, required:['issues']}
phase('核')
const 核 = await parallel([
  ['闭环', '三域之间、三域与新纲之间之相抵与断：数（岁、日、股数、章号）、因果、动机之实、谁何时知何事、律之自洽；新纲 ⑩ 改单与 W937 之约是否逐条落入、落得对'],
  ['执笔', '假你是执笔者，依新纲 ⑥ 逐章写第1—30章，只能查此圣经与新纲：逐章列你缺的、含糊的、两说的设定（人之貌与声口、地之样、物之律、谁知何事、日与时、规矩之边界）；并查有无一稿之史、旧章号、流程之语混入'],
].map(([名, 指]) => () => agent(`你复核《九鼎镇气》二稿圣经之稿·${名}（只读·⛔改档）。${愿}\n新纲：读 \`设定/全书新纲_W939.md\` 全文。旧圣经只许 grep（核旧设定是否被无由丢失）。\n三域之稿如下：\n${全稿}\n\n审之指：${指}。每病归一域（A／B／C），书其处、其病、其治（治须具体到可照改）。只列真病、⛔凑。只交结构化之答。`, {label: `核·${名}`, phase: '核', schema: 病S, model: 'fable', effort: 'xhigh'})))
const 病 = 核.filter(Boolean).flatMap(r => r.issues)
log(`核得病 ${病.length}（致命 ${病.filter(x => x.severity === '致命').length}、重 ${病.filter(x => x.severity === '重').length}）`)
phase('治')
const 治 = await parallel(域.map((d, i) => () => {
  const 我 = 病.filter(x => x.domain === d.k)
  if (!我.length) return Promise.resolve(稿[i])
  return agent(`你是《九鼎镇气》二稿圣经之造者·${d.k}（${d.名}），治你之稿。${愿}
${共料}（只须为治病而查，⛔重读全料。）
你之前稿：
〈md〉
${稿[i].md}
〈changes〉${JSON.stringify(稿[i].changes)}
〈data〉${JSON.stringify(稿[i].data)}
〈open〉${JSON.stringify(稿[i].open)}
他域之稿（只供对齐，⛔改他域）：
${域.map((e, j) => j === i ? '' : `〈${e.k}〉\n${稿[j].md}`).join('\n\n')}
复核所得本域之病（逐条治；不治者於 open 书其由）：
${我.map((x, n) => `${n + 1}.〔${x.severity}〕${x.where}：${x.problem}｜治：${x.fix}`).join('\n')}
交治後之全稿（md、changes、data、open 俱全，⛔只交改处）。${规}`, {label: `治·${d.k}`, phase: '治', schema: 稿S, model: 'fable', effort: 'xhigh'})
}))
const 终稿 = 治.map((x, i) => x || 稿[i])
phase('终核')
const 终 = await agent(`你终核《九鼎镇气》二稿圣经（只读·⛔改档）。${愿}\n新纲：\`设定/全书新纲_W939.md\`（可 grep 或读）。三域治後之稿：\n${域.map((d, i) => `〈${d.k}·${d.名}〉\n${终稿[i].md}`).join('\n\n')}\n\n只列仍在之致命与重之病（三域相抵、与新纲相抵、执笔第1—30章必缺），无即空、⛔凑。只交结构化之答。`, {label: '终核', phase: '终核', schema: 病S, model: 'opus'})
return {稿: 终稿, 核病: 病, 终: 终}

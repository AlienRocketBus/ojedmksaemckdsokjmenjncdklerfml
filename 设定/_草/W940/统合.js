export const meta = {
  name: 'W940-unify',
  description: 'W940 圣经统合：Fable 一席逐条治跨域之病（就地改稿）→ Fable 一席补秦与禹之前史全卷（赵阙之来历、禹之道与启之考、亡秦与气祸）→ Opus 终核 → 有致命则 Fable 再治一回',
  phases: [{ title: '统合' }, { title: '补' }, { title: '核' }, { title: '再治' }],
}
// 稿：设定/_草/W940/圣经_稿.md（主环零 token 合出）；诸席就地 Edit 此档（只此一档）；data 之改以 patches 交主环套入 json。
const 稿 = '设定/_草/W940/圣经_稿.md'
const 愿 = `作者之愿（1203）：《九鼎镇气》成中国第一、最好看的小说；二稿依 \`设定/全书新纲_W939.md\`（裁定版）重写。\`${稿}\` 是二稿唯一圣经之稿（A 世界与九鼎、B1 要角七人、B2 余角、C 时空前史与物、附），执笔者写每一章都要翻它、信它。旧书之优质设定⛔扔；改一条须有足由。书名只是书名。`
const 守 = `规矩：只许 Read、Grep、Edit 本档 \`${稿}\`（⛔改他档、⛔git、⛔Write 整档覆盖）；Edit 前必 Read 其处。唯一之主：日期、日数、里数、股数、物之样用去向、前史与揭章→C；岁、知情时序、动机→B1/B2；律、鼎、术语→A——两域相抵者改非主之域就主，主之域自身有错则改主而同步他域。章号只出新纲明文或卷区间之推（注「推」）。同事於全档只许一说：改一处即 Grep 全档同词而一并改齐。⛔写一稿之史、旧章号、改单号。`
const P = {type:'object', properties:{
  done:{type:'array', items:{type:'string'}, description:'逐条：病号或事、改於何处、改成什么'},
  undone:{type:'array', items:{type:'string'}, description:'未治者与其由'},
  patches:{type:'array', items:{type:'object', properties:{domain:{type:'string', enum:['A','B1','B2','C']}, key:{type:'string'}, name:{type:'string', description:'所改之条之 name／who（新增则新名）'}, field:{type:'string'}, value:{type:'string'}}, required:['domain','key','name','field','value']}, description:'json 索引须随改者（key 如 characters、items、prehistory；field 如 first_ch；value 字串，数则写数字）'}},
  required:['done','undone','patches']}
phase('统合')
const 一 = await agent(`你是《九鼎镇气》二稿圣经之统合者——全中国最顶尖的小说设定师。四席分域而造，复核与终核得跨域之病。你一人通览全档，逐条治之，令全档一说、闭环。${愿}
先读：\`${稿}\` 全档（分页读至档尾）；\`设定/全书新纲_W939.md\` 全文；病单 \`设定/_草/W940/统合_病单.md\` 全文（终核所列 28 条〔先治致命〕、诸域未治、诸域待定——待定之事凡新纲有据或闭环可推者一并定之，定不了者留於附之待定）。
${守}
治毕：附之「待定」节删去已定者。只交结构化之答。`, {label: '统合', phase: '统合', schema: P, model: 'fable', effort: 'xhigh'})
phase('补')
const 二 = await agent(`你是《九鼎镇气》二稿圣经之补者·秦与禹——全中国最顶尖的历史小说家与设定师。作者 1203 令：赵阙须是绝世奇才、像灭霸那样令人深思；禹知长生而不取——「后世的事交给后世的人」；禹以长生考启、启拒、禹明授益而暗托启；赵阙与苏玄微的秦朝故事须详写（可占若干章）。现稿於此偏薄（只得线料之摘）。${愿}
必读全文：\`设定/裁_20261106_赵阙之升华.md\`、\`设定/裁_20261106_禹之得道与禹册之形.md\`、\`设定/裁_20261107_禹启世袭与亡秦账之落.md\`、\`设定/裁_20261107_气祸账_五胡盛唐安史.md\`、\`设定/裁_20261107_长生之价在路不在量.md\`；旧圣经 \`设定/00_镇冢秘术_唯一总圣经.md\` 第 829—1018 行（起源纪与机制之首）；\`${稿}\` 之 A§一、A 之古史之真相、B1 之赵阙与苏玄微、C 之前史年表（Grep 定位後读）；\`设定/全书新纲_W939.md\`（Grep 赵阙、玄微、禹、启、邯郸、末片、泗水、楼兰、王气、县志）。
所做：①於档中附之前添一部「# D　秦与禹：前史全卷」：D1 禹之道（得道、铸鼎、知长生而不取之哲〔以人物之行与一句话立之，⛔说教〕、禹册铜片全函之形与末片）、D2 启之考（两人之法、启拒、明授益暗托启、传的是门不是天下、骂名；史书之依据两说同在）、D3 赵阙一生（邯郸围城之孤、候星望气、救敌国一村、读铜片而错读末片、泗水岸边之句、「九鼎能让陛下不死」、挟帝拔桩、灭霸之算「瘦一圈总比死一半少」、两千年攥网与理网、偷偷放泉）、D4 苏玄微一生（方士铁规、丹砂吃坏、只花自己、与赵阙同署而知情、两人共永生之交易、摊牌、启阵之夜撒手之由——「听过价钱」与「亲眼看过价钱」之别依新纲 ① 治8）、D5 启阵之夜逐拍（可直接据以写 2—3 章）、D6 亡秦与气祸（鼎定地不保一姓；秦速亡；汉兴人相食与理网；五胡、盛唐、安史、五代之气祸落冀与北——与冀鼎之漏相连；何卷何章以何物证上页：第六卷冀鼎为主场、第七卷匠账、第八卷邯郸、第九卷王气与县志、第一卷只一画面）、D7 秦线可写之章之候（逐段：何事、可凭之源〔匠账、铜片、赵阙亲述、合玉之残影〕、宜落何卷——供全书穿插之设计取用，⛔定章号）。②A、B1、C 中与 D 相抵或过简之处就地改齐（同事一说）。
${守}
只交结构化之答。`, {label: '补·秦与禹', phase: '补', schema: P, model: 'fable', effort: 'xhigh'})
phase('核')
const 病S = {type:'object', properties:{issues:{type:'array', items:{type:'object', properties:{domain:{type:'string'}, severity:{type:'string', enum:['致命','重','轻']}, where:{type:'string'}, problem:{type:'string'}, fix:{type:'string'}}, required:['domain','severity','where','problem','fix']}}}, required:['issues']}
const 核 = await agent(`你终核《九鼎镇气》二稿圣经（只读·⛔改档）。${愿}\n读 \`${稿}\` 全档、\`设定/全书新纲_W939.md\` 全文。只列仍在之致命与重之病：域间相抵（同一事两说）、与新纲相抵、执笔第1—30章必缺、D 部与 A/B1/C 相抵。无即空、⛔凑。只交结构化之答。`, {label: '终核', phase: '核', schema: 病S, model: 'opus'})
let 三 = null
const 致 = (核 && 核.issues || []).filter(x => x.severity !== '轻')
if (致.length) {
  phase('再治')
  三 = await agent(`你是《九鼎镇气》二稿圣经之统合者，再治一回。${愿}\n先读 \`${稿}\` 全档。终核所得之病：\n${致.map((x, n) => `${n + 1}.〔${x.domain}·${x.severity}〕${x.where}：${x.problem}｜治：${x.fix}`).join('\n')}\n逐条治之（真病则改；终核误判者於 undone 书其由）。${守}\n只交结构化之答。`, {label: '再治', phase: '再治', schema: P, model: 'fable', effort: 'xhigh'})
}
return {一, 二, 核, 三}

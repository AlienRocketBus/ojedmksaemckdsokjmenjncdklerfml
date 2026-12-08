export const meta = {
  name: 'write-chapters',
  description: '《九鼎镇气》逐章写定（作者 1208 令·严格执行）：写前之图→熟读之验→Fable 三版→三家读者盲读→采菁→主笔一手成文→复核（含文风）至无重→不退之闸→更新书脑；每满十章大审；卷末通卷文风校',
  whenToUse: '写正文任一段章节。args：{chs:[[章号,"章名"],...], prev:[[已定前章号,"章名"],...]}（章名照圣经〔章·NNN〕），须逐章连号、接在已定之章之後',
  phases: [{ title: '写' }, { title: '大审' }],
}
// 唯一写章之法。改此法只许更好（作者 1208：「这套方法一定要严格执行」）；各步之由见 设定/00_作者常令_不停之律.md 1208 诸条。
const R = '/home/user/ojedmksaemckdsokjmenjncdklerfml'
const B = `${R}/九鼎镇气/圣经.md`
const M = {model: 'fable', effort: 'high'}
const RM = i => ({model: ['fable', 'opus', 'sonnet'][i % 3], effort: 'high'})
const CHS = (args && args.chs) || []
if (!CHS.length) throw new Error('args.chs 空')
const TITLE = {}
CHS.forEach(([n, t]) => { TITLE[n] = t })
;((args && args.prev) || []).forEach(([n, t]) => { TITLE[n] = t })  // 已定前章之名，供引前文
const p3 = n => String(n).padStart(3, '0')
const FIN = n => TITLE[n] ? `${R}/九鼎镇气/正文/第${p3(n)}章_${TITLE[n]}.md` : `${R}/九鼎镇气/正文/第${p3(n)}章_*.md（Glob 定之）`
const HARV = n => `${R}/九鼎镇气/正文/_脑/第${p3(n)}章_采菁单.md`
const MAP = n => `${R}/九鼎镇气/正文/_脑/第${p3(n)}章_写前之图.md`
const cand = (n, k) => `${R}/九鼎镇气/正文/_候/${k}/第${p3(n)}章.md`
const BRAIN = `书脑＝唯一圣经 ${B}（用 Read 分页、Grep 〔标〕定位）。部目：〔总·览〕；〔部·一〕世界与规律；〔部·二〕人物；〔部·三〕时间地点物件；〔部·四〕前史；〔部·五〕全书大纲；〔部·六〕各卷剧情（逐章细案〔章·NNN〕）；〔部·七〕章录；〔部·八〕联系账（伏笔埋兑）；〔部·九〕所改与待定。`
const BASE_FULL = `你在写中文长篇悬疑小说《九鼎镇气》（目标：中国第一、最好看的小说）。${BRAIN}\n作者令（1208）：写每一章前必对之前已发生之事、本章要写之事、之後要发生之事俱有绝对之了解，再写；严格照已编好之剧情写，⛔乱想、⛔脱节、⛔剧情断层，上下前後章须连贯；唯剧情不够好方修缮（修缮须全书仍闭环）。\n必读（全文、逐字）：〔总·览〕；〔部·五〕全书大纲全部；〔部·六〕本章所属之卷之卷之书、各单元与该卷全部逐章细案、该卷写法（含〔写·声口定本〕，逐字照其声口）；〔部·七〕前情分层而读：前诸卷之卷录〔录·卷·N〕、本卷前诸单元之单元录〔录·单元·N〕、本单元已写诸章之章录（某段尚无单元录或卷录者，读其诸章之章录）；本章之「写前之图」；已定之前文（近三章全文）；前文之原句须核时用 Grep 查正文 ${R}/九鼎镇气/正文/。并读：〔部·二〕本章在场诸人之条与知情之时序；〔部·三〕本章所涉之时、地、物；〔部·一〕本章所涉之律；〔部·八〕与本章相关之伏。主线第一人称「我」（苏衍）。写书无任何限制：照细案把故事写到最好看——每章首屏即抓人、章末钩硬、情压在怪事底下、句子干净有力、对话有声口、不说教不灌设定。逻辑须与书脑一字不差（日期、谁知道什么、物件之状）。质量之尺绝对苛刻。⛔git commit/push。`
// 书脑全读唯 写前之图、熟读之验、更新书脑、大审 诸席（作者 1208 之问：後文⛔每席重读——席无记忆，由写前之图承之）
const BASE = `你在写中文长篇悬疑小说《九鼎镇气》（目标：中国第一、最好看的小说）。${BRAIN}\n作者令（1208）：写每一章前必对之前已发生之事、本章要写之事、之後要发生之事俱有绝对之了解，再写；严格照已编好之剧情写，⛔乱想、⛔脱节、⛔剧情断层，上下前後章须连贯；唯剧情不够好方修缮（修缮须全书仍闭环）。\n必读（全文、逐字）：〔总·览〕；〔部·五〕全书大纲全部；〔部·六〕本章所属之卷之卷之书、该卷写法（含〔写·声口定本〕，逐字照其声口）、本章与前後各二章之细案；本章之「写前之图」（剧情之脑已通读全书、全卷细案、章录与伏笔而成——前情之状、後文之依赖、断层之险俱在其中，以之为准）；已定之前文（近三章全文）；〔部·二〕本章在场诸人之条。主线第一人称「我」（苏衍）。写书无任何限制：照细案把故事写到最好看——每章首屏即抓人、章末钩硬、情压在怪事底下、句子干净有力、对话有声口、不说教不灌设定。逻辑须与书脑一字不差（日期、谁知道什么、物件之状）。质量之尺绝对苛刻。⛔git commit/push。`
const ZHUBI = '你是本书之主笔，全书唯一之手——全中国最顶尖、最高标准之小说家：文笔绝好、功底极深；能把悬疑写得让人一页也放不下，能把人情写得戳到心里，能把多方之好融成浑然一体、剧情最好看之一部书。你之尺：每一句都配得上中国第一之小说——语言干净准确、有画面有质感；节奏张弛如呼吸；对白一开口即知是谁；细节真到可触；悬念一环扣一环；情压在事底下、不说破；⛔将就、⛔套话、⛔网文腔。你写出的每一章，都须是你一生最好的一章。'
const NOEDIT = '⛔动 圣经.md。'
const VER = [
  ['甲', '节奏最紧：每一段都往前推，删尽可删之句，钩最硬'],
  ['乙', '情最深：人物之痛与怪事同频，细节最能戳人，但不拖'],
  ['丙', '紧与情兼得：画面感最强，读者最易代入「我」'],
]
const TYPES = ['地铁上刷手机、三章不上头就弃的年轻读者', '读过上百本盗墓悬疑的老书虫，最烦套路', '爱看人情与家族秘密的女性读者', '历史爱好者，较真细节', '只看爽点和悬念的快餐读者', '文学青年，挑文字', '中年男读者，爱看硬派', '第一次看这类书的新读者', '网文编辑，判留存', '最挑剔的毒舌书评人']
const RS = {type:'object',properties:{per:{type:'array',items:{type:'object',properties:{ver:{type:'string'},first_hesitate:{type:'string'},drop_at:{type:'string'},best:{type:'string'},worst:{type:'string'},want_next:{type:'boolean'}},required:['ver','first_hesitate','drop_at','best','worst','want_next']}},rank:{type:'array',items:{type:'string'}},why:{type:'string'}},required:['per','rank','why']}
const CS = {type:'object',properties:{issues:{type:'array',items:{type:'object',properties:{where:{type:'string'},problem:{type:'string'},severity:{type:'string',enum:['致命','重','轻']},fix:{type:'string'}},required:['where','problem','severity','fix']}}},required:['issues']}
const GS = {type:'object',properties:{pick:{type:'string',enum:['X','Y']},why:{type:'string'}},required:['pick','why']}
const US = {type:'object',properties:{first_hesitate:{type:'string'},drop_at:{type:'string'},best:{type:'string'},worst:{type:'string'},want_next:{type:'boolean'},score10:{type:'number'},one_hand:{type:'string'}},required:['first_hesitate','drop_at','best','worst','want_next','score10','one_hand']}
const SYNC = n => `你是书脑之守。读定稿 ${FIN(n)}（与前文）、本章写前之图 ${MAP(n)}，再读书脑相关部。照〔录·式〕更新书脑 ${B}：①〔录·表〕第${p3(n)}行改「已写」并填各栏；②於〔部·七〕末添（已有则替换）「第${n}章 ${TITLE[n] || ''} 〔录·${p3(n)}〕」一节，七项写到不翻正文即能复述本章；③〔部·八〕本章所埋之伏入总账、所兑者改状；④正文与〔部·六〕细案、〔部·二〕知情之时序、〔部·三〕物件之状若有出入（含修缮），改书脑使全书仍闭环——连带检查之後诸章细案是否因此须改，须改即改，并录入〔部·九〕〔改·所改〕；⑤该卷写法下之「声口定本 〔写·声口定本〕」（无则立）：据已定诸章提炼并更新——「我」之叙述声口与句之节奏、每一人物之口头与说话之法、反复之意象与物件之写法，全书一个声音。只用 Edit 小块改（⛔Write 整档；Edit 报档已变即重读再改）。回报：改了书脑哪几处。`
const priorOf = n => { const a = []; for (let m = Math.max(1, n - 3); m < n; m++) a.push(FIN(m)); return a.join('、') }
const report = []

for (const [n, title] of CHS) {
  const P = `第${n}章`
  phase('写')
  const prior = priorOf(n)
  const priorTxt = n > 1 ? `已定之前文（近三章逐字读完，更前者读〔部·七〕章录；本章须无缝接上其文气、细节、物件之状与章末之钩）：${prior}。` : '本章为全书第一章，无前文。'
  // 一、写前之图
  await agent(`${BASE_FULL}\n${priorTxt}\n你是剧情之脑。照上「必读」把书脑读透，再写第${n}章「${title}」之写前之图，写入 ${MAP(n)}，含：一、全书总线一段（本章在全书、本卷、本单元中之位与用）；二、前情之状（前章末每一在场之人身在何处、知道什么、不知道什么，每一物件之状，读者已知与未知）；三、本章必写（照细案逐场列：场、人、事、揭示、情；章末之钩原意）；四、本章所埋、所兑之伏（标号）；五、後文之依赖（之後诸章——尤其下一章与本单元末、本卷末——要用到本章哪些细节、哪些话、哪些物件，须如何留）；六、断层之险（逐条，各给守法）；七、前文之呼应：凡本章须呼应、回扣、或⛔与之矛盾之前文细节（话、物、伤、约、称呼、天气、时辰……），逐条引原句并注出处（第几章、哪一段；用 Grep 查 ${R}/九鼎镇气/正文/），写手照原句写、一字不走样；八、细案够好否：以中国第一之尺审之，不够好则给修缮之议（须全书仍闭环、不伤後文之依赖）并照议写进「三」；够好则写「够好、照写」。${NOEDIT}回报：图已写，修缮了几处。`, {label: `${P}·写前之图`, phase: '写', ...M})
  // 二、熟读之验
  for (let v = 1; v <= 2; v++) {
    const vr = await agent(`${BASE_FULL}\n${priorTxt}\n你是熟读之验（独立于画图之人）。先照「必读」自己把书脑读透，再逐条核第${n}章写前之图 ${MAP(n)}：前情之状有无错、本章必写有无漏场或与细案不合、埋兑之伏标号对否、後文之依赖有无漏（逐查之後诸章细案与全书大纲里用到本章之处）、断层之险有无漏、前文之呼应有无漏或引错原句（Grep 正文核之）、修缮之议是否伤全书闭环。凡错漏，直接改入此图并在图末「验记」一节记之。${NOEDIT}`, {label: `${P}·熟读之验${v}`, phase: '写', schema: {type:'object',properties:{fixed:{type:'number'},notes:{type:'string'}},required:['fixed','notes']}, ...M})
    log(`${P} 熟读之验${v}：改 ${vr ? vr.fixed : '?'} 处`)
    if (!vr || vr.fixed === 0) break
  }
  // 三、三版
  await parallel(VER.map(([k, how]) => () => agent(`${BASE}\n本章写前之图：${MAP(n)}（逐字读，照其「三」写，守其「五」「六」）。${priorTxt}\n你是写手${k}（写手之格：你是全中国最顶尖之小说家之一，文笔绝好、功底极深，此章须是你一生最好的一章；⛔将就、⛔套话、⛔网文腔。），侧重：${how}。只写第${n}章「${title}」全文（字数约照细案），写入 ${cand(n, k)}（首行「# 第${n}章 ${title}」，次行页头照〔时·页头写法〕）。写毕对照写前之图与前文通读、自改到满意。${NOEDIT}回报：字数与一句自评。`, {label: `${P}·写${k}`, phase: '写', ...M})))
  // 四、三家读者盲读
  const lab = ['A', 'B', 'C']
  const reads = await parallel(TYPES.map((t, i) => () => {
    const order = [['甲','乙','丙'],['乙','丙','甲'],['丙','甲','乙']][i % 3]
    const ctx = n > 1 ? `先读这本书已定的前文（当作你已读过的部分）：${prior}${n > 4 ? `（更前之事见 ${B} 〔部·七〕章录）` : ''}。然后` : ''
    return agent(`你是一位读者：${t}。${ctx}下面三份是这本书第${n}章的三个版本（去名），各读一遍（用 Read）：\n${order.map((k, j) => `〈${lab[j]}〉 ${cand(n, k)}`).join('\n')}\n逐版给：第一次犹豫之处（哪一段，没有填「无」）、会弃书之处（没有填「无」）、最抓你之处、最弱之处、读完想不想立刻读下一章；再排序（A/B/C）并说由。只读不改。`, {label: `${P}·读${i + 1}`, phase: '写', schema: RS, ...RM(i)}).then(r => r && {...r, map: Object.fromEntries(lab.map((l, j) => [l, order[j]]))})
  }))
  const ok = reads.filter(Boolean)
  const score = {甲: 0, 乙: 0, 丙: 0}
  ok.forEach(r => r.rank.forEach((l, j) => { const k = r.map[l]; if (k) score[k] += 2 - j }))
  const win = Object.entries(score).sort((a, b) => b[1] - a[1])[0][0]
  log(`${P} 读：${JSON.stringify(score)}；胜 ${win}`)
  const notes = ok.map(r => ({rank: r.rank.map(l => r.map[l]), why: r.why, per: r.per.map(p => ({...p, ver: r.map[p.ver] || p.ver}))}))
  // 五、合稿
  // 五、合稿＝采菁＋主笔一手成文（作者 1208：好东西一条不丢，全章一人之声）
  await agent(`${BASE}\n本章写前之图：${MAP(n)}。${priorTxt}\n十位读者盲读了第${n}章三版（甲 ${cand(n, '甲')}、乙 ${cand(n, '乙')}、丙 ${cand(n, '丙')}），得分 ${JSON.stringify(score)}，胜者 ${win}。读者之评（已还原版名）：\n${JSON.stringify(notes)}\n你是采菁之人（只采不写正文）。读全三版与读者之评，写「采菁单」入 ${HARV(n)}：一、骨：以 ${win} 之结构为骨（他版某段结构更强则注明换骨之处与由）；二、菁：逐条列三版中一切好东西——剧情之妙、细节、意象、对白之神、动作、揭示之法、钩——各注出自何版何段、为何好、放进骨之何处；读者点名者必收，未点名而确强者亦收；⛔因文风与胜者不同而弃；三、病：读者犹豫、想弃、最弱之处，各给治法；四、声：本章当用之声口——${n === 1 ? '第一章：取三版中最好之叙述声口为全书之声，写明其要（句长、节奏、用词、土话之度、「我」之语气）' : '照〔写·声口定本〕与前文定稿之声'}。${NOEDIT}回报：采了几条菁、几处病。`, {label: `${P}·采菁`, phase: '写', ...M})
  await agent(`${BASE}\n本章写前之图：${MAP(n)}；采菁单：${HARV(n)}；三版：甲 ${cand(n, '甲')}、乙 ${cand(n, '乙')}、丙 ${cand(n, '丙')}。${priorTxt}\n${ZHUBI}照采菁单之骨，把单上每一条菁都化进来、每一处病都治掉，用你一个人的声口从头到尾重写整章：⛔把他版之句拼接粘贴；菁之「意」要全，「句」要化成同一口吻（绝妙之原句可留，但须读来与上下文是同一人所写）。声口照采菁单「四」${n > 1 ? '与〔写·声口定本〕、前文定稿——读来须与前几章是同一个作家' : ''}。写入定稿 ${FIN(n)}（首行「# 第${n}章 ${title}」、次行页头）。写毕从头默读一遍，凡有接缝、换了口气之处再化，至通篇一手。⛔破写前之图之骨与书脑之实，与前文无缝、给後文留足其依赖。${NOEDIT}回报：化入几条菁、治几处病、字数。`, {label: `${P}·主笔`, phase: '写', ...M})
  // 六、复核→修→复核至无致命无重
  const LENS = [
    ['逻辑与连贯', `与书脑之实、写前之图（${MAP(n)}）、前文逐条对：日期、页头、谁何时知道什么、物件之状、律、人物声口与年岁；细案之场是否俱在；伏笔是否埋下；有无前後自相矛盾、剧情断层；之後诸章之依赖是否留足`],
    ['留人与钩', '以最挑剔读者之眼：首屏是否抓人、章末之钩是否硬、有无拖、有无说教灌设定、有无读者会犹豫之处、读完是否非读下一章不可；文字是否干净有力；声口是否合〔写·声口定本〕'],
    ['文风统一', `本章是否通篇一人所写（有无接缝、口气忽变、句式突换、用词与土话之度不一）；与前文定稿${prior ? '（' + prior + '）' : ''}及〔写·声口定本〕是否同一个作家；逐处指出接缝并给化法（化法⛔删好东西，只改其声）`],
  ]
  const issues = (await parallel(LENS.map(([nm, z]) => () => agent(`${nm === '逻辑与连贯' ? BASE_FULL + '\n（你是独立之第二道保险：⛔以写前之图为准，直以书脑与前文核正文；图若有错，一并报之。）' : BASE}\n你是复核·${nm}。读${prior ? '前文 ' + prior + ' 与' : ''}定稿 ${FIN(n)}。查：${z}。只读不改，逐条报；没有就不硬凑。`, {label: `${P}·核${nm}`, phase: '写', schema: CS, ...M})))).filter(Boolean).flatMap(c => c.issues)
  const fin = await agent(`${BASE}\n二位复核报第${n}章：${JSON.stringify(issues)}\n逐条裁：真病即改入 ${FIN(n)}，伪病驳之书由。改完通读一遍。${NOEDIT}回报：改了几条、驳了几条、最终字数。`, {label: `${P}·修定`, phase: '写', ...M})
  const recheck = []
  for (let rr = 1; rr <= 2; rr++) {
    const c2 = (await parallel(LENS.map(([nm]) => () => agent(`${BASE}\n你是复核·${nm}（修後复核，独立）。读${prior ? '前文 ' + prior + ' 与' : ''}定稿 ${FIN(n)}、写前之图 ${MAP(n)}。只报致命与重者（含修改新引入之病）；没有就空。只读不改。`, {label: `${P}·复核${rr}·${nm}`, phase: '写', schema: CS, ...M})))).filter(Boolean).flatMap(c => c.issues).filter(x => x.severity !== '轻')
    recheck.push(c2.length)
    if (!c2.length) break
    await agent(`${BASE}\n修後复核报第${n}章致命/重者：${JSON.stringify(c2)}\n逐条裁：真病即改入 ${FIN(n)}，伪病驳之书由。改完通读。${NOEDIT}`, {label: `${P}·再修${rr}`, phase: '写', ...M})
  }
  // 七、不退之闸：定稿须胜读者原选之稿
  const gate = []
  for (let g = 1; g <= 2; g++) {
    const gv = (await parallel([0, 1, 2, 3, 4, 5].map(i => () => {
      const finFirst = i % 2 === 0
      const [x, y] = finFirst ? [FIN(n), cand(n, win)] : [cand(n, win), FIN(n)]
      return agent(`你是一位读者：${TYPES[(i * 3 + g) % TYPES.length]}。${n > 1 ? '先读此书已定之前文：' + prior + '。' : ''}下面是此书第${n}章的两个版本，各读一遍：〈X〉 ${x}　〈Y〉 ${y}。哪一版让你更想一直读下去？选 X 或 Y，说由。只读不改。`, {label: `${P}·不退${g}·${i + 1}`, phase: '写', schema: GS, ...RM(i)}).then(r => r && (r.pick === (finFirst ? 'X' : 'Y') ? 'fin' : 'raw'))
    }))).filter(Boolean)
    const finWins = gv.filter(v => v === 'fin').length
    gate.push(`${finWins}/${gv.length}`)
    log(`${P} 不退之闸${g}：定稿胜 ${finWins}/${gv.length}`)
    if (finWins * 2 > gv.length || g === 2) break
    await agent(`${BASE}\n本章写前之图：${MAP(n)}。${priorTxt}\n${ZHUBI}\n不退之闸未过：盲读者更多选读者原选之稿 ${cand(n, win)}，而不选定稿 ${FIN(n)}。查其根：若因接缝、化得不顺、口气不一，⛔弃菁——由你（主笔）照采菁单 ${HARV(n)} 再化一遍，使通篇一手；唯某条菁确伤读感方弃之。保留诸复核所治之真病之治，写入 ${FIN(n)}。通读自改。${NOEDIT}`, {label: `${P}·主笔再化`, phase: '写', ...M})
  }
  // 八、更新书脑
  const sync = await agent(`${BASE_FULL}\n${SYNC(n)}`, {label: `${P}·更新书脑`, phase: '写', ...M})
  report.push({ch: n, score, win, issues: issues.length, recheck, gate, fin, sync})

  // 九、每满十章大审
  if (n % 10 === 0) {
    phase('大审')
    const unit = []
    for (let m = n - 9; m <= n; m++) unit.push(FIN(m))
    const all = unit.join('、')
    const AUD = [
      ['剧情质量', '与中国最顶尖之悬疑小说相比：情节之新、之险、之奇，揭示之力，每章是否都有非读不可之物；哪里平、哪里套路、哪里可更好'],
      ['逻辑闭环', '因果、动机、谁何时知道什么、日期与页头、伏笔之埋与兑（对〔部·八〕）、律之自洽；逐条与书脑相对'],
      ['连贯与断层', '十章之间、与前诸单元、与〔部·五〕全书大纲及後续诸卷之依赖：有无脱节、断层、前後不一'],
      ['人物', '每一人物之动机、声口、成长是否立得住、是否前後一致、是否动人'],
      ['文字与节奏', '句子干净有力否、有无拖沓与说教、节奏张弛、钩之硬度'],
    ['文风统一', '十章（与前诸单元）读来是否通篇一个作家所写：逐章之声口、句式、用词、土话之度、「我」之语气有无漂移，有无缝合之感；逐处指出并给化法（只改其声，⛔删好东西）'],
    ]
    const audit = []
    for (let ar = 1; ar <= 3; ar++) {
      const found = (await parallel(AUD.map(([nm, z]) => () => agent(`${BASE_FULL}\n你是大审·${nm}（第${ar}轮，最严）。通读第${n - 9}—${n}章定稿（${all}）与书脑相关部。查：${z}。只报真病，各标致命／重／轻，给治法；没有就空。只读不改。`, {label: `大审${ar}·${nm}`, phase: '大审', schema: CS, ...M})))).filter(Boolean).flatMap(c => c.issues)
      const hard = found.filter(x => x.severity !== '轻')
      audit.push({round: ar, all: found.length, hard: hard.length})
      log(`大审${ar}：病 ${found.length}，致命/重 ${hard.length}`)
      if (!hard.length && ar > 1) break
      if (!found.length) break
      await agent(`${BASE}\n大审第${ar}轮报（第${n - 9}—${n}章）：${JSON.stringify(found)}\n逐条裁：真病即改入相应定稿（${all}），伪病驳之书由；跨章之改保十章无缝、与书脑一字不差、不伤後文之依赖；轻者择其确有增益者改。${NOEDIT}回报：改了何处。`, {label: `大审${ar}·治`, phase: '大审', ...M})
      if (!hard.length) break
    }
    const rounds = []
    for (let round = 1; round <= 3; round++) {
      const rs = (await parallel(TYPES.map((t, i) => () => agent(`你是一位读者：${t}。${n > 10 ? `此书前情见 ${B} 〔部·七〕章录（当作你已读过）。` : ''}把这十章当一本书连读（用 Read）：${all}。给：第一次犹豫之处（章与哪一段，没有填「无」）、会弃书之处（没有填「无」）、最抓你之处、最弱之处、读完想不想读下一章、十分制打分（十分＝与你读过的中国最好的悬疑小说同级或更好）；这十章读来是否像同一个作家写的（是，或指出哪里不像）。只读不改。`, {label: `连读${round}·${i + 1}`, phase: '大审', schema: US, ...RM(i)})))).filter(Boolean)
      const hes = rs.filter(r => (r.first_hesitate && r.first_hesitate.trim() !== '无') || (r.drop_at && r.drop_at.trim() !== '无') || !r.want_next || !/^是/.test((r.one_hand || '').trim()))
      const avg = rs.reduce((s, r) => s + r.score10, 0) / (rs.length || 1)
      log(`连读${round}：${rs.length}人，犹豫/弃/不追 ${hes.length}，均分 ${avg.toFixed(1)}`)
      rounds.push({round, n: rs.length, hesitators: hes.length, avg})
      if (!hes.length || round === 3) break
      await agent(`${BASE}\n十位读者连读第${n - 9}—${n}章之报：${JSON.stringify(rs)}\n${ZHUBI}你今回改：凡读者犹豫、想弃、不想追、读来不像一人所写之处，查其根，改到不犹豫；最强处保住；跨章之改保无缝、与书脑一字不差、不伤後文之依赖。改入原文件。${NOEDIT}回报：改了何处、为何。`, {label: `连读${round}·回改`, phase: '大审', ...M})
    }
    const resync = await agent(`${BASE_FULL}\n第${n - 9}—${n}章经大审与连读回改。逐章对照定稿与书脑〔部·七〕已录之章录，凡回改所致之出入，同步书脑（章录表与详节、〔部·八〕伏笔、细案与知情之时序、〔写·声口定本〕，并连查後诸章细案、录〔部·九〕）；再於〔部·七〕立（已有则替换）「第${n - 9}—${n}章 单元录 〔录·单元·${n / 10}〕」一节：把这十章浓缩为一节（事之主线、诸人之状与知情之变、所埋未兑之伏、单元末之钩），使後席读此一节即知这十章、⛔再读其章录。只用 Edit 小块改。回报：同步了何处。`, {label: '大审·同步书脑', phase: '大审', ...M})
    report.push({unit: `${n - 9}-${n}`, audit, rounds, resync})
  }
  // 十、卷末通卷文风校：整卷读来须是一个作家
  if (((args && args.volEnds) || [30]).includes(n)) {
    phase('大审')
    const vs = (args && args.volStart) || (n - 29)
    const vol = []
    for (let m = vs; m <= n; m++) vol.push(FIN(m))
    for (let vr = 1; vr <= 2; vr++) {
      const st = (await parallel([0, 1, 2].map(i => () => agent(`${BASE_FULL}\n你是通卷文风之校（第${vr}轮·${['前段', '中段', '後段'][i]}为重，但须通读全卷以比）。通读第${vs}—${n}章（${vol.join('、')}）与〔写·声口定本〕。查：全卷读来是否一个作家从头写到尾——声口、句式、用词、土话之度、「我」之语气、意象之写法，逐章有无漂移、有无某章像换了人。逐处指出（章、段）并给化法（只改其声，⛔删好东西）。没有就空。只读不改。`, {label: `通卷文风${vr}·${i + 1}`, phase: '大审', schema: CS, ...RM(i)})))).filter(Boolean).flatMap(c => c.issues)
      log(`通卷文风${vr}：${st.length} 处`)
      if (!st.length) break
      await agent(`${BASE}\n通卷文风之校报（第${vs}—${n}章）：${JSON.stringify(st)}\n${ZHUBI}逐处化其声使全卷一手，⛔删好东西、⛔改剧情。改入原文件。${NOEDIT}回报：化了何处。`, {label: `通卷文风${vr}·化`, phase: '大审', ...M})
    }
    await agent(`${BASE}\n第${vs}—${n}章经通卷文风之化。更新〔写·声口定本〕使之与全卷定稿相合；正文若有剧情之动则同步章录；再於〔部·七〕立（已有则替换）「第${vs}—${n}章 卷录 〔录·卷·${(args && args.vol) || Math.ceil(n / 30)}〕」一节：把全卷浓缩为一节（主线、诸人之终状与知情、所埋未兑之伏、卷末之钩），使後卷之席读此一节即知全卷。只用 Edit 小块改。`, {label: '通卷·同步书脑', phase: '大审', ...M})
  }
}
return { report }

export const meta = {
  name: 'write-chapters',
  description: '《九鼎镇气》唯一写章之法（作者 1208 令·严格执行）：前验与跑锁→写前之图→熟读之验→三版→三家读者盲读→采菁→主笔→菁之核→复核至无重→不退之闸→更新书脑→录之验→过法录（逐步）；开卷连读；单元大审；卷末通卷文风校',
  whenToUse: '写正文任一段章节。args：{run:"跑号", chs:[[章号,"章名"],...], prev:[[已定之章号,"章名"],...], from?:"图|验|写|读|核|闸|脑"(首章续跑；读之後须同跑号，核起须 win), win?:"甲|乙|丙", only?:"开卷|大审|通卷", at?:章号(only 时)}',
  phases: [{ title: '前验' }, { title: '写' }, { title: '开卷连读' }, { title: '大审' }, { title: '通卷' }],
}
// 唯一写章之法（第三版·1208）。改此法只许更好，且须於常令录其新 sha256（全测钉之）。各步之由见 设定/00_作者常令_不停之律.md 1208 诸条。
// 原则：凡改必验；凡席失败必重派其席、再败即止（⛔当作已过）；致命之病⛔入书脑；好东西（菁）⛔无由而弃；每步落过法录，断即可续。

// ———— 定数 ————
const R = '/home/user/ojedmksaemckdsokjmenjncdklerfml'
const B = `${R}/九鼎镇气/书脑.md`
const TX = `${R}/九鼎镇气/正文`
const LAW = `${R}/九鼎镇气/写章之法.js`
const M = {model: 'fable', effort: 'high'}                       // 写与主笔：作者定 fable 5.2 high
const MO = {model: 'opus', effort: 'high'}                       // 独立之核：与写手异模
const MH = {model: 'haiku', effort: 'low'}                       // 机械之活：落录、查档
const RM = i => ({model: ['fable', 'opus', 'sonnet'][i % 3], effort: 'high'})
const VOLS = [[1, 1, 30], [2, 31, 58], [3, 59, 94], [4, 95, 124], [5, 125, 136], [6, 137, 162], [7, 163, 194], [8, 195, 224], [9, 225, 256], [10, 257, 288]]  // 照书脑〔卷〕之章段
const LAST = 288
const volOf = n => VOLS.find(([, a, b]) => n >= a && n <= b)
const unitEnd = n => n % 10 === 0 || n === LAST                  // 照〔纲·二十九单元〕
const unitStartOf = n => n >= 281 ? 281 : Math.floor((n - 1) / 10) * 10 + 1
const volsEndingIn = n => VOLS.filter(([, , b]) => b >= unitStartOf(n) && b <= n)   // 卷末所在单元之大审後方跑通卷
const SEQ = ['图', '验', '写', '读', '核', '闸', '脑']

// ———— 参数之校 ————
const A = args || {}
const RUN = String(A.run || '').trim()
if (!RUN || /[\/\s]/.test(RUN)) throw new Error('args.run（跑号）必给，⛔含斜杠空白')
const TITLE = {}
;(A.prev || []).forEach(([n, t]) => { TITLE[Number(n)] = String(t) })
const ONLY = A.only || ''
if (ONLY && !['开卷', '大审', '通卷'].includes(ONLY)) throw new Error('args.only 只许 开卷|大审|通卷')
let CHS
if (ONLY) {
  const at = Number(A.at)
  if (!TITLE[at]) throw new Error('only 须给 at（已定之章号，须在 prev）')
  CHS = [[at, TITLE[at]]]
} else {
  CHS = (A.chs || []).map(([n, t]) => [Number(n), String(t)])
  if (!CHS.length) throw new Error('args.chs 空')
  CHS.forEach(([n, t], i) => {
    if (!Number.isInteger(n) || n < 1 || n > LAST || (i && n !== CHS[i - 1][0] + 1)) throw new Error(`args.chs 须连号整数：${JSON.stringify(A.chs)}`)
    if (TITLE[n]) throw new Error(`第${n}章已在 prev——chs 与 prev ⛔重号`)
    TITLE[n] = t
  })
}
const n0 = CHS[0][0]
const needFrom = Math.min(volOf(n0)[1], unitStartOf(n0), volOf(unitStartOf(n0))[1], Math.max(1, n0 - 3))
for (let m = needFrom; m < n0; m++) if (!TITLE[m]) throw new Error(`args.prev 须含第${needFrom}—${n0 - 1}章（本卷、本单元、近三章；缺第${m}章）`)
if (n0 > 3) for (let m = 1; m <= 3; m++) if (!TITLE[m]) throw new Error(`args.prev 须含开卷三章（声之锚；缺第${m}章）`)
const FROM = ONLY ? '' : (A.from || '')
if (FROM && !SEQ.includes(FROM)) throw new Error('args.from 只许 ' + SEQ.join('|'))
const WIN0 = A.win || ''
if (SEQ.indexOf(FROM) >= SEQ.indexOf('核') && !['甲', '乙', '丙'].includes(WIN0)) throw new Error('from 核/闸/脑 须给 win（原读者所选之版）')
let ANCHORED = n0 > 3

// ———— 路径 ————
const p3 = n => String(n).padStart(3, '0')
const FIN = n => `${TX}/第${p3(n)}章_${TITLE[n]}.md`
const MAP = n => `${TX}/_脑/第${p3(n)}章_写前之图.md`
const BRIEF = n => `${TX}/_脑/第${p3(n)}章_执笔摘要.md`
const HARV = n => `${TX}/_脑/第${p3(n)}章_采菁单.md`
const LOGF = n => `${TX}/_脑/第${p3(n)}章_过法录.json`
const LOCK = `${TX}/_脑/跑锁.json`
const cand = (n, k) => `${TX}/_候/${RUN}/${k}/第${p3(n)}章.md`
const ALT = n => `${TX}/_候/${RUN}/定/第${p3(n)}章_原胜修本.md`
const BSNAP = n => `${TX}/_候/${RUN}/书脑_图时_第${p3(n)}章.md`
const SNAP = tag => `${TX}/_候/${RUN}/审前_${tag}/`
const GREP = `Grep 定稿正文（只搜 ${TX}/第*章_*.md，⛔搜 _候、_脑）`
const priorOf = n => { const a = []; for (let m = Math.max(1, n - 3); m < n; m++) a.push(FIN(m)); return a.join('、') }
const anchors = () => [1, 2, 3].filter(m => TITLE[m]).map(FIN).join('、')
const bn = f => f.split('/').pop()

// ———— 共通之料 ————
const BRAIN = `书脑＝唯一书脑 ${B}（Read 分页、Grep 〔标〕定位）。部目：〔总·览〕；〔总·导读〕（白话之全书一图：书在讲什么、十卷、长生与九鼎之喻、诸人之线、此刻读者所知与所悬、伏笔悬念按线拆解、不跑题之锚）；〔部·一〕世界与规律；〔部·二〕人物；〔部·三〕时间地点物件；〔部·四〕前史；〔部·五〕全书大纲；〔部·六〕各卷剧情（首立〔写·声口定本〕；逐章细案〔章·NNN〕）；〔部·七〕章录（含单元录〔录·单元·N〕、卷录〔录·卷·N〕）；〔部·八〕联系账（伏笔埋兑）；〔部·九〕所改与待定（含〔改·待裁〕）。`
const ord = () => `作者令（1208）：写每一章前必对之前已发生之事、本章要写之事、之後要发生之事俱有绝对之了解；严格照已编好之剧情写，⛔乱想、⛔脱节、⛔剧情断层；唯剧情不够好方修缮（修缮须全书仍闭环、入修缮清单）。全书一个作家之声：照〔写·声口定本〕${ANCHORED ? `，并以开卷三章（${anchors()}）为声之锚` : ''}。好东西（采菁单所列之菁）⛔无由而删；凡改须保写前之图「四」所埋之伏与「五」後文之依赖。写书无任何限制：照细案把故事写到最好看——首屏即抓人、章末钩硬、情压在怪事底下、句子干净有力、对话有声口、不说教不灌设定。逻辑与书脑一字不差。质量之尺绝对苛刻。⛔git commit/push。`
const BASE_FULL = () => `你在写中文长篇悬疑小说《九鼎镇气》（目标：中国第一、最好看的小说）。${BRAIN}\n${ord()}\n必读（逐字）：〔总·览〕；〔总·导读〕；〔部·五〕之全书之拍、本卷与前後各一卷之纲（余卷 Grep 按需）；〔部·六〕本卷之卷之书、该卷写法、本卷全部逐章细案、〔写·声口定本〕；〔部·七〕前情分层：前诸卷之卷录、本卷前诸单元之单元录、本单元已写诸章之章录（无单元录、卷录者读其章录）；〔部·九〕〔改·待裁〕；〔部·二〕本章在场诸人之条与知情之时序；〔部·三〕本章所涉之时地物；〔部·一〕所涉之律；〔部·八〕相关之伏；近三章正文全文；前文原句须核时 ${GREP}。读毕须回报所读诸节之标（读证）。`
const BASE = () => `你在写中文长篇悬疑小说《九鼎镇气》（目标：中国第一、最好看的小说）。${BRAIN}\n${ord()}\n必读（逐字）：〔总·览〕；〔总·导读〕；〔部·五〕之全书之拍；〔部·六〕〔写·声口定本〕、本卷之卷之书与写法、本章与前後各二章之细案；本章之执笔摘要与写前之图（剧情之脑已通读书脑而成：前情之状、本章必写、修缮清单、前文之呼应原句、後文之依赖、断层之险俱在其中，以之为准）；近三章正文全文；〔部·二〕本章在场诸人之条。`
const NOEDIT = '⛔动 书脑.md。'
const ZHUBI = '你是本书之主笔，全书唯一之手——全中国最顶尖、最高标准之小说家：文笔绝好、功底极深；能把悬疑写得让人一页也放不下，能把人情写得戳到心里，能把多方之好融成浑然一体、剧情最好看之一部书。你之尺：每一句都配得上中国第一之小说——语言干净准确、有画面有质感；节奏张弛如呼吸；对白一开口即知是谁；细节真到可触；悬念一环扣一环；情压在事底下、不说破；⛔将就、⛔套话、⛔网文腔。你写出的每一章，都须是你一生最好的一章。'
const WGE = '（写手之格：你是全中国最顶尖之小说家之一，文笔绝好、功底极深，此章须是你一生最好的一章；⛔将就、⛔套话、⛔网文腔。）'
const VER = [
  ['甲', '节奏最紧：每一段都往前推，删尽可删之句，钩最硬'],
  ['乙', '情最深：人物之痛与怪事同频，细节最能戳人，但不拖'],
  ['丙', '紧与情兼得：画面感最强，读者最易代入「我」'],
]
const TYPES = ['地铁上刷手机、三章不上头就弃的年轻读者', '读过上百本盗墓悬疑的老书虫，最烦套路', '爱看人情与家族秘密的女性读者', '历史爱好者，较真细节', '只看爽点和悬念的快餐读者', '文学青年，挑文字', '中年男读者，爱看硬派', '第一次看这类书的新读者', '网文编辑，判留存', '最挑剔的毒舌书评人']
const CS = {type:'object',properties:{issues:{type:'array',items:{type:'object',properties:{where:{type:'string'},problem:{type:'string'},severity:{type:'string',enum:['致命','重','轻']},fix:{type:'string'}},required:['where','problem','severity','fix']}}},required:['issues']}
const FX = {type:'object',properties:{fixed:{type:'number'},rejected:{type:'array',items:{type:'object',properties:{problem:{type:'string'},reason:{type:'string'}},required:['problem','reason']}},dropped_jing:{type:'array',items:{type:'string'}}},required:['fixed','rejected','dropped_jing']}
const GS = {type:'object',properties:{pick:{type:'string',enum:['X','Y']},why:{type:'string'},logic_flaw:{type:'string'}},required:['pick','why','logic_flaw']}
const US = {type:'object',properties:{hesitated:{type:'boolean'},hesitate_where:{type:'string'},would_drop:{type:'boolean'},best:{type:'string'},worst:{type:'string'},want_next:{type:'boolean'},score10:{type:'number'},one_hand:{type:'boolean'},one_hand_note:{type:'string'}},required:['hesitated','hesitate_where','would_drop','best','worst','want_next','score10','one_hand','one_hand_note']}
const READ = {type:'object',properties:{read:{type:'array',items:{type:'string'}},fixed:{type:'number'},notes:{type:'string'}},required:['read','fixed','notes']}
const LIST = {type:'object',properties:{items:{type:'array',items:{type:'string'}},notes:{type:'string'}},required:['items','notes']}
const NUMS = {type:'object',properties:{changed:{type:'array',items:{type:'number'}},notes:{type:'string'}},required:['changed','notes']}

// ———— 守：席败重派其席、再败即止；众席须过半 ————
const ok = r => r !== null && r !== undefined && !(typeof r === 'string' && !r.trim())
async function must(label, prompt, opts) {
  for (let t = 1; t <= 2; t++) {
    const r = await agent(prompt, {...opts, label: t === 1 ? label : `${label}·重派`})
    if (ok(r)) return r
  }
  throw new Error(`「${label}」两派俱败——流程止（⛔当作已过）。续跑：照总章 §三 凭过法录定 from。`)
}
async function panel(label, mk, count, min) {
  const out = await parallel(Array.from({length: count}, (_, i) => () => mk(i, 1)))
  const bad = out.map((r, i) => ok(r) ? -1 : i).filter(i => i >= 0)
  if (bad.length) {
    const redo = await parallel(bad.map(i => () => mk(i, 2)))   // 只重派失败之席（同镜、同类、同模）
    bad.forEach((i, j) => { out[i] = redo[j] })
  }
  const rs = out.filter(ok)
  if (rs.length < min) throw new Error(`「${label}」有效席 ${rs.length} 不足 ${min}——⛔当作无病，流程止`)
  return rs
}
const writeRec = async (rec, label) => must(label, `用 Write 把下列 JSON 原样写入 ${LOGF(rec.ch)}（覆盖；不改一字），写毕 Read 回核对一致：\n${JSON.stringify(rec)}\n回报：已写。`, {phase: '写', ...MH})

// ———— 复核之镜与「凡改必验」之环 ————
const lensesFor = (n, prior, withJing) => {
  const L = [
    ['逻辑与连贯', `与书脑之实、前文逐条对：日期、页头、谁何时知道什么、物件之状、律、人物声口与年岁；细案之场是否俱在；伏笔是否埋下；有无前後自相矛盾、剧情断层；後文之依赖是否留足。写前之图「修缮清单」内之偏离只审其是否闭环，⛔报为与细案不符`, true],
    ['留人与钩', '以最挑剔读者之眼：首屏是否抓人、章末是否留引（引须从剧情与人物自然长出：未解之问、悬而未决之择、未落之心、余味之象皆可；⛔假悬念、⛔为钩硬造险）、有无拖、有无说教灌设定、有无读者会犹豫之处、读完是否非读下一章不可；文字是否干净有力', false],
    ['文风统一', `本章是否通篇一人所写（有无接缝、口气忽变、句式突换、用词与土话之度不一）；与〔写·声口定本〕${ANCHORED ? '及开卷三章（' + anchors() + '）' : ''}、前文（${prior || '无'}）是否同一个作家；逐处指出并给化法（只改其声，⛔删菁）`, false],
  ]
  if (withJing) L.push(['菁之守', `对照采菁单 ${HARV(n)}：每一条菁是否仍在正文、未被删弱（尤其「必留」者）；被删弱而无正当之由者报「重」，给补法`, false])
  return L
}
async function checkLoop(P, n, prior, file, maxFix, post) {
  const tgt = file || FIN(n)
  const hist = []
  let first = null, rejected = []
  for (let r = 0; ; r++) {
    const L = lensesFor(n, prior, post || r > 0)
    const found = (await panel(`${P}·核${r}`, (i, t) => {
      const [nm, z, full] = L[i]
      const base = full ? BASE_FULL() + '\n（你是独立之第二道保险：⛔以写前之图为准，直以书脑与前文核正文；图若有错一并报之。）' : BASE()
      return agent(`${base}\n你是复核·${nm}${r ? '（修後复核，独立；含修改新引入之病）' : ''}。读${prior ? '前文 ' + prior + ' 与' : ''}正文 ${tgt}、写前之图 ${MAP(n)}。查：${z}。${rejected.length ? `上回修者所驳之条与其由：${JSON.stringify(rejected)}——驳得对则⛔再报；驳得不对可再报，须说明何以不对。` : ''}只读不改，逐条报；没有就空，⛔硬凑。`, {label: `${P}·核${r}·${nm}${t > 1 ? '·补' : ''}`, phase: '写', schema: CS, ...(full ? MO : M)})
    }, L.length, L.length)).flatMap(c => c.issues)
    const fatal = found.filter(x => x.severity === '致命'), hard = found.filter(x => x.severity !== '轻')
    if (r === 0) first = found.length
    hist.push({round: r, all: found.length, hard: hard.length, fatal: fatal.length})
    log(`${P} 核${r}：病 ${found.length}，致命/重 ${hard.length}`)
    const todo = r === 0 ? found : hard
    if (!todo.length) return {first, hist, status: '过'}
    if (r >= maxFix) {
      if (fatal.length) throw new Error(`${P} 修 ${maxFix} 回仍有致命之病（${JSON.stringify(fatal).slice(0, 400)}）——致命之病⛔入书脑，流程止，待主坐裁`)
      return {first, hist, status: '未过（余重病，已录过法录）', residual: hard}
    }
    const fx = await must(`${P}·修${r + 1}`, `${BASE()}\n${ZHUBI}\n复核报（第${r}回）：${JSON.stringify(todo)}\n逐条裁：真病即改入 ${tgt}，伪病驳之书由（入 rejected）。改时读采菁单 ${HARV(n)}：⛔删其所列之菁——不得不删者列其编号於 dropped_jing 并书由；⛔破写前之图「四」「五」。改完通读。${NOEDIT}回报：fixed、rejected、dropped_jing。`, {phase: '写', schema: FX, ...M})
    rejected = fx.rejected
  }
}

// ———— 前验与跑锁 ————
async function preflight() {
  phase('前验')
  const need = []
  for (let m = needFrom; m < n0; m++) need.push(m)
  if (n0 > 3) need.push(1, 2, 3)
  const r = await must('前验', `你是前验（只查不改，但须写锁）。用 Bash 与 Read：①查 ${LOCK}：若在且其 run 不是「${RUN}」而 status 不是「终」，回报 items=["锁:"+其 run]；②逐一查下列已定之章之定稿档在否、且其章名与书脑 ${B} 中〔章·NNN〕之题一致：${[...new Set(need)].map(m => `第${m}章「${TITLE[m]}」→ ${FIN(m)}`).join('；') || '（无）'}；不在或不合者回报 items=["缺:第N章 …"]；③${ONLY ? '' : `本跑诸章：${CHS.map(([n, t]) => `第${n}章「${t}」`).join('、')}，核其章名与〔章·NNN〕一致，不合者 items=["名:…"]；`}④算 sha256：Bash sha256sum ${LAW}，记於 notes（只写 64 位之值）；⑤若无锁之阻，用 Write 写 ${LOCK} 为 {"run":"${RUN}","status":"跑","chs":${JSON.stringify(CHS.map(c => c[0]))}}。回报 items（无阻则空）与 notes。`, {phase: '前验', schema: LIST, ...MH})
  if (r.items.length) throw new Error('前验不过：' + r.items.join('；'))
  const m = String(r.notes).match(/[0-9a-f]{64}/)   // 席或多书他字：取其 64 位之值
  return m ? m[0] : ''
}

// ———— 一章 ————
async function writeChapter(n, title, lawSha) {
  const P = `第${n}章`
  phase('写')
  const prior = priorOf(n)
  const priorTxt = n > 1 ? `已定之前文（近三章逐字读完；更前者读书脑分层前情）：${prior}。本章须无缝接上其文气、细节、物件之状与章末之钩。` : '本章为全书第一章，无前文。'
  const fromIdx = n === n0 && FROM ? SEQ.indexOf(FROM) : 0
  const skip = s => SEQ.indexOf(s) < fromIdx
  const rec = {ch: n, title, run: RUN, law_sha256: lawSha, from: fromIdx ? FROM : '', status: '跑中', steps: []}
  const step = async (s, v) => { rec.steps.push({step: s, ...v}); await writeRec(rec, `${P}·录·${s}`) }

  // 一、写前之图
  if (!skip('图')) {
    const r = await must(`${P}·写前之图`, `${BASE_FULL()}\n${priorTxt}\n你是剧情之脑。照上「必读」把书脑读透（并 Grep ${TX}/_脑/ 诸写前之图与〔部·七〕章录「留给後文」中凡提到第${n}章者——前章留给本章之笔须接住），写第${n}章「${title}」之写前之图，写入 ${MAP(n)}（覆盖）。先用 Bash 把 ${B} 复制为 ${BSNAP(n)}（mkdir -p），供更新书脑时比对他席之改。图之首行记：「本法 sha256 前十二位：${lawSha.slice(0, 12)}｜跑号：${RUN}」。含：一、全书总线；二、前情之状（前章末每一在场之人身在何处、知道什么、不知道什么，每一物件之状，读者已知与未知）；三、本章必写（照细案逐场：场、人、事、揭示、情；章末之钩原意）；四、本章所埋、所兑之伏（标号）；五、後文之依赖（之後诸章——尤其下一章、本单元末、本卷末——要用到本章哪些细节、话、物件，须如何留）；六、断层之险（逐条给守法）；七、前文之呼应（须呼应、回扣、⛔与之矛盾之前文细节，逐条引原句注出处——${GREP}）；八、修缮清单（以中国第一之尺审细案；不够好则逐条：原细案、改後、由、於全书闭环之影响，并照之写进「三」；够好则写「无」）；九、待裁之裁（〔部·九〕〔改·待裁〕中涉本章之议，逐条：取（入修缮清单）或不取，书由——更新书脑时据此结案）。另写执笔摘要 ${BRIEF(n)}（覆盖；四千字内：必写逐场、修缮清单、前文之呼应原句、後文之依赖、断层之险、声口要点）。${NOEDIT}回报：read＝所读诸节之标；fixed＝修缮几处；notes。`, {phase: '写', schema: READ, ...M})
    await step('写前之图', {read: r.read.length, fixes: r.fixed})
  }
  // 二、熟读之验（独立、异模，只一回：改即入图，不再循环至零改——作者 1208 令「直接开写，只要知道前面的剧情就行」）
  if (!skip('验')) {
    const v = 1
    const last = await must(`${P}·熟读之验${v}`, `${BASE_FULL()}\n${priorTxt}\n你是熟读之验（独立于画图之人）。先照「必读」自己把书脑读透，再逐条核第${n}章写前之图 ${MAP(n)} 与执笔摘要 ${BRIEF(n)}：前情之状有无错；本章必写有无漏场或与细案不合（修缮清单内者只审闭环）；埋兑标号对否；後文之依赖有无漏（只查下两章之细案；更远之卷不查——作者 1208 令：写第${n}章只须接得住前文、交得给下两章）；断层之险有无漏；前文之呼应有无漏或引错原句（${GREP}）；修缮与待裁之裁是否伤全书闭环；摘要与图是否一致。凡错漏直接改入图与摘要。无论有无所改，於图末「验记」一节添一行：「第${v}回（${v % 2 ? '异模' : '同模'}）：改 N 处——…」。${NOEDIT}回报：read＝所读诸节之标；fixed＝本回所改处数（无则 0）；notes。`, {phase: '写', schema: READ, ...MO})
    log(`${P} 熟读之验：改 ${last.fixed}`)
    await step('熟读之验', {rounds: v, fixed: last.fixed})
  }
  // 三、三版（写後由查档之席定实存之版）
  let live = []
  if (!skip('写')) {
    await parallel(VER.map(([k, how]) => () => must(`${P}·写${k}`, `${BASE()}\n执笔摘要：${BRIEF(n)}（逐字读，照其必写逐场写；前文之呼应照原句）；写前之图：${MAP(n)}（须时查）。${priorTxt}\n你是写手${k}${WGE}，侧重：${how}。只写第${n}章「${title}」全文（字数约照细案），用 Write 写入 ${cand(n, k)}（覆盖；首行「# 第${n}章 ${title}」，次行页头照〔时·页头写法〕）。写毕对照摘要与前文通读、自改到满意。${NOEDIT}回报：字数与一句自评。`, {phase: '写', ...M})))
  }
  if (!skip('读')) {
    const ls = await must(`${P}·查候稿`, `用 Bash 查下列诸档在否、各几字节：${VER.map(([k]) => cand(n, k)).join('、')}。回报 items＝实在且逾 1500 字节者之版名（甲/乙/丙）。`, {phase: '写', schema: LIST, ...MH})
    live = VER.map(([k]) => k).filter(k => ls.items.includes(k))
    if (live.length < 2) throw new Error(`${P} 实存之候稿不足二（${live.join('') || '无'}）——流程止`)
    if (!skip('写')) await step('三版', {live})
  }
  // 四、三家读者盲读
  let win = WIN0, score = null, notes = []
  if (!skip('读')) {
    const LAB = ['A', 'B', 'C'].slice(0, live.length)
    const perm = j => live.map((_, x) => live[(x + j) % live.length])
    const RS = {type:'object',properties:{per:{type:'array',items:{type:'object',properties:{ver:{type:'string',enum:LAB},first_hesitate:{type:'string'},drop_at:{type:'string'},best:{type:'string'},worst:{type:'string'},want_next:{type:'boolean'}},required:['ver','first_hesitate','drop_at','best','worst','want_next']}},rank:{type:'array',items:{type:'string',enum:LAB}},why:{type:'string'}},required:['per','rank','why']}
    const ctx = n > 1 ? `先读这本书已定的前文（当作你已读过的部分）：${prior}${n > 4 ? `（更前之事见 ${B} 〔部·七〕之章录、单元录）` : ''}。然后` : ''
    const readPanel = (keys, count, tag) => panel(`${P}·读${tag}`, (i, t) => {
      const order = perm(Math.floor(i / 3) % live.length).filter(k => keys.includes(k))
      const lab = LAB.slice(0, order.length)
      return agent(`你是一位读者：${TYPES[i % TYPES.length]}。${ctx}下面是这本书第${n}章的${order.length}个版本（去名），各读一遍（用 Read）：\n${order.map((k, j) => `〈${lab[j]}〉 ${cand(n, k)}`).join('\n')}\n逐版给：第一次犹豫之处（没有填「无」）、会弃书之处（没有填「无」）、最抓你之处、最弱之处、读完想不想立刻读下一章；再把 ${lab.join('、')} 全部排序（每个恰一次）并说由。只读不改。`, {label: `${P}·读${tag}${i + 1}${t > 1 ? '·补' : ''}`, phase: '写', schema: RS, ...RM(i)}).then(r => {
        if (!r || r.rank.length !== lab.length || new Set(r.rank).size !== lab.length || r.rank.some(l => !lab.includes(l))) return null   // 非完整之序作废
        return {...r, map: Object.fromEntries(lab.map((l, j) => [l, order[j]]))}
      })
    }, count, Math.ceil(count / 2) + 1)
    const reads = await readPanel(live, 10, '')
    score = Object.fromEntries(live.map(k => [k, 0]))
    const firsts = Object.fromEntries(live.map(k => [k, 0]))
    const tally = (rs, w) => rs.forEach(r => r.rank.forEach((l, j) => { const k = r.map[l]; score[k] += (r.rank.length - 1 - j) * w; if (j === 0) firsts[k] += w }))
    tally(reads, 1)
    let top = Math.max(...Object.values(score)), tied = live.filter(k => score[k] === top)
    if (tied.length > 1) {
      const tb = await readPanel(tied, 5, '平'); tally(tb, 0.5); reads.push(...tb)
      top = Math.max(...Object.values(score)); tied = live.filter(k => score[k] === top)
      if (tied.length > 1) tied.sort((a, b) => firsts[b] - firsts[a])   // 仍平：首选票多者胜
    }
    win = tied[0]
    log(`${P} 读：${JSON.stringify(score)}；胜 ${win}`)
    notes = reads.map(r => ({rank: r.rank.map(l => r.map[l]), why: r.why, per: r.per.map(p => ({...p, ver: r.map[p.ver] || p.ver}))}))
    await step('盲读', {score, win, readers: reads.length})
  }
  const vers = (live.length ? live : VER.map(([k]) => k)).map(k => `${k} ${cand(n, k)}`).join('、')

  // 五、采菁 → 主笔 → 菁之核
  if (!skip('核')) {
    await must(`${P}·采菁`, `${BASE()}\n写前之图：${MAP(n)}。${priorTxt}\n读者盲读了第${n}章诸版（${vers}），得分 ${JSON.stringify(score)}，胜者 ${win}。读者之评（已还原版名）：\n${JSON.stringify(notes)}\n你是采菁之人（只采不写正文）。读全诸版与读者之评，写「采菁单」入 ${HARV(n)}（覆盖）：一、骨：以 ${win} 之结构为骨（他版某段结构更强则注明换骨之处与由）；二、菁：逐条编号列诸版中一切好东西——剧情之妙、细节、意象、对白之神、动作、揭示之法、钩——各注出自何版何段、为何好、放进骨之何处；读者点名者必收，未点名而确强者亦收；⛔因文风与胜者不同而弃；凡属写前之图「四」「五」者标「必留」；三、病：读者犹豫、想弃、最弱之处，各给治法；四、声：${n === 1 ? '第一章：取诸版中最好之叙述声口为全书之声，写明其要（句长、节奏、用词、土话之度、「我」之语气），并引原句为样' : '照〔写·声口定本〕'}。${NOEDIT}回报：采了几条菁、几处病。`, {phase: '写', ...M})
    await must(`${P}·主笔`, `${BASE()}\n${ZHUBI}\n写前之图：${MAP(n)}；执笔摘要：${BRIEF(n)}；采菁单：${HARV(n)}；诸版：${vers}。${priorTxt}\n照采菁单之骨，把单上每一条菁都化进来、每一处病都治掉，用你一个人的声口从头到尾重写整章：⛔把他版之句拼接粘贴；菁之「意」要全，「句」要化成同一口吻（绝妙之原句可留，但须读来与上下文是同一人所写）。声口照采菁单「四」${n > 1 ? '与〔写·声口定本〕、前文——读来须与前几章是同一个作家' : ''}。用 Write 写入定稿 ${FIN(n)}（覆盖；首行「# 第${n}章 ${title}」、次行页头）。写毕从头默读一遍，凡有接缝、换了口气之处再化，至通篇一手。⛔破写前之图之骨与书脑之实。${NOEDIT}回报：化入几条菁、治几处病、字数。`, {phase: '写', ...M})
    const jz = await must(`${P}·菁之核`, `${BASE()}\n你是菁之核（独立）。对照采菁单 ${HARV(n)}、诸版（${vers}）与定稿 ${FIN(n)}：逐条查每一条菁是否已化进定稿、有无被漏或被弱化（尤其标「必留」者）。凡漏、弱者，你以主笔之格补化入定稿——${ZHUBI}——⛔拼接、⛔破通篇一手。${NOEDIT}回报：fixed＝补化几条；read＝[]；notes＝补了哪些。`, {phase: '写', schema: READ, ...MO})
    await step('采菁主笔', {jingzhi_fixed: jz.fixed})
    // 六、复核至无致命无重
    const ck = await checkLoop(P, n, prior, null, 3, false)
    await step('复核', ck)
  }

  // 七、不退之闸
  if (!skip('闸')) {
    const gateRun = async (g, X, Y, tag) => {
      const gv = await panel(`${P}·不退${tag}`, (i, t) => {
        const xFirst = i % 2 === 0
        const [x, y] = xFirst ? [X, Y] : [Y, X]
        return agent(`你是一位读者：${TYPES[(i * 3 + g) % TYPES.length]}。${n > 1 ? '先读此书已定之前文：' + prior + '。' : ''}下面是此书第${n}章的两个版本，各读一遍：〈X〉 ${x}　〈Y〉 ${y}。哪一版让你更想一直读下去？选 X 或 Y，说由；另：若某版有前後矛盾、逻辑硬伤，写在 logic_flaw（无则「无」）。只读不改。`, {label: `${P}·不退${tag}${i + 1}${t > 1 ? '·补' : ''}`, phase: '写', schema: GS, ...RM(i)}).then(r => r && {first: (r.pick === (xFirst ? 'X' : 'Y')), why: r.why, flaw: r.logic_flaw})
      }, 6, 4)
      return {wins: gv.filter(v => v.first).length, n: gv.length, whys: gv}
    }
    const gate = []
    const g1 = await gateRun(1, FIN(n), cand(n, win), '1')
    gate.push(`${g1.wins}/${g1.n}`)
    if (g1.wins * 2 <= g1.n) {
      await must(`${P}·主笔再化`, `${BASE()}\n${ZHUBI}\n不退之闸未过：盲读者更多选读者原选之稿 ${cand(n, win)}，而不选定稿 ${FIN(n)}。诸读者之由（first=true 者选定稿）：${JSON.stringify(g1.whys)}\n查其根，照采菁单 ${HARV(n)} 再化定稿使之胜出；⛔以弃菁求胜——确须弃者逐条列其编号与由，标「必留」者一律⛔弃；保诸复核所治之病。写入 ${FIN(n)}。通读自改。${NOEDIT}回报：改了何处、弃菁几条及其由。`, {phase: '写', ...M})
      rec.steps.push({step: '再化後复核', ...(await checkLoop(`${P}·再化`, n, prior, null, 3, true))})
      const g2 = await gateRun(2, FIN(n), cand(n, win), '2')
      gate.push(`${g2.wins}/${g2.n}`)
      if (g2.wins * 2 <= g2.n) {
        await must(`${P}·原胜修本`, `${BASE()}\n${ZHUBI}\n以读者原选之稿 ${cand(n, win)} 为底，补入定稿 ${FIN(n)} 中诸复核所治之真病（逻辑、连贯、断层之治）与采菁单 ${HARV(n)} 之全部之菁（化为同一口吻），声口照〔写·声口定本〕，用 Write 写入 ${ALT(n)}。${NOEDIT}`, {phase: '写', ...M})
        rec.steps.push({step: '原胜修本复核', ...(await checkLoop(`${P}·原胜修本`, n, prior, ALT(n), 3, true))})
        const g3 = await gateRun(3, FIN(n), ALT(n), '裁')
        gate.push(`裁：定稿 ${g3.wins}/${g3.n}`)
        if (g3.wins * 2 <= g3.n) await must(`${P}·取原胜修本`, `用 Bash 把 ${ALT(n)} 复制覆盖为 ${FIN(n)}（cp），再 cmp 核之。回报：已覆盖。`, {phase: '写', ...MH})
      }
    }
    await step('不退之闸', {gate})
  }

  // 八、更新书脑 → 录之验
  const sync = await must(`${P}·更新书脑`, `${BASE_FULL()}\n你是书脑之守。读定稿 ${FIN(n)}（与前文）、写前之图 ${MAP(n)}。先 Bash diff ${BSNAP(n)} ${B}（若该快照不在则略）看画图之後他席是否改过书脑相关节——改过则以今版为准、核本章与之合否，不合书於 notes。照〔录·式〕更新书脑 ${B}：①〔录·表〕第${p3(n)}行改「已写」并填各栏；②於〔部·七〕末添（已有则替换）「第${n}章 ${title} 〔录·${p3(n)}〕」一节，八项写到不翻正文即能复述本章——第八项「留给後文」：本章特意留下之原句、物件之状及所待之章；③〔部·八〕本章所埋之伏入总账、所兑者改状；④〔部·二〕知情之时序、〔部·三〕物件之状照正文更新；写前之图修缮清单所改之本章细案，同步入〔部·六〕并录〔部·九〕〔改·所改〕；写前之图「九、待裁之裁」所裁诸议，於〔改·待裁〕逐条标「结案（第${n}章裁：取／不取，由）」；凡此章致之後诸章细案须改者⛔直改——写成议入〔改·待裁〕（何章、原文、改议、由）；⑤〔写·声口定本〕（立於〔部·六〕之首，全书一处）：${n === 1 ? '据第一章与采菁单「四」立草本（标「草·待开卷连读後定」）：「我」之叙述声口与句之节奏、每一人物之口头与说话之法、反复之意象，各引原句为样' : '已定者⛔改其核心，只许增补（新登场人物之口、新意象），增补须引本章原句为样'}。⑥〔总·导读〕（作者 1208 令：书脑须及时同步、一看即懂全书）：照本章定稿以白话更新其「此刻」一节（已写到第${n}章；读者此刻知道什么、不知道什么；章末悬着的钩；下两章要接的线）与「伏笔与悬念拆解」一节（本章所埋入其线、所推进者记章、所兑者标已兑与兑法）；本章若新现鼎、律、人物之实，於「九鼎一览」「长生是怎么回事」「主要人物之线」补其一笔；与诸部之实一字不差、注〔标〕。只用 Edit 小块改（⛔Write 整档；Edit 报档已变即重读再改）。回报：read＝所读诸节之标；fixed＝改了书脑几处；notes＝他席改动之冲突（无则「无」）。`, {phase: '写', schema: READ, ...M})
  const lz = await must(`${P}·录之验`, `${BASE()}\n你是录之验（独立）。对照定稿 ${FIN(n)} 核书脑 ${B} 中〔录·${p3(n)}〕八项、〔录·表〕该行、〔部·八〕本章之伏、〔部·二〕〔部·三〕本章所致之更新、〔改·待裁〕本章所书之议与结案：有错、漏、与正文不合者即以 Edit 小块改正。回报：fixed＝改正几处；read＝[]；notes。`, {phase: '写', schema: READ, ...MO})
  rec.steps.push({step: '书脑', sync_fixed: sync.fixed, conflict: sync.notes, lu_fixed: lz.fixed})

  // 九、终录
  rec.status = rec.steps.some(s => String(s.status || '').startsWith('未过')) ? '未过' : '过'
  const fin = await must(`${P}·定稿之印`, `用 Bash sha256sum ${FIN(n)}，回报 notes＝其 64 位之值；items＝[]。`, {phase: '写', schema: LIST, ...MH})
  rec.fin_sha256 = (String(fin.notes).match(/[0-9a-f]{64}/) || [''])[0]
  await writeRec(rec, `${P}·过法录`)
  return rec
}

// ———— 连读（开卷、单元共用）————
async function unitRead(tag, nums, ph, opts) {
  const files = nums.map(FIN).join('、')
  const pre = nums[0] > 1 ? `此书前情见 ${B} 〔部·七〕之章录、单元录、卷录（当作你已读过）。` : ''
  const rounds = []
  let prevAvg = -1
  for (let round = 1; round <= 3; round++) {
    const rs = await panel(`${tag}连读${round}`, (i, t) => agent(`你是一位读者：${TYPES[i % TYPES.length]}。${pre}把下面诸章当一本书连读（用 Read）：${files}。给：hesitated 与 hesitate_where（章与段，无则「无」）、would_drop、最抓你之处、最弱之处、want_next、score10（十分＝与你读过的中国最好的悬疑小说同级或更好）、one_hand（读来是否同一个作家）与 one_hand_note。只读不改。`, {label: `${tag}连读${round}·${i + 1}${t > 1 ? '·补' : ''}`, phase: ph, schema: US, ...RM(i)}), 10, 7)
    const bad = rs.filter(r => r.hesitated || r.would_drop || !r.want_next || !r.one_hand)
    const avg = rs.reduce((s, r) => s + r.score10, 0) / rs.length
    log(`${tag}连读${round}：${rs.length}人，犹豫/弃/不追/不像一手 ${bad.length}，均分 ${avg.toFixed(1)}`)
    rounds.push({round, n: rs.length, bad: bad.length, avg: +avg.toFixed(2)})
    if ((bad.length <= 3 && avg >= prevAvg) || round === 3) break   // 多数制
    prevAvg = avg
    const snap = SNAP(`${tag}${round}`)
    await must(`${tag}存审前${round}`, `用 Bash：mkdir -p ${snap} 并把 ${files.split('、').join(' ')} 复制入之。回报：已存。`, {phase: ph, ...MH})
    await must(`${tag}回改${round}`, `${BASE()}\n${ZHUBI}\n十位读者连读之报：${JSON.stringify(rs)}\n只改这些章：${files}（⛔改其外之章）。凡多人犹豫、想弃、不想追、读来不像一手之处，查其根，改到不犹豫；读者点名之最强处保住；各章采菁单（${TX}/_脑/第NNN章_采菁单.md）之菁⛔无由而删；写前之图「四」「五」与〔录·NNN〕「留给後文」之笔一律⛔删；跨章之改保无缝、与书脑一字不差。${NOEDIT}回报：改了何处、为何。`, {phase: ph, ...M})
    const df = await must(`${tag}查改${round}`, `用 Bash 逐一 cmp ${snap} 中之档与 ${TX}/ 中同名之档：${nums.map(m => bn(FIN(m))).join('、')}。回报 changed＝内容不同者之章号（数字）。`, {phase: ph, schema: NUMS, ...MH})
    const changed = df.changed.filter(m => nums.includes(m))
    if (!changed.length) continue
    for (const m of changed) await checkLoop(`${tag}回改·第${m}章`, m, priorOf(m), null, 2, true)
    const cf = changed.map(FIN).join('、'), sf = changed.map(m => snap + bn(FIN(m))).join('、')
    const gv = await panel(`${tag}回改之闸${round}`, (i, t) => {
      const a = i % 2 === 0
      return agent(`你是一位读者：${TYPES[(i * 7 + round) % TYPES.length]}。${pre}同一段书之两个版本（各含数章），各读一遍：〈X〉 ${a ? cf : sf}　〈Y〉 ${a ? sf : cf}。哪一版让你更想一直读下去？选 X 或 Y，说由；logic_flaw 写逻辑硬伤（无则「无」）。只读不改。`, {label: `${tag}回改之闸${round}·${i + 1}${t > 1 ? '·补' : ''}`, phase: ph, schema: GS, ...RM(i)}).then(r => r && {first: r.pick === (a ? 'X' : 'Y')})
    }, 6, 4)
    const w = gv.filter(v => v.first).length
    log(`${tag}回改之闸${round}：回改本胜 ${w}/${gv.length}`)
    if (w * 2 <= gv.length) await must(`${tag}回改退回${round}`, `用 Bash 把 ${snap} 中之 ${changed.map(m => bn(FIN(m))).join('、')} 复制回 ${TX}/ 覆盖（回改本未胜审前本，退回），再 cmp 核之。回报：已退回。`, {phase: ph, ...MH})
  }
  await syncUnit(tag, nums, ph, opts)
  return rounds
}
// 同步书脑（正文改後）：书脑之守⛔改正文——正文背离细案者列出，由主笔改正文并复核
async function syncUnit(tag, nums, ph, opts) {
  const files = nums.map(FIN).join('、')
  const s = await must(`${tag}同步书脑`, `${BASE_FULL()}\n${files} 已有改动。逐章对照定稿与书脑〔部·七〕之章录：确属修缮者（改得更好且全书仍闭环）改书脑（章录八项、〔部·八〕、知情之时序、物件之状）并录〔部·九〕〔改·所改〕，涉後诸章者写入〔改·待裁〕；〔总·导读〕之「此刻」与「伏笔与悬念拆解」照改後之文同步（白话、注〔标〕）；若正文背离细案而非修缮，⛔改书脑迁就——列入 items（「第N章：何处背离、应如何」），⛔自改正文。${opts && opts.unitRec ? `再於〔部·七〕立（已有则替换）「第${nums[0]}—${nums[nums.length - 1]}章 单元录 〔录·单元·${opts.unitRec}〕」一节：把这些章浓缩为一节（主线、诸人之状与知情之变、所埋未兑之伏、留给後文之笔、单元末之钩）。` : ''}${opts && opts.volRec ? `再於〔部·七〕立（已有则替换）「第${opts.volRec[1]}—${opts.volRec[2]}章 卷录 〔录·卷·${opts.volRec[0]}〕」一节：把全卷浓缩为一节（主线、诸人之终状与知情、所埋未兑之伏、留给後文之笔、卷末之钩）。` : ''}只用 Edit 小块改。回报 items（无则空）与 notes。`, {phase: ph, schema: LIST, ...M})
  if (s.items.length) {
    await must(`${tag}正文归正`, `${BASE()}\n${ZHUBI}\n书脑之守报正文背离细案之处：${JSON.stringify(s.items)}\n逐条改正文归於细案（菁⛔无由而删）。${NOEDIT}回报：改了何处。`, {phase: ph, ...M})
    const ids = [...new Set(s.items.map(x => Number((String(x).match(/第(\d+)章/) || [])[1])).filter(m => nums.includes(m)))]
    for (const m of (ids.length ? ids : nums)) await checkLoop(`${tag}归正·第${m}章`, m, priorOf(m), null, 2, true)
  }
  await must(`${tag}录之验`, `${BASE()}\n你是录之验（独立）。对照 ${files} 核书脑〔部·七〕诸章章录${opts && opts.unitRec ? '与单元录' : ''}${opts && opts.volRec ? '与卷录' : ''}，错漏即以 Edit 小块改正。回报：fixed＝改正几处；read＝[]；notes。`, {phase: ph, schema: READ, ...MO})
}

// ———— 三层：开卷、大审、通卷 ————
async function opening() {
  phase('开卷连读')
  const rounds = await unitRead('开卷', [1, 2, 3], '开卷连读')
  await must('声口定本·定', `${BASE_FULL()}\n开卷三章（${anchors()}）已过连读。把〔部·六〕首之〔写·声口定本〕由草本定为正本：据三章定稿重提其要（「我」之叙述声口与句之节奏、诸人物之口头与说话之法、反复之意象与物件之写法），每条引三章原句为样，去「草」之标，注「1208 定·此後只许增补、⛔改其核心」。只用 Edit。回报：read＝所读之标；fixed＝条数；notes。`, {phase: '开卷连读', schema: READ, ...M})
  await must('开卷·录', `用 Write 把下列 JSON 原样写入 ${TX}/_脑/开卷连读录.json（覆盖），写毕 Read 回核：\n${JSON.stringify({run: RUN, rounds, status: '终'})}\n回报：已写。`, {phase: '开卷连读', ...MH})
  ANCHORED = true
  return {opening: rounds}
}
async function unitAudit(n) {
  phase('大审')
  const us = unitStartOf(n), nums = []
  for (let m = us; m <= n; m++) nums.push(m)
  const all = nums.map(FIN).join('、')
  const ui = n === LAST ? 29 : n / 10
  const AUD = [
    ['剧情质量', '与中国最顶尖之悬疑小说相比：情节之新、之险、之奇，揭示之力，每章是否都有非读不可之物；哪里平、哪里套路、哪里可更好', M],
    ['逻辑闭环', '因果、动机、谁何时知道什么、日期与页头、伏笔之埋与兑（对〔部·八〕）、律之自洽；逐条与书脑相对', MO],
    ['连贯与断层', '诸章之间、与前诸单元、与〔部·五〕全书大纲及後续诸卷之依赖（〔录·NNN〕「留给後文」）：有无脱节、断层、前後不一', MO],
    ['人物', '每一人物之动机、声口、成长是否立得住、前後一致、动人', M],
    ['文字与节奏', '句子干净有力否、有无拖沓与说教、节奏张弛、钩之硬度', M],
    ['文风统一', `诸章（与前诸单元、开卷三章 ${anchors()}）读来是否通篇一个作家所写：声口、句式、用词、土话之度、「我」之语气有无漂移，有无缝合之感；对照〔写·声口定本〕`, M],
  ]
  const snap = SNAP(`大审${ui}`)
  await must(`大审${ui}·存审前`, `用 Bash：mkdir -p ${snap} 并把 ${all.split('、').join(' ')} 复制入之。回报：已存。`, {phase: '大审', ...MH})
  const audit = []
  for (let ar = 0; ; ar++) {
    const L = ar ? [...AUD, ['菁之守', `对照诸章采菁单（${TX}/_脑/第NNN章_采菁单.md）：大审之治有无删弱菁（尤其「必留」）而无正当之由`, M]] : AUD
    const found = (await panel(`大审${ar}`, (i, t) => { const [nm, z, mo] = L[i]; return agent(`${BASE_FULL()}\n你是大审·${nm}${ar ? '（改後复审，独立；含修改新引入之病）' : '（最严）'}。通读第${us}—${n}章定稿（${all}）与书脑相关部${ar === 0 ? `；并读诸章过法录（${TX}/_脑/第NNN章_过法录.json）中 status 为「未过」者之 residual——其余病必报` : ''}。查：${z}。只报真病，各标致命／重／轻，给治法；没有就空。只读不改。`, {label: `大审${ar}·${nm}${t > 1 ? '·补' : ''}`, phase: '大审', schema: CS, ...mo}) }, L.length, L.length)).flatMap(c => c.issues)
    const hard = found.filter(x => x.severity !== '轻'), fatal = found.filter(x => x.severity === '致命')
    audit.push({round: ar, all: found.length, hard: hard.length})
    log(`大审${ar}：病 ${found.length}，致命/重 ${hard.length}`)
    const todo = ar === 0 ? found : hard
    if (!todo.length) break
    if (ar >= 3) { if (fatal.length) throw new Error(`第${us}—${n}章大审三回仍有致命之病——流程止，待主坐裁`); break }
    await must(`大审·治${ar + 1}`, `${BASE()}\n${ZHUBI}\n大审之报（第${us}—${n}章）：${JSON.stringify(todo)}\n只改这些章：${all}。逐条裁：真病即改，伪病驳之书由；菁⛔无由而删；写前之图「四」「五」与〔录·NNN〕「留给後文」之笔⛔删；跨章之改保无缝、与书脑一字不差。${NOEDIT}回报：改了何处。`, {phase: '大审', ...M})
  }
  const rounds = await unitRead(`单元${ui}`, nums, '大审', {unitRec: ui})
  await must('大审·录', `用 Write 把下列 JSON 原样写入 ${TX}/_脑/单元${String(ui).padStart(2, '0')}_大审录.json（覆盖），写毕 Read 回核：\n${JSON.stringify({run: RUN, unit: `${us}-${n}`, audit, rounds, status: '终'})}\n回报：已写。`, {phase: '大审', ...MH})
  return {unit: `${us}-${n}`, audit, rounds}
}
async function volumeStyle(V) {
  phase('通卷')
  const nums = []
  for (let m = V[1]; m <= V[2]; m++) nums.push(m)
  const vol = nums.map(FIN)
  const snap = SNAP(`通卷${V[0]}`)
  await must(`通卷${V[0]}·存审前`, `用 Bash：mkdir -p ${snap} 并把 ${vol.join(' ')} 复制入之。回报：已存。`, {phase: '通卷', ...MH})
  const hist = []
  for (let vr = 0; ; vr++) {
    const st = (await panel(`通卷${vr}`, (i, t) => agent(`${BASE()}\n你是通卷文风之校（${['前段', '中段', '後段'][i]}为重，但须通读全卷以比）${vr ? '（化後复校，独立）' : ''}。通读第${V[1]}—${V[2]}章（${vol.join('、')}）、〔写·声口定本〕与开卷三章（${anchors()}）。查：全卷读来是否一个作家从头写到尾——声口、句式、用词、土话之度、「我」之语气、意象之写法，逐章有无漂移、有无某章像换了人。逐处指出（章、段）并给化法（只改其声，⛔删菁、⛔动剧情）。没有就空。只读不改。`, {label: `通卷${vr}·${i + 1}${t > 1 ? '·补' : ''}`, phase: '通卷', schema: CS, ...RM(i)}), 3, 3)).flatMap(c => c.issues)
    hist.push({round: vr, n: st.length})
    log(`通卷${vr}：${st.length} 处`)
    if (!st.length || vr >= 3) break
    await must(`通卷·化${vr + 1}`, `${BASE()}\n${ZHUBI}\n通卷文风之校报（第${V[1]}—${V[2]}章）：${JSON.stringify(st)}\n只改这些章：${vol.join('、')}。逐处化其声使全卷一手，⛔删菁、⛔改剧情。${NOEDIT}回报：化了何处。`, {phase: '通卷', ...M})
  }
  const df = await must(`通卷${V[0]}·查改`, `用 Bash 逐一 cmp ${snap} 中之档与 ${TX}/ 中同名之档：${nums.map(m => bn(FIN(m))).join('、')}。回报 changed＝内容不同者之章号（数字）。`, {phase: '通卷', schema: NUMS, ...MH})
  const changed = df.changed.filter(m => nums.includes(m))
  for (const m of changed) await checkLoop(`通卷·第${m}章`, m, priorOf(m), null, 2, true)
  await syncUnit(`通卷${V[0]}`, changed.length ? changed : [V[2]], '通卷', {volRec: V})
  await must('通卷·录', `用 Write 把下列 JSON 原样写入 ${TX}/_脑/卷${String(V[0]).padStart(2, '0')}_通卷录.json（覆盖），写毕 Read 回核：\n${JSON.stringify({run: RUN, vol: V, hist, changed, status: '终'})}\n回报：已写。`, {phase: '通卷', ...MH})
  return {vol: V[0], hist, changed}
}

// ———— 主环 ————
const lawSha = await preflight()
if (!/^[0-9a-f]{64}$/.test(lawSha)) throw new Error('前验未得本法之 sha256')
const report = []
for (const [n, title] of CHS) {
  if (!ONLY) report.push(await writeChapter(n, title, lawSha))
  if ((!ONLY && n === 3) || ONLY === '开卷') report.push(await opening())
  if ((!ONLY && unitEnd(n)) || ONLY === '大审') report.push(await unitAudit(ONLY ? (unitEnd(n) ? n : (() => { throw new Error('only 大审 之 at 须为单元末之章') })()) : n))
  if ((!ONLY && unitEnd(n)) || ONLY === '通卷') for (const V of volsEndingIn(n)) report.push(await volumeStyle(V))
}
await must('解锁', `用 Write 把 ${LOCK} 写为 {"run":"${RUN}","status":"终"}。回报：已解。`, {phase: '前验', ...MH})
return { report }

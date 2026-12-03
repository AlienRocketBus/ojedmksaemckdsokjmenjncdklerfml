export const meta = {
  name: 'W934-luo',
  description: 'W934 环3：S1 一摞之选——先校（二批×十二席·过门方续）→ R0 首页之支（五十六席）＋骨单之支（二十四席）',
  phases: [{ title: '校' }, { title: 'R0' }, { title: '骨单' }, { title: '模型对' }],
}
/*ARGS*/
// A = {样: {乙修, A1, 原稿, 平铺}, 基准: [文×4], 骨: {一..七: 文（Fable）}, 对: {一, 四: 文（Opus 同令同料）}, 对单: {一, 四: 骨单}, 骨单: {一..七, 原: 单}}
const 型 = [
  ['老读者', '读了十多年盗墓与民俗悬疑网文的老读者，挑剔、没耐心'],
  ['追更者', '每天在手机上追更网文的读者，图爽、图钩子'],
  ['文学读者', '常读严肃文学的读者，看重文字与人物'],
  ['不读此类', '平时几乎不读悬疑盗墓类小说的大众读者'],
  ['最挑者', '眼光最挑、弃书最快的读者，三页不抓人就放'],
  ['泛悬疑', '爱读各种悬疑推理小说的读者'],
]
const 号 = ['本一', '本二', '本三', '本四', '本五']
const S = (k) => ({type:'object', properties:{
  rank:{type:'array', items:{type:'string', enum: 号.slice(0, k)}, minItems:k, maxItems:k, uniqueItems:true, description:'从最想读到最不想读排出全部'},
  drop_at:{type:'string', description:'其余各部各在何处会放下（如「本二·第3段」或「本二·第7章」）'},
  why:{type:'string', description:'第一名凭哪几处胜（引原句）'}},
  required:['rank','drop_at','why']})
const 同 = '其中数篇是同一故事之不同写法，请各当作独立之书而判。'
const 页令 = (篇, per) => `下面是五部新小说之开篇（各约二千字·本一至本五），同是悬疑一类。${同}

${篇.map((t, i) => `〈${号[i]}〉\n${t}`).join('\n\n')}

——以上为五篇全文。你是一位读者：${per}。今晚你只读得完其中一部。
规矩：⛔调用任何工具（⛔读档、⛔搜索、⛔命令）——只读上面之文，读毕直接交结构化之答。rank：从最想接着读到最不想读，排出五本（⛔重复）；drop_at：其余四部你各在第几段就会放下；why：第一名凭哪几处胜你（引原句）。只交产出。`
const 单令 = (篇, per) => `下面是四部新小说前三十章之大纲（各一份·本一至本四），同是悬疑一类。${同}

${篇.map((t, i) => `〈${号[i]}〉\n${t}`).join('\n\n')}

——以上为四份大纲全文。你是一位读者：${per}。假如这四部都已写成，你只会一口气追到第30章的是哪一部？
规矩：⛔调用任何工具——只读上面之文，读毕直接交结构化之答。rank：从最会追到第30章到最不会，排出四本（⛔重复）；drop_at：其余三部你各会在第几章弃；why：第一名凭哪几处胜你（剧情之连贯、紧凑、钩）。只交产出。`
const 文之 = n => n.startsWith('基') ? A.基准[+n.slice(1)] : n.startsWith('骨') ? A.骨[n.slice(1)] : n.startsWith('对') ? A.对[n.slice(1)] : A.样[n]
const 转之 = (名们, k) => 名们.map((_, i) => 名们[(i + k) % 名们.length])
const 读页 = (名们, k, 型k, label, phase, model) => {
  const 转 = 转之(名们, k)
  return agent(页令(转.map(文之), 型[型k][1]), {label, phase, schema: S(5), ...(model ? {model} : {})})
    .then(r => r && ({...r, 名们: 转, 序: r.rank.map(h => 转[号.indexOf(h)]), _label: label}))
}
async function 先一後众(诸) { const 首 = await 诸[0](); return [首, ...(await parallel(诸.slice(1)))] }
// 门0（与 摞判.门0 同法）：二批俱须——乙修排於平铺之上 ≥9/12；基准排於平铺之上 ≥9/12；乙修首选 > 平铺首选；每篇有效 ≥10
function 门0批(席们) {
  const 有 = 席们.filter(r => r && new Set(r.序).size === 5)
  const 上 = (a, b) => 有.filter(r => r.序.indexOf(a) < r.序.indexOf(b)).length
  const 基上 = 有.filter(r => { const 基 = r.序.find(n => n.startsWith('基')); return r.序.indexOf(基) < r.序.indexOf('平铺') }).length
  const 首 = n => 有.filter(r => r.序[0] === n).length
  return 有.length >= 10 && 上('乙修', '平铺') >= 9 && 基上 >= 9 && 首('乙修') > 首('平铺')
}
phase('校')
const 校 = await Promise.all([0, 1].map(b => 先一後众(Array.from({length: 12}, (_, k) => () =>
  读页(['乙修', '平铺', 'A1', '原稿', '基' + ((b * 12 + k) % 4)], k % 5, k % 6, `校${b + 1}·${型[k % 6][0]}·${k < 6 ? 1 : 2}`, '校')))))
const 门0 = 门0批(校[0]) && 门0批(校[1])
if (!门0) { log('门0 未过——S1 尺未过校，R0 ⛔开（判据3）'); return {校, 门0, R0: null, 骨单: null} }
phase('R0')
const 骨名 = ['一', '二', '三', '四', '五', '六', '七']
const R0P = parallel(Array.from({length: 56}, (_, r) => () => {
  const c = Math.floor(r / 7)                                          // 第几循环（0—7）
  const 三 = [0, 1, 3].map(d => '骨' + 骨名[(r % 7 + d) % 7])          // 循环差集：每骨见二十四席
  const 基 = '基' + (c % 4)                                            // 基准随循环换、与型解耦
  return 读页([...三, '乙修', 基], (r + c) % 5, (r + 2 * c) % 6, `R0·${r + 1}·${型[(r + 2 * c) % 6][0]}`, 'R0')
}))
phase('骨单')
const 单名 = [...骨名, '原']
const 骨单P = parallel(Array.from({length: 24}, (_, s) => () => {
  const 四 = [0, 1, 2, 4].map(d => 单名[(s % 8 + d) % 8])              // 每份见十二席
  const 转 = 转之(四, (s + Math.floor(s / 8)) % 4)
  const label = `骨单·${s + 1}·${型[s % 6][0]}`
  return agent(单令(转.map(n => A.骨单[n]), 型[s % 6][1]), {label, phase: '骨单', schema: S(4)})
    .then(r => r && ({...r, 名们: 转, 序: r.rank.map(h => 转[号.indexOf(h)]), _label: label}))
}))
phase('模型对')
// Fable（骨一、骨四）对 Opus（对一、对四）：同令同料同 effort、只换模型。二十四席：前半 Fable 稿居前之序、後半 Opus 稿居前之序，孪生⛔相邻（循环距二）；
// 读者一半 Fable、一半 Opus（抵自好之偏），与序之半交叉均布；另十二席比四份骨单（造骨之比）
const 对P = parallel(Array.from({length: 24}, (_, k) => () => {
  const 序 = k < 12 ? ['骨一', '骨四', '乙修', '对一', '对四'] : ['对一', '对四', '乙修', '骨一', '骨四']
  const 读模 = k % 2 ? 'fable' : 'opus', 型k = (k + Math.floor(k / 6)) % 6
  return 读页(序, k % 5, 型k, `对·${k + 1}·${读模}·${型[型k][0]}`, '模型对', 读模)
}))
const 对单P = parallel(Array.from({length: 12}, (_, s) => () => {
  const 四 = s < 6 ? ['骨一', '骨四', '对一', '对四'] : ['对一', '对四', '骨一', '骨四']
  const 转 = 转之(四, s % 4), label = `对单·${s + 1}·${型[s % 6][0]}`
  return agent(单令(转.map(n => n.startsWith('骨') ? A.骨单[n.slice(1)] : A.对单[n.slice(1)]), 型[s % 6][1]), {label, phase: '模型对', schema: S(4)})
    .then(r => r && ({...r, 名们: 转, 序: r.rank.map(h => 转[号.indexOf(h)]), _label: label}))
}))
const [R0, 骨单, 模型对, 对单] = await Promise.all([R0P, 骨单P, 对P, 对单P])
return {校, 门0, R0, 骨单, 模型对, 对单}

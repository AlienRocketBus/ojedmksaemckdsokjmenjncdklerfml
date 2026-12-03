export const meta = {
  name: 'W934-luo',
  description: 'W934 环3：S1 一摞之选——校批二（乙修、A1、原稿、平铺、基准）×十二席＋R0（三新骨＋乙修＋基准）×二十八席',
  phases: [{ title: '校' }, { title: 'R0' }],
}
/*ARGS*/
// A = {样: {名: 文}, 基准: [文×4], 骨: {一..七: 文}}
const 型 = [
  ['老读者', '读了十多年盗墓与民俗悬疑网文的老读者，挑剔、没耐心'],
  ['追更者', '每天在手机上追更网文的读者，图爽、图钩子'],
  ['文学读者', '常读严肃文学的读者，看重文字与人物'],
  ['不读此类', '平时几乎不读悬疑盗墓类小说的大众读者'],
  ['最挑者', '眼光最挑、弃书最快的读者，三页不抓人就放'],
  ['泛悬疑', '爱读各种悬疑推理小说的读者'],
]
const 号 = ['本一', '本二', '本三', '本四', '本五']
const S = {type:'object', properties:{
  rank:{type:'array', items:{type:'string', enum: 号}, minItems:5, maxItems:5, description:'今晚只读一部：从最想读到最不想读排 1—5'},
  drop_at:{type:'string', description:'其余四部各在第几段就会放下（如「本二·第3段」）'},
  why:{type:'string', description:'第一名凭哪几处胜（引原句）'}},
  required:['rank','drop_at','why']}
const 令 = (篇, per) => `下面是五部新小说之开篇（各约二千字·本一至本五），同是悬疑一类。

${篇.map((t, i) => `〈${号[i]}〉\n${t}`).join('\n\n')}

——以上为五篇全文。你是一位读者：${per}。今晚你只读得完其中一部。
规矩：⛔调用任何工具（⛔读档、⛔搜索、⛔命令）——只读上面之文，读毕直接交结构化之答。rank：从最想接着读到最不想读，排出五本；drop_at：其余四部你各在第几段就会放下；why：第一名凭哪几处胜你（引原句）。只交产出。`
const 读 = (名们, k, label, phase) => {
  const 转 = 名们.map((_, i) => 名们[(i + k) % 名们.length])          // 序依席号轮转
  const 文 = 名们 => 名们.map(n => n.startsWith('基') ? A.基准[+n.slice(1)] : n.startsWith('骨') ? A.骨[n.slice(1)] : A.样[n])
  return agent(令(文(转), 型[k % 6][1]), {label, phase, schema: S})
    .then(r => r && ({...r, 名们: 转, 序: r.rank.map(h => 转[号.indexOf(h)]), _label: label}))
}
async function 先一後众(诸) { const 首 = await 诸[0](); return [首, ...(await parallel(诸.slice(1)))] }
phase('校')
const 校 = [0, 1].map(b => 先一後众(Array.from({length: 12}, (_, k) => () =>
  读(['乙修', 'A1', '原稿', '平铺', '基' + ((k + b) % 4)], k, `校${b + 1}·${型[k % 6][0]}·${k < 6 ? 1 : 2}`, '校'))))
phase('R0')
const 骨名 = ['一', '二', '三', '四', '五', '六', '七']
const 差集 = [0, 1, 3]                                                // 七之循环差集：二十八席中每骨恰见十二回
const R0 = parallel(Array.from({length: 28}, (_, r) => () => {
  const 三 = 差集.map(d => '骨' + 骨名[(r + d) % 7])
  return 读([...三, '乙修', '基' + (r % 4)], r, `R0·${r + 1}·${型[r % 6][0]}`, 'R0')
}))
const [c1, c2, r0] = await Promise.all([...校, R0])
return {校: [c1, c2], R0: r0}

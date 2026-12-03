export const meta = {
  name: 'W930-dubi',
  description: 'W930 环2·三 读与盲比：诸胜稿各六席初读（与 2·零 同令同型）、各对原稿七席成对盲比（正反序相间）',
  phases: [{ title: '读' }, { title: '比' }],
}
/*ARGS*/
const 型 = [
  ['老读者', '读了十多年盗墓与民俗悬疑网文的老读者，挑剔、没耐心'],
  ['追更者', '每天在手机上追更网文的读者，图爽、图钩子'],
  ['文学读者', '常读严肃文学的读者，看重文字与人物'],
  ['不读此类', '平时几乎不读悬疑盗墓类小说的大众读者'],
  ['最挑者', '眼光最挑、弃书最快的读者，三页不抓人就放'],
  ['泛悬疑', '爱读各种悬疑推理小说的读者'],
]
const 比型 = [...型, ['网文编辑', '在网文平台做了多年签约编辑、一天要看上百个开头的人']]
const 读S = {type:'object', properties:{
  pages:{type:'array', items:{type:'object', properties:{
    page:{type:'integer'}, go:{type:'string', enum:['续','放']}, desire:{type:'integer', minimum:0, maximum:10},
    line:{type:'string'}}, required:['page','go','desire','line']}},
  next:{type:'string', enum:['翻','不翻','已放']},
  final_desire:{type:'integer', minimum:0, maximum:10},
  anchor:{type:'string', enum:['远逊','略逊','相当','胜']},
  weak:{type:'string'}}, required:['pages','next','final_desire','anchor','weak']}
const 比S = {type:'object', properties:{
  pick:{type:'string', enum:['本一','本二']},
  strength:{type:'string', enum:['略胜','明胜','远胜']},
  why:{type:'string'}, lose_line:{type:'string', description:'落败之本最让你想放下之一句（原句）'}},
  required:['pick','strength','why','lose_line']}
const 文 = pages => pages.map((p, i) => `【第${i + 1}页】\n${p}`).join('\n\n')
function 读(名) {
  return 型.map(([lab, per]) => () => agent(
`下面是一部新小说之开头（约一万五千字，分页）。

${文(A.页[名])}

——以上为全文。你是一位读者：${per}。你手上还有三十部同类小说，只读得完其中几部。
规矩：⛔调用任何工具（⛔读档、⛔搜索、⛔命令）——只读上面之文，读毕直接交结构化之答。
逐页：每页答「续」或「放」与续读之欲（0—10），line 填本页最记之一句（原句）＋一个感受词；某页答了「放」，即在该页停止，其後之页⛔答、next 填「已放」、final_desire 填 0。读完全部页者答 next（翻／不翻）与 final_desire（读毕时续读之欲）。anchor：较你读过之同类头部作品之开篇。weak：最想跳过之一处（原句）。只交产出。`,
    {label: `读·${名}·${lab}`, phase: '读', schema: 读S}))
}
function 比(名) {
  return 比型.map(([lab, per], i) => {
    const 原先 = i % 2 === 0
    const [一, 二] = 原先 ? [A.页.原, A.页[名]] : [A.页[名], A.页.原]
    return () => agent(
`下面是同一部小说开头之两个版本（本一、本二），讲的是同一件事。

〈本一〉
${文(一)}

〈本二〉
${文(二)}

——以上为两本全文。你是：${per}。只能留一本接着往下读，留哪一本？
规矩：⛔调用任何工具（⛔读档、⛔搜索、⛔命令）——只读上面之文，读毕直接交结构化之答。pick 填所留之本；strength 填胜之程度；why 说是哪几处让你留它（引原句）；lose_line 填落败之本最让你想放下之一句（原句）。只交产出。`,
      {label: `比·${名}·${lab}·${原先 ? '原先' : '改先'}`, phase: '比', schema: 比S})
      .then(r => r && ({...r, 原先, 改胜: (r.pick === '本一') !== 原先}))
  })
}
const 诸 = args.诸
phase('读')
const 读P = parallel(诸.flatMap(读))
phase('比')
const 比P = parallel(诸.flatMap(比))
const [读R, 比R] = await Promise.all([读P, 比P])
const 出 = {}
诸.forEach((名, k) => { 出[名] = {读: 读R.slice(k * 6, k * 6 + 6), 比: 比R.slice(k * 7, k * 7 + 7)} })
return 出

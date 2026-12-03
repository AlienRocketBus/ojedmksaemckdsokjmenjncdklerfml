export const meta = {
  name: 'W930-liangju',
  description: 'W930 环2·零 量具之验：原稿二组（真 A/A）＋平铺版一组，各六型读者',
  phases: [{ title: '平铺' }, { title: '读' }],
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
const 读S = {type:'object', properties:{
  pages:{type:'array', items:{type:'object', properties:{
    page:{type:'integer'}, go:{type:'string', enum:['续','放']}, desire:{type:'integer', minimum:0, maximum:10},
    line:{type:'string'}}, required:['page','go','desire','line']}},
  next:{type:'string', enum:['翻','不翻','已放']},
  final_desire:{type:'integer', minimum:0, maximum:10},
  anchor:{type:'string', enum:['远逊','略逊','相当','胜']},
  weak:{type:'string'}}, required:['pages','next','final_desire','anchor','weak']}
function 切(诸章) {
  const 页 = []; let 今 = [], 数 = 0
  诸章.forEach((章, i) => {
    今.push('（' + '一二三'[i] + '）')
    for (const l of 章) { 今.push(l); 数 += l.length; if (数 >= 3000) { 页.push(今.join('\n')); 今 = []; 数 = 0 } }
  })
  if (今.length) 页.push(今.join('\n'))
  return 页
}
function 读(pages, tag, phaseName) {
  const 文 = pages.map((p, i) => `【第${i + 1}页】\n${p}`).join('\n\n')
  return 型.map(([lab, per]) => () => agent(
`下面是一部新小说之开头（约一万五千字，分页）。

${文}

——以上为全文。你是一位读者：${per}。你手上还有三十部同类小说，只读得完其中几部。
规矩：⛔调用任何工具（⛔读档、⛔搜索、⛔命令）——只读上面之文，读毕直接交结构化之答。
逐页：每页答「续」或「放」与续读之欲（0—10），line 填本页最记之一句（原句）＋一个感受词；某页答了「放」，即在该页停止，其後之页⛔答、next 填「已放」、final_desire 填 0。读完全部页者答 next（翻／不翻）与 final_desire（读毕时续读之欲）。anchor：较你读过之同类头部作品之开篇。weak：最想跳过之一处（原句）。只交产出。`,
    {label: `${tag}·${lab}`, phase: phaseName, schema: 读S}))
}
phase('平铺')
const 平S = {type:'object', properties:{ch1:{type:'string'}, ch2:{type:'string'}, ch3:{type:'string'}}, required:['ch1','ch2','ch3']}
const 平P = agent(
`下面是一部小说之前三章（已分页）。请写其「平铺版」：事、人、物、对话之实与先後一概不变，篇幅相近（每章与原章字数相差不过一成）；只改讲法——去掉一切悬念与钩子：凡原稿吊着不说、留到後头才揭之事，在其初现处就平平交代清楚；章末⛔留钩，以一句平收；⛔加新事、⛔删事。这是一份对照用之稿。⛔调用任何工具，直接交三章之文（ch1、ch2、ch3，各为纯正文，⛔章题、⛔页标）。只交产出。

${A.pages.map((p, i) => `【第${i + 1}页】\n${p}`).join('\n\n')}`,
  {label: '平铺·写', phase: '平铺', schema: 平S})
phase('读')
const 原读 = parallel([...读(A.pages, '原甲', '读'), ...读(A.pages, '原乙', '读')])
const 平 = await 平P
let 平读 = []
if (平) {
  const 诸 = [平.ch1, 平.ch2, 平.ch3].map(t => t.split('\n').map(x => x.trim()).filter(Boolean))
  平读 = await parallel(读(切(诸), '平铺', '读'))
}
return {原: await 原读, 平铺: 平读, 平铺字: 平 ? [平.ch1.length, 平.ch2.length, 平.ch3.length] : null, 平铺文: 平}

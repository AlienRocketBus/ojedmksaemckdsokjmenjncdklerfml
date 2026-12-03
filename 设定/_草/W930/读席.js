export const meta = {
  name: 'W930-du',
  description: 'W930 初读席：去名之文嵌令中，逐页续放、欲之数；首放即终',
  phases: [{ title: '读' }],
}
// args 由 W930 读料.py 之 --烘 烘入（const A 一行）
/*ARGS*/
const S = {type:'object', properties:{
  pages:{type:'array', items:{type:'object', properties:{
    page:{type:'integer'}, go:{type:'string', enum:['续','放']}, desire:{type:'integer', minimum:0, maximum:10},
    line:{type:'string', description:'本页最记之一句（原句）＋一个感受词；无则空'}}, required:['page','go','desire','line']}},
  next:{type:'string', enum:['翻','不翻','已放'], description:'读完全部页後是否立刻翻开下一章；中途已放者填已放'},
  final_desire:{type:'integer', minimum:0, maximum:10, description:'读到最後一页（或放下之页）时续读之欲'},
  anchor:{type:'string', enum:['远逊','略逊','相当','胜'], description:'较你所读过之同类头部作品之开篇'},
  weak:{type:'string', description:'最想跳过之一处（原句）；无则空'}}, required:['pages','next','final_desire','anchor','weak']}
const 文 = A.pages.map((p, i) => `【第${i + 1}页】\n${p}`).join('\n\n')
phase('读')
const r = await parallel(A.seats.map(s => () => agent(
`你是一位读者：${s.persona}。你手上还有三十部同类小说，只读得完其中几部。下面是一部新小说之开头（约一万五千字，分页）。
规矩：⛔调用任何工具（⛔读档、⛔搜索、⛔命令）——只读下面之文，读毕直接交结构化之答。
逐页读：每页读完答「续」或「放」与续读之欲（0—10）；某页答了「放」，即在该页停止，其後之页⛔再答、next 填「已放」。读完全部页者答 next（翻／不翻）。只交产出。

${文}`, {label: `${A.tag}·${s.label}`, phase: '读', schema: S})))
return r

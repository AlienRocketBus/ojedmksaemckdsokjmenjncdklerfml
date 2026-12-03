export const meta = {
  name: 'W930-shenshi',
  description: 'W930 环3·审之三式：①固定十章二席 ②连审一席 ③分层（字句层二席、闭环层一席）——同一副本',
  phases: [{ title: '审' }],
}
const 卷 = args.卷
const S = {type:'object', properties:{issues:{type:'array', items:{type:'object', properties:{
  ch:{type:'integer'}, quote:{type:'string', description:'稿中逐字之句'}, problem:{type:'string'},
  layer:{type:'string', enum:['字句','物件日期','因果伏笔']}, against:{type:'string', description:'与之相抵之章与句（若有）'}},
  required:['ch','quote','problem','layer','against']}}}, required:['issues']}
const 层令 = {
  全: '审三层：字句（错字、同音之误、病句、称谓之错、数字之笔误）；物件日期（物件之去向、谁拿着什么、日子时辰天数距离与前文相抵）；因果伏笔（人物知其不该知、因果倒置、伏笔前後相抵、动机之断）。',
  字: '只审字句一层：错字、同音之误、病句、人称称谓之错、数字之笔误。',
  环: '只审闭环一层：物件日期（物件之去向、谁拿着什么、日子时辰天数距离与前文相抵）与因果伏笔（人物知其不该知、因果倒置、伏笔前後相抵、动机之断）。',
}
const 令 = (起, 止, 层) => `你是《镇冢秘术》之审稿者（只读·⛔改任何档·⛔git）。所审：第${起}—${止}章之稿，在 \`${卷}/<章号两位>.md\`（如 \`${卷}/${起}.md\`）。
${层令[层]}
可查：\`设定/00_镇冢秘术_唯一总圣经.md\`、\`设定/canon事实库.json\`、\`设定/人物状态册.json\`、第1—10章之正文（\`正文/\` 之第一章至第十章）。⛔读 \`正文/\` 第十一至第三十章、\`版本/\`、\`设定/书脑/\` 之正文索引——本审之稿以所给之档为准。
每处交 ch、quote（稿中逐字）、problem、layer、against。只报真错；无即空、⛔凑。只交结构化之答。`
const 席 = [
  ['①固定·11-20', 11, 20, '全'], ['①固定·21-30', 21, 30, '全'],
  ['②连审·11-30', 11, 30, '全'],
  ['③字句·11-20', 11, 20, '字'], ['③字句·21-30', 21, 30, '字'], ['③闭环·11-30', 11, 30, '环'],
]
phase('审')
const r = await parallel(席.map(([名, 起, 止, 层]) => () => agent(令(起, 止, 层), {label: `审·${名}`, phase: '审', schema: S})))
return Object.fromEntries(席.map(([名], i) => [名, r[i]]))

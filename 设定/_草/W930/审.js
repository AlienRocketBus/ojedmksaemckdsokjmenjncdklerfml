export const meta = {
  name: 'W930-luoji',
  description: 'W930 环2·二 逻辑审：三席各持共料之守锚与 canon 验一法之胜稿（犯锚、犯 canon、假钩一票否决）',
  phases: [{ title: '审' }],
}
/*ARGS*/
const S = {type:'object', properties:{
  veto:{type:'boolean', description:'犯守锚／犯第4章以後之 canon／假钩，任一为真即 true'},
  fatal:{type:'array', items:{type:'object', properties:{
    kind:{type:'string', enum:['犯锚','犯canon','假钩']}, where:{type:'string'}, draft:{type:'string'}, evidence:{type:'string'}},
    required:['kind','where','draft','evidence']}},
  fixable:{type:'array', description:'非致命、可一字一句修之客观之错（逻辑、物件、时序、称谓）', items:{type:'object', properties:{
    where:{type:'string'}, draft:{type:'string'}, problem:{type:'string'}, fix:{type:'string'}}, required:['where','draft','problem','fix']}},
  checks:{type:'array', description:'须核之点逐条之判', items:{type:'object', properties:{
    point:{type:'string'}, verdict:{type:'string', enum:['合','可修','致命']}, evidence:{type:'string'}}, required:['point','verdict','evidence']}},
  bone:{type:'object', description:'骨病之治之计（与原稿比）', properties:{
    hard:{type:'integer', description:'原稿第1—3章该答而未答（或答得软）之处，本稿补成硬答之数'},
    pulls:{type:'integer', description:'本稿第1—3章内实现之拉力之股数（悬念、危险、情感、谜物等各算一股，至多九）'},
    cut:{type:'integer', description:'原稿之复述、自我辩白、解释之段，本稿删去或压去之处数'},
    note:{type:'string'}}, required:['hard','pulls','cut','note']},
  orig_errors:{type:'array', description:'原稿第1—3章之客观之错（本稿已改者），供「只修错」之单', items:{type:'object', properties:{
    line:{type:'string'}, problem:{type:'string'}, fix:{type:'string'}}, required:['line','problem','fix']}},
  summary:{type:'string'}}, required:['veto','fatal','fixable','checks','bone','orig_errors','summary']}
const 令 = (名, 点) => `你是《镇冢秘术》之逻辑审（只读·⛔改任何档·⛔git）。所审：一份第1—3章之改稿 \`设定/_草/W930/稿/${名}.md\`（其作者之动锚说明在 \`设定/_草/W930/稿/${名}_动锚.md\`，可参看、⛔尽信）。
料：\`设定/_草/W930/共料_第1-3章.md\`——「一」原稿全文带行号；「五」守锚（被全书明引之句）；「六」第4—10章各章首尾十行（改稿必须接得上）；「七」设定线之账。canon 可查 \`设定/00_镇冢秘术_唯一总圣经.md\`、\`设定/canon事实库.json\`、\`设定/人物状态册.json\`、\`设定/全书记忆/\`、\`正文/\` 第4章以後之文（以 grep 查词、⛔通读）。
一票否决只三种：①犯锚——守锚所列之句被删、被改得与其下游之引对不上（改字而下游所引之意仍立者⛔算犯）；②犯 canon——与第4章以後之正文或圣经已定之事相抵（新添之细节若後文从未提、亦不相抵，⛔算犯，记入 checks）；③假钩——章末之钩被下一章开头即拆、或第3章之末接不上第4章之首。
须核之点（逐条判於 checks）：
${点.map((p, i) => `${i + 1}. ${p}`).join('\n')}
另：自行通查全稿之物件去向、时序、称谓、人物所知之时序。再计骨病之治（bone）；并列原稿第1—3章之客观之错而本稿改对者（orig_errors，引原稿行号）。致命须有原文之证（稿之句＋所抵之句与其出处）。无即空，⛔凑。只交结构化之答。`
const 共点 = ['第3章末与第4章首十行之接续（灯之坠、地名、血图之手）', '守锚之句逐条：动锚说明所列之改，下游之引是否仍立', '新添之设定（年岁、亲属、地名、能力之说）是否与圣经与後文相抵']
const 诸 = [
  ['甲_二', ['「隔上不知多少辈，才出这么一个」与圣经「钥」之裁（偶发、爷爷父亲两代皆无）', '「二十年前……我三岁，我爹我娘就是那年没的」与年表、全书记忆', '第1章「小名」改「名字」、「衍娃子」之称谓於後文', '「出了殡你就走」与第4章尾「今夜你先上去，回灵堂，守着你爷爷」']],
  ['乙_三', ['「白天，我进不得这个门」——後文有无交代、是否相抵', '老头说「烫了，叫你回来，没叫你下来」——是否提前碰到「谁教前半句」之悬线（FS07 类，须留空者）', '「柏冢就在这道塬上」与圣经之地理', '玉揣兜里、老头只看兜不问，与第4章「凭什么他知道是合上」之接', '老头挂灯不找钉、一身雪，与後文老头之行踪']],
  ['丙_二', ['地名写作「柏冢」——原稿通篇只说「那个地名」；核圣经与人物链此地名之正名、第4章开头之「那地名」是否仍接', '「二十年前我三岁，爹娘那年没的」与年表、全书记忆、老头之年', '「我」对老头说玉「没带」之谎——与第4章以後玉之明暗（老头何时知玉在「我」手）', '守锚 3:147 删去「绝望」半句、3:111/3:115/3:121 台词口语化——下游之引是否仍立']],
]
phase('审')
const r = await parallel(诸.map(([名, 点]) => () => agent(令(名, [...共点, ...点]), {label: `审·${名}`, phase: '审', schema: S})))
return Object.fromEntries(诸.map(([名], i) => [名, r[i]]))

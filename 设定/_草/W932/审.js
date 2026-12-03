export const meta = {
  name: 'W932-shen',
  description: 'W932 环4 逻辑审：乙修 二新席（携约单全本），三席各持共料之守锚与 canon 验一法之胜稿（犯锚、犯 canon、假钩一票否决）',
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
const 令 = (名, 点) => `你是《镇冢秘术》之逻辑审（只读·⛔改任何档·⛔git）。所审：一份第1—3章之改稿 \`设定/_草/W932/稿/${名}.md\`（其底为 \`设定/_草/W930/稿/乙_三.md\`，其动锚说明在 \`设定/_草/W930/稿/乙_三_动锚.md\`·可参看、⛔尽信；W932 之删见 \`设定/_草/W932/修乙.py\`）。
料：\`设定/_草/W930/共料_第1-3章.md\`——「一」原稿全文带行号；「五」守锚（被全书明引之句）；「六」第4—10章各章首尾十行（改稿必须接得上）；「七」设定线之账；**约单 \`设定/_草/W932/约_第1-3章.md\`**（後揭、称谓之独、年月之锚〔殡在年头上·W932 判据0〕、地理之距、物之形、预示之禁、canon 之禁）——逐项核。canon 可查 \`设定/00_镇冢秘术_唯一总圣经.md\`、\`设定/canon事实库.json\`、\`设定/人物状态册.json\`、\`设定/全书记忆/\`、\`正文/\` 第4章以後之文（以 grep 查词、⛔通读）。
一票否决只三种：①犯锚——守锚所列之句被删、被改得与其下游之引对不上（改字而下游所引之意仍立者⛔算犯）；②犯 canon——与第4章以後之正文或圣经已定之事相抵（新添之细节若後文从未提、亦不相抵，⛔算犯，记入 checks）；③假钩——章末之钩被下一章开头即拆、或第3章之末接不上第4章之首。
须核之点（逐条判於 checks）：
${点.map((p, i) => `${i + 1}. ${p}`).join('\n')}
另：自行通查全稿之物件去向、时序、称谓、人物所知之时序。再计骨病之治（bone）；并列原稿第1—3章之客观之错而本稿改对者（orig_errors，引原稿行号）。致命须有原文之证（稿之句＋所抵之句与其出处）。无即空，⛔凑。只交结构化之答。`
const 共点 = ['第3章末与第4章首十行之接续（灯之坠、地名、血图之手）', '守锚之句逐条：动锚说明所列之改，下游之引是否仍立', '新添之设定（年岁、亲属、地名、能力之说）是否与圣经与後文相抵']
const 补点 = ['第4章以後才揭之事有无提前揭出——以约单「二 後揭之单」与 grep 正文/ 逐项核', '「这是你苏家血脉里，一辈一辈传下来的本事……数不清多少代」与圣经「钥」之裁（偶发、爷爷父亲两代俱无·圣经:1480、2781）', '老头「烫了，叫你回来。没叫你下来」与「谁教前半句」之悬线（FS07 类须留空者）', '「白天，我进不得这个门」——後文有无交代、是否相抵', '修处之上下文（修乙.py 十替）是否通顺、有无回指之断']
const 诸 = ['乙修']
phase('审')
const r = await parallel(诸.flatMap(名 => [0, 1].map(k => () => agent(令(名, [...共点, ...补点]), {label: `审·${名}·${k + 1}`, phase: '审', schema: S}))))
return Object.fromEntries(诸.map((名, i) => [名, [r[2 * i], r[2 * i + 1]]]))

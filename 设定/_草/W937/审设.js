export const meta = {
  name: 'W937-shenshe',
  description: 'W937 设定之审与升级：四审席异角→二攻者→裁一席，出设定升级案',
  phases: [{ title: '审' }, { title: '攻' }, { title: '裁' }],
}
const 料 = `料（只读·⛔改档·⛔git）：
- 总设定：\`设定/00_镇冢秘术_唯一总圣经.md\`（3.4MB·按节读、⛔通读）：以 \`grep -n '^## ' 设定/00_镇冢秘术_唯一总圣经.md\` 取节之行号，重点读「一、这本书到底讲什么」「三、世界的底层机制」「四、望气与古玉」「六、四脉」「七、人物唯一档案」「八、两条旧案之夜」「十、时间线」「十二之补、九站总蓝图」「十二之补三、按卷知情阶梯」「十六、唯一终局校验句」「全书之约」。
- 全书之剧情：\`设定/全书记忆/剧情全图.md\`（一眼与开环之账）；\`python3 工具/书脑.py 章 N\` 取任一章之要；\`设定/书脑/设定线之账.md\`；\`设定/大问挂账.md\`；\`设定/全书记忆/悬线.md\`。
- 读者之实：\`设定/_草/W934/读者之声_数.md\`（前三章新读者何处放、何处想跳之数）。
⛔读 设定/方案/、设定/00_作者常令_不停之律.md。`
const 要 = `作者之愿（1203）：《镇冢秘术》要成中国第一、最好看的小说；二稿即大重写——剧情不行即毁而重造，设定不好亦可毁而重造，造出更好、更吸引人的设定；全书须成绝对完美之逻辑闭环；前三十章（尤前三章）要让读者一口气读完、沉沦其中、产生共鸣。设定只为好看服务：一条设定若令书更难懂、更拖、更不信、更不动人，即是病。`
const 案S = {type:'object', properties:{
  ills:{type:'array', items:{type:'object', properties:{
    what:{type:'string'}, evidence:{type:'string', description:'圣经节:行 或 正文章:行'}, reader:{type:'string', description:'读者读得到之害'}}, required:['what','evidence','reader']}},
  upgrades:{type:'array', items:{type:'object', properties:{
    id:{type:'string'}, change:{type:'string', description:'改什么（留／升／毁而重造之何档）'}, gain:{type:'string', description:'读者多得了什么'},
    touches:{type:'string', description:'所动之圣经节与正文章段、悬线'}, loop:{type:'string', description:'全书闭环之查：前後何处须随改、有无新漏'}, first30:{type:'boolean', description:'前三十章须先用否'}},
    required:['id','change','gain','touches','loop','first30']}},
  summary:{type:'string'}}, required:['ills','upgrades','summary']}
const 角 = [
  ['吸引', '吸引与新意：哪些设定陈旧、平、难懂、拖，哪些可升为读者一见即被抓住之奇想；世界之机与主角之能是否够新、够狠、够有代价'],
  ['闭环', '全书逻辑闭环：设定之间、设定与已写之事（1—510）之间之抵、漏、因果之断、动机之虚；终局能否由设定必然推出'],
  ['前三十', '前三十章之钩与设定之配合：读者在第1—30章须知、须疑、须怕之物是否由设定撑起；按卷知情阶梯是否令前三十章有足够之揭与新悬'],
  ['主题', '终局与主题之力：此书要让读者在合上书时得到什么；主角之弧、牺牲与选择是否由设定逼出；情感之核（爷爷、老头、血脉）是否够动人'],
]
phase('审')
const 审 = await parallel(角.map(([名, 文]) => () => agent(`你是《镇冢秘术》之设定审席·${名}（全中国最顶尖之小说设定家与编辑）。${要}
你之角：${文}。
${料}
交：ills（真病·每条带证与读者之害；无即空、⛔凑）与 upgrades（升级之案·每案书改什么、读者多得了什么、所动、闭环之查、前三十章须先用否）。只交结构化之答。`, {label: `审·${名}`, phase: '审', schema: 案S})))
const 合 = JSON.stringify(角.map(([名], i) => ({角: 名, ...(审[i] || {})})), null, 1)
const 攻S = {type:'object', properties:{
  verdicts:{type:'array', items:{type:'object', properties:{id:{type:'string'}, keep:{type:'boolean'}, why:{type:'string'}}, required:['id','keep','why']}},
  missed:{type:'array', items:{type:'string'}, description:'四席所漏之真病或更好之案'}}, required:['verdicts','missed']}
phase('攻')
const 攻 = await parallel([
  ['闭环之攻', '逐案驳其伤全书闭环、与已写之事相抵而⛔可补、或为改而改者'],
  ['好看之攻', '逐案驳其⛔令书更好看（更难懂、更拖、更俗、更不信）者；补漏审之真病与更好之案'],
].map(([名, 文]) => () => agent(`你是《镇冢秘术》设定升级之攻者·${名}（只读·⛔改档·⛔git）。${要}
四审席之果：
${合}
${料}
${文}。只交结构化之答。`, {label: `攻·${名}`, phase: '攻', schema: 攻S})))
phase('裁')
const 裁 = await agent(`你裁《镇冢秘术》之设定升级（只读·⛔改档·⛔git）。${要}
四审席之果：
${合}
二攻者：
${JSON.stringify(攻, null, 1)}
${料}
逐案判取／弃（书由·驳须有据）；同案异席取其更好者；攻者所补之漏亦裁之。出《设定升级案》之全文（markdown）：①总判（此书之设定最大之三病与最大之三升）；②取之案逐条（改什么、读者之得、所动之圣经节与正文章段、闭环之查、前三十章先用否、序）；③弃之案与由；④前三十章所须之设定之约（给 W935 前三十章之重写之写席）。只交全文。`, {label: '裁·设定', phase: '裁', schema: {type:'object', properties:{text:{type:'string'}}, required:['text']}})
return {审, 攻, 案: 裁 && 裁.text}

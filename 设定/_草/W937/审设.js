export const meta = {
  name: 'W937-shenshe',
  description: 'W937 设定之审：四审席异角（闭环先行）→二攻者；裁另 Run（审攻之果先经零 token 之证验）',
  phases: [{ title: '审' }, { title: '攻' }],
}
// args: {W:'W937', 只?: ['闭环']}——只者只跑所列之席（先一量费、再以 resumeFromRunId 续全）
const 草 = '设定/_草/W937/'
const 料 = (角) => `料（只读·⛔改档·⛔git·⛔读 设定/方案/ 与 设定/00_作者常令_不停之律.md）：
- 先读 \`${草}料_${角}.md\`（你角之分料），再读 \`${草}料_核.md\`（诸席共读·「现行之准」与覆节、剧情庭之裁俱在此）；答之 summary 首句抄「现行之准」之要（以示读之）。二档逾 Read 一回之量者分页读。
- 二档已切好、长行已折；圣经原档 3.4MB ⛔通读，要查只许 \`grep -n\`；设定线之账、大问挂账、悬线、剧情全图⛔通读，只许 grep 或经 \`python3 工具/书脑.py 问／引／线料／约\` 取片。
- 读量之顶：二料档之外，另读⛔逾三万字。`
const 要 = `作者之愿（1203）：《镇冢秘术》要成中国第一、最好看的小说——此为唯一之的，一切设定只为它所用（八大主义之虫洞＝择最能成此的之法、完美＝读者读得到之处⛔妥协、拒错＝已裁已废之事⛔复犯）。二稿即大重写：剧情不行即毁而重造，设定不好亦可毁而重造；全书须成绝对完美之逻辑闭环；前三十章——尤第1—3章——要让读者一口气读完、沉沦其中、产生共鸣。一条设定若令书更难懂、更拖、更不信、更不动人，即是病。凡案触圣经「十四、禁止复活的废案」或废案墓地之项，须书「为何今可复活」。`
const 案S = {type:'object', properties:{
  ills:{type:'array', items:{type:'object', properties:{
    what:{type:'string'}, evidence:{type:'string', description:'源只四：圣经:行、正文/档.md:行、二稿/档.md:行、设定/档.md:行（可多条，以；隔），每条须带「」引该行之原字 ≥3；书脑之摘⛔充证'}, reader:{type:'string', description:'读者读得到之害'}}, required:['what','evidence','reader']}},
  upgrades:{type:'array', items:{type:'object', properties:{
    change:{type:'string', description:'改什么；档：留／升／毁而重造'}, basis:{type:'string', description:'所据：本答 ills 之序（如 ills#2），或自带之证（格同 evidence）'}, gain:{type:'string', description:'读者多得了什么'},
    touches:{type:'string', description:'所动之圣经节与正文章段、悬线——章号须由 书脑 问／引 实查所得并带命令'},
    loop:{type:'string', description:'全书闭环之查：前後何处须随改、有无新漏'},
    rewrite_scope:{type:'string', description:'所须改之章数之估；触终局庭_510 之锁否'},
    chapters:{type:'array', items:{type:'integer'}, description:'[起,止]：读者首知或首疑此设定之章；⛔涉前三十即 []'},
    first3:{type:'boolean', description:'第1—3章须先用否'},
    opening_dep:{type:'string', enum:['依赖旧开篇','与开篇骨无关'], description:'此案是否依原第1—30章之事而立'}},
    required:['change','basis','gain','touches','loop','rewrite_scope','chapters','first3','opening_dep']}},
  summary:{type:'string'}}, required:['ills','upgrades','summary']}
const 角 = [
  ['闭环', '全书逻辑闭环：设定之间、设定与已写之事（1—510）之间之抵、漏、因果之断、动机之虚；终局能否由设定必然推出'],
  ['吸引', '吸引与新意：哪些设定陈旧、平、难懂、拖，哪些可升为读者一见即被抓住之奇想；世界之机与主角之能是否够新、够狠、够有代价'],
  ['前三十', '前三十章之钩与设定之配合——所审为「设定能否撑起任一好骨」（W934 正并行重造第1—30章之骨，你看不到；案须与具体之骨解耦：写成读者须知、须疑、须怕之物与揭示之阶，⛔写章内之事）。先审第1—3章须由设定撑起之第一奇、第一怕、第一共鸣，然後第4—30章；按卷知情阶梯是否令前三十章有足够之揭与新悬'],
  ['人物', '主题、人物与共鸣：主角之欲与痛、读者站在谁身边、每一要人第一次登场能否让人记住；主角之弧、牺牲与选择是否由设定逼出；情感之核（爷爷、老头、血脉）是否够动人；合上书时读者得到什么'],
]
const 只 = (args && args.只) || null
const 用 = 角.filter(([名]) => !只 || 只.includes(名))
const 审一 = ([名, 文]) => agent(`你是《镇冢秘术》之设定审席·${名}（全中国最顶尖之小说设定家与编辑）。${要}
你之角：${文}。
${料(名)}
交：ills（真病·每条带证与读者之害；无即空、⛔凑）与 upgrades（升级之案）。只交结构化之答。`, {label: `审·${名}`, phase: '审', schema: 案S})
phase('审')
const 首 = await 审一(用[0])
const 余 = await parallel(用.slice(1).map(x => () => 审一(x)))
const 审 = [首, ...余]
const 合 = 用.map(([名], i) => 审[i]
  ? {角: 名, ills: 审[i].ills, summary: 审[i].summary, upgrades: (审[i].upgrades || []).map((u, k) => ({id: `${名}-${k + 1}`, ...u}))}
  : {角: 名, 缺: true})
if (只) return {审: 合, 攻: null, 只}
const 攻S = {type:'object', properties:{
  verdicts:{type:'array', items:{type:'object', properties:{id:{type:'string', description:'须用「角名-序」之格，如 吸引-1'}, keep:{type:'boolean'}, why:{type:'string'}}, required:['id','keep','why']}},
  missed:{type:'array', items:{type:'object', properties:{what:{type:'string'}, evidence:{type:'string', description:'格同审席之 evidence'}}, required:['what','evidence']}, description:'四席所漏之真病或更好之案'}}, required:['verdicts','missed']}
phase('攻')
const 攻 = await parallel([
  ['闭环之攻', '闭环', '逐案驳其伤全书闭环、与已写之事或已裁之题（料_核 之覆节与剧情庭之裁）相抵而⛔可补、复活废案而无由、或为改而改者'],
  ['好看之攻', '吸引', `人物之查 grep ${草}料_人物.md、前三十之查 grep ${草}料_前三十.md；逐案驳其⛔令书更好看（更难懂、更拖、更俗、更不信、更不动人）者；补漏审之真病与更好之案`],
].map(([名, 料角, 文]) => () => agent(`你是《镇冢秘术》设定升级之攻者·${名}（只读·⛔改档·⛔git）。${要}
四审席之果（缺:true 者係该席未交）：
${JSON.stringify(合, null, 1)}
${料(料角)}
${文}。只交结构化之答。`, {label: `攻·${名}`, phase: '攻', schema: 攻S})))
return {审: 合, 攻}

export const meta = {
  name: 'W939-cai',
  description: 'W939 裁：以读者之选为主、攻之驳为辅，择胜纲并嫁接诸席之长，出全书新纲；裁後二攻复核',
  phases: [{ title: '裁' }, { title: '复核' }],
}
// args: {W:'W939', 胜:'二'}——胜由 判.py 机算；果档 设定/_草/W939/构_果.json
const 料 = `料：\`设定/_草/W939/构_果.json\`（五席之全书架构、现书之对照、读者之排与弃书之处、二攻之驳与分）；\`设定/_草/W939/判_印.txt\`（判.py 之机算：Borda、SE、胜原、分项）；\`设定/_草/W939/全书料.md\`（只许 grep）。⛔改任何档、⛔git。`
const 愿 = `作者之愿（1203）：《镇冢秘术》要成中国第一、最好看的小说；二稿从头到尾重写；整本书读者一口气追到底；谜每卷兑现、⛔吊没胃口；逻辑闭环、紧凑、连贯、人物动人；鼎、不死药、长生、秦始皇、玄微、赵阙、骊山、九鼎之罪八项俱上页（⛔压在第 100 章後首见）、反派以名与面与主角当面。`
const 纲S = {type:'object', properties:{
  text:{type:'string', description:'《全书新纲》全文 markdown：①总判（胜者与其由、嫁接之物逐条注所自）；②全书之卷（每卷之章段、许诺、经过、兑现、新谜）；③揭示之阶（八项与诸真相：首上页之章、兑现之章、借何场面）；④反派之弧（现身、当面诸场、骊山终局逐拍）；⑤主角之钟；⑥第1—30章逐章之拍与钩；⑦现书可取之场面与句；⑧与 W937 设定升级案之合与抵（逐条）；⑨重写之序与费时之估'},
  ladder:{type:'array', items:{type:'object', properties:{term:{type:'string'}, first_on_page:{type:'integer'}, payoff_ch:{type:'integer'}, how:{type:'string'}}, required:['term','first_on_page','payoff_ch','how']}},
  volumes:{type:'array', items:{type:'object', properties:{name:{type:'string'}, chapters:{type:'array', items:{type:'integer'}}, promise:{type:'string'}, payoff:{type:'string'}, new_mystery:{type:'string'}}, required:['name','chapters','promise','payoff','new_mystery']}}},
  required:['text','ladder','volumes']}
phase('裁')
const 纲 = await agent(`你裁《镇冢秘术》之全书新纲。${愿}
${料}
法（书死）：胜者＝${(args && args.胜) || '判_印.txt 所书之胜'}（读者 Borda 第一、并列以攻分定）。胜者之骨⛔大改；他席之长可嫁接（逐条注所自）；胜者之致命之病（二攻所书）须於本纲中治——治不了即书明，交主环改取次者。八项须俱在 ladder，首上页俱 ≤100。只交结构化之答。`,
  {label: '裁·纲', phase: '裁', schema: 纲S, model: 'fable', effort: 'xhigh'})
if (!纲) return {纲: null, 复核: null}
const 核S = {type:'object', properties:{fatal:{type:'array', items:{type:'string'}}, verdict:{type:'string', enum:['可施','须补']}}, required:['fatal','verdict']}
phase('复核')
const 复核 = await parallel([
  ['闭环', '查此新纲自身之因果闭环、动机之实、与世界之机（圣经三之律）之抵；八项是否俱上页 ≤100、反派是否以名与面当面'],
  ['弃书', '查读者会在何卷何处放下：吊没胃口、水段、兑现太迟、断层'],
].map(([名, 文]) => () => agent(`你是《镇冢秘术》全书新纲之复核者·${名}（只读）。${愿}
新纲：
${纲.text}
${文}。只列致命之病（无即空、⛔凑）。只交结构化之答。`, {label: `复核·${名}`, phase: '复核', schema: 核S})))
return {纲, 复核}

export const meta = {
  name: 'W939-cai',
  description: 'W939 裁：以读者之选为主、攻之驳为辅，择胜纲并嫁接诸席之长，出全书新纲；裁後二攻复核',
  phases: [{ title: '裁' }, { title: '复核' }],
}
// args: {W:'W939', 胜:'二'}——胜由 判.py 机算；果档 设定/_草/W939/构_果.json
const 料 = `料：\`设定/_草/W939/构_果.json\`（五席之全书架构、现书之对照、读者之排与弃书之处、二攻之驳与分）；\`设定/_草/W939/判_印.txt\`（判.py 之机算：Borda、SE、胜原、分项）；\`设定/_草/W939/全书料.md\`（只许 grep）。⛔改任何档、⛔git。`
const 愿 = `作者之愿（1203）：《镇冢秘术》要成中国第一、最好看的小说；二稿从头到尾重写；整本书读者一口气追到底；谜每卷兑现、⛔吊没胃口；逻辑闭环、紧凑、连贯、人物动人；鼎、不死药、长生、秦始皇、玄微、赵阙、骊山、九鼎之罪八项俱上页（⛔压在第 100 章後首见）、反派以名与面与主角当面。`
const 纲S = {type:'object', properties:{
  text:{type:'string', description:'《全书新纲》全文 markdown：①总判（胜者与其由、嫁接之物逐条注所自）；②全书之卷（每卷之章段、许诺、经过、兑现、新谜）；③揭示之阶（八项与诸真相：首上页之章、兑现之章、借何场面）；④反派之弧（现身、当面诸场、骊山终局逐拍）；⑤主角之钟；⑥第1—30章逐章之拍与钩；⑦现书可取之场面（未核·逐卷方案以脚本定位）；⑧与 W937 设定升级案之合与抵（逐条）；⑨重写之序（作者 1203 令：以十章为一整体而写——全书依新纲分为十章之单元，每单元之拍、钩、设定之约与上下单元之交接）与全书重写总费之区间（据费账：一稿每章均 $77；新写法目标每章 ≤$10；书 Opus 执笔与 Fable 执笔各一估）；⑩圣经与 W937 之改单（逐条：原要点、改为何、由——作者 1203 令：旧书之优质设定⛔扔，此番主在写好；设定之核照旧，改一条须有足由，无足由即照旧；改单落地前逐卷重写⛔开）'},
  outline:{type:'string', description:'新纲之读者大纲（5000—6000 字·按卷：许诺、经过、兑现、新谜·每卷首注章段·⛔自评）——供裁後盲读'},
  ladder:{type:'array', items:{type:'object', properties:{term:{type:'string'}, first_on_page:{type:'integer'}, payoff_ch:{type:'integer'}, how:{type:'string'}}, required:['term','first_on_page','payoff_ch','how']}},
  volumes:{type:'array', items:{type:'object', properties:{name:{type:'string'}, chapters:{type:'array', items:{type:'integer'}}, promise:{type:'string'}, payoff:{type:'string'}, new_mystery:{type:'string'}}, required:['name','chapters','promise','payoff','new_mystery']}}},
  required:['text','outline','ladder','volumes']}
phase('裁')
const 纲 = await agent(`你裁《镇冢秘术》之全书新纲。${愿}
${料}
法（书死）：胜者＝${(args && args.胜) || '判_印.txt 所书之胜'}（其全纲在 构_果.json 之「构」中 席＝该号者）（读者 Borda 第一、并列以攻分定）。胜者之骨⛔大改；他席之长可嫁接（逐条注所自）；胜者之致命之病（二攻所书）须於本纲中治——治不了即书明，交主环改取次者。八项须俱在 ladder，首上页俱 ≤100。只交结构化之答。`,
  {label: '裁·纲', phase: '裁', schema: 纲S, model: 'fable', effort: 'xhigh'})
if (!纲) return {纲: null, 复核: null}
if (!(args && args.胜纲)) return {纲, 复核: null, 盲: null}   // 段一：只裁；盲读与复核由 设定/_草/W939/盲.js 另跑（读档、免大参）
const 核S = {type:'object', properties:{fatal:{type:'array', items:{type:'string'}}, verdict:{type:'string', enum:['可施','须补']}}, required:['fatal','verdict']}
phase('复核')
// 裁後之小盲读（预审 wf_ee18df65-f97 之防）：八席 Opus 读「裁後新纲、胜者原纲、现书」三本（序轮转），新纲须⛔输胜者且胜现书
const 三 = [['新', 纲.outline], ['胜', (args && args.胜纲) || ''], ['原', (args && args.原纲) || '']].filter(([, s]) => s)
const 号 = ['本一', '本二', '本三'].slice(0, 三.length)
const 盲 = parallel(Array.from({length: 8}, (_, k) => () => {
  const 转 = 三.map((_, i) => 三[(i + k) % 三.length])
  return agent(`下面是${三.length}部长篇悬疑小说之全书剧情大纲（去名）。其中几部是同一故事之不同写法，请各当作独立之书而判。\n\n${转.map(([, s], i) => `〈${号[i]}〉\n${s}`).join('\n\n')}\n\n——你是一位挑剔的网文老读者。你只会一口气追到底的是哪一部？规矩：⛔调用任何工具，读毕直接交结构化之答。`,
    {label: `盲·${k + 1}`, phase: '复核', model: 'opus', schema: {type:'object', properties:{rank:{type:'array', items:{type:'string', enum: 号}, minItems: 号.length, maxItems: 号.length, uniqueItems: true}, why:{type:'string'}}, required:['rank','why']}})
    .then(r => r && ({...r, 序: r.rank.map(h => 转[号.indexOf(h)][0])}))
}))
const 复核P = parallel([
  ['闭环', '查此新纲自身之因果闭环、动机之实、与世界之机（圣经三之律）之抵；八项是否俱上页 ≤100、反派是否以名与面当面'],
  ['弃书', '查读者会在何卷何处放下：吊没胃口、水段、兑现太迟、断层'],
].map(([名, 文]) => () => agent(`你是《镇冢秘术》全书新纲之复核者·${名}（只读）。${愿}
新纲：
${纲.text}
${文}。只列致命之病（无即空、⛔凑）。只交结构化之答。`, {label: `复核·${名}`, phase: '复核', schema: 核S, model: 'opus'})))
const [复核, 盲果] = await Promise.all([复核P, 盲])
return {纲, 复核, 盲: 盲果}

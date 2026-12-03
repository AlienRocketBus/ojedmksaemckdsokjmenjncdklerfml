export const meta = {
  name: 'W939-mang',
  description: 'W939 裁後之小盲读（八席读三档：裁後新纲、胜者原纲、现书）＋二席复核',
  phases: [{ title: '盲' }, { title: '复核' }],
}
// 三档由主环零 token 写於 设定/_草/W939/盲/（甲、乙、丙 之配於 配.json，读者⛔知）
const 号 = ['甲', '乙', '丙']
const S = {type:'object', properties:{rank:{type:'array', items:{type:'string', enum: 号}, minItems: 3, maxItems: 3, uniqueItems: true}, drop_at:{type:'string'}, why:{type:'string'}}, required:['rank','drop_at','why']}
const 型 = ['读了十多年盗墓与民俗悬疑网文的老读者，挑剔、没耐心', '每天在手机上追更网文的读者，图爽、图钩子', '常读严肃文学的读者，看重人物与情感', '眼光最挑、弃书最快的读者']
phase('盲')
const 盲 = parallel(Array.from({length: 8}, (_, k) => () => {
  const 序 = [0, 1, 2].map(i => 号[(i + k) % 3])
  return agent(`读以下三档（各一部长篇悬疑小说之全书剧情大纲，去名；其中几部是同一故事之不同写法，请各当作独立之书而判），依此序读：${序.map(h => '`设定/_草/W939/盲/' + h + '.md`').join('、')}。只读此三档，⛔读他档。你是一位读者：${型[k % 4]}。假如这三部都已写成，你只会一口气追到底的是哪一部？rank：从最会追到底到最不会；drop_at：其余二部你会在哪一卷放下；why：第一名凭哪几处胜你。只交结构化之答。`,
    {label: `盲·${k + 1}`, phase: '盲', schema: S, model: 'opus'})
}))
const 核S = {type:'object', properties:{fatal:{type:'array', items:{type:'string'}}, verdict:{type:'string', enum:['可施','须补']}}, required:['fatal','verdict']}
phase('复核')
const 复核 = parallel([
  ['闭环', '查此新纲自身之因果闭环、动机之实、与世界之机（圣经三之律·只许 grep 设定/00_镇冢秘术_唯一总圣经.md）之抵；八项（鼎、不死药、长生、秦始皇、玄微、赵阙、骊山、九鼎之罪）是否俱上页 ≤100、反派是否以名与面当面'],
  ['弃书', '查读者会在何卷何处放下：吊没胃口、水段、兑现太迟、断层'],
].map(([名, 文]) => () => agent(`你是《镇冢秘术》全书新纲之复核者·${名}（只读·⛔改档）。读 \`设定/全书新纲_W939.md\`。${文}。只列致命之病（无即空、⛔凑）。只交结构化之答。`, {label: `复核·${名}`, phase: '复核', schema: 核S, model: 'opus'})))
const [盲果, 复核果] = await Promise.all([盲, 复核])
return {盲: 盲果, 复核: 复核果}

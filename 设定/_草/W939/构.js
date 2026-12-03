export const meta = {
  name: 'W939-gou',
  description: 'W939 全书剧情之重构：五席（Fable 三·Opus 二·xhigh）异纲设计全书之架构＋现书对照→二攻者（闭环、弃书）＋二十四席盲读之选',
  phases: [{ title: '构' }, { title: '攻与读' }],
}
// args: {W:'W939'}
const 料 = `料：先读完 \`设定/_草/W939/全书料.md\` 全档（约七万六千字；以 Read 之 offset 分页读至档尾，⛔只读一部即动笔）。其中有：诊（九站之篇幅、核心之词於正文之首见）、现行之核与诸裁、W937 设定升级案、现书之剧情之脊与开环、读者之声之数。要查圣经他处只许 grep \`设定/00_镇冢秘术_唯一总圣经.md\`。⛔读 设定/方案/、设定/00_作者常令_不停之律.md。⛔改任何档、⛔git。`
const 愿 = `作者之愿（1203·原意）：《镇冢秘术》要成中国第一、最好看的小说——一切只为此。二稿是大重写：剧情不行就彻底淘汰、亲手重写一份最好的剧情；设定可留，不好亦可毁而重造（W937 之升级案已审过，可用可再升）。全书剧情要：逻辑闭环、吸引人、故事情节好、人物细节好、连贯、紧凑——各方面都到最高。钩子与伏笔要吊住读者，但⛔吊到读者没了胃口（如一部火剧隔数年才出第二部，观众早已不在乎）：谜要一卷一卷兑现、兑现时再抛出更大的谜，⛔把好东西都压到最後。作为一整本书，要让读者一口气追到底。没有任何禁字之规（旧日「九鼎、赵阙、玄微」诸永禁词致正文三百七十八章不见一个「鼎」字，此规已废）；描述⛔古怪。造时即满分（⛔指望後修）。二稿＝从头到尾重写：旧 510 章只作场面与句之料，⛔为复用而迁就架构；一稿之诸剧情庭之裁（含终局庭_510、D11、势诸段、0927 D5）只作素材、⛔为约——终局、反派之见面、骊山、长生／不死药之真相俱可重造，翻案⛔须引原裁。八大主义之要：唯一之的为中国第一最好看；虫洞＝择最能成此的之法；完美＝读者读得到之处⛔妥协；进化＝拖累之旧物即废；拒错＝一稿之病（核心之物⛔上页、谜压末卷、一站拖二百章、反派只称「那人」）⛔复犯。硬尺：鼎、不死药、长生、秦始皇、玄微、赵阙、骊山、九鼎之罪 八项俱须上页，⛔压在第 100 章後首见；反派须以名与面现身、与主角当面，⛔只以「那人」代称。`
const 诊之要 = `现书之病（零 token 实查，详见料之「诊」）：510 章、四百零六万字；青溪一站占 212 章（42%）；「鼎」第 344 章方首见，「不死药」「长生」「秦始皇」「玄微」「赵阙」「骊山」正文从未出现——全书最抓人之物全锁在设定里，读者四百万字不知此书讲什么。`
const 纲 = [
  ['一', '紧凑为纲：全书以「⛔一章水」为尺定篇幅——每站只留非有不可之事，篇幅你据此定（书其由）'],
  ['二', '揭示为纲：以「读者何时知道何事」排全书——每卷兑现一个大谜底、同时抛出更大之谜（如 不死药→九鼎→先人之罪→活了两千年之人→骊山），卷即揭之阶'],
  ['三', '人物为纲：以主角之弧与情感之核（爷爷、老头、沈鸢、钱满）为脊——每一卷是一个人之关系之转折，设定之揭随人而来'],
  ['四', '双线为纲：今之九站与二千年前（玄微、赵阙、始皇之陵）之线交替或嵌入——古线每回只揭一层，与今线互为钩'],
  ['五', '自由：你认为最能令读者一口气追到底、合上书久久不忘之全书架构'],
]
const 构S = {type:'object', properties:{
  title:{type:'string', description:'此架构之名（八字内）'},
  length:{type:'string', description:'全书章数与字数之估及其由'},
  volumes:{type:'array', items:{type:'object', properties:{
    name:{type:'string'}, chapters:{type:'array', items:{type:'integer'}, description:'[起,止]'},
    promise:{type:'string', description:'此卷开头许读者什么'}, payoff:{type:'string', description:'此卷末兑现了什么（谜底、情感、胜负）'},
    new_mystery:{type:'string', description:'兑现之时抛出之更大之谜'}, reader_knows:{type:'string', description:'此卷末读者已知之层'}},
    required:['name','chapters','promise','payoff','new_mystery','reader_knows']}},
  clock:{type:'string', description:'主角之生死之钟（或主驱动力）在全书各段之刻度'},
  first30:{type:'string', description:'第1—30章逐章一行（事、钩）'},
  reuse:{type:'string', description:'现书可取之场面（只书场面之述，⛔书章行——你看不到正文；逐卷方案另以脚本定位）'},
  reveal_ladder:{type:'array', items:{type:'object', properties:{term:{type:'string'}, first_on_page:{type:'integer', description:'首次上页之章'}, payoff_ch:{type:'integer', description:'兑现（读者明白其真）之章'}, how:{type:'string', description:'借何场面、谁之口上页'}}, required:['term','first_on_page','payoff_ch','how']}, description:'须覆盖 鼎、不死药、长生、秦始皇、玄微、赵阙、骊山、九鼎之罪 八项，及「地窖古尸是谁」「赵阙为何活两千年」'},
  antagonist_arc:{type:'string', description:'赵阙何章以名与面现身、与主角当面几场（逐场之章与所争）、骊山终局之对决逐拍、他之长生之欲如何在页上说清'},
  rewrite_plan:{type:'string', description:'重写之序（先前三十、前百）与全书之费时之估'},
  why_best:{type:'string', description:'此架构胜过现书与他种架构之处（读者多得了什么）'},
  outline:{type:'string', description:'给读者看之全书剧情大纲（5000—6000 字·白话·按卷写：每卷依次 许诺、经过、兑现、新谜·⛔术语表、⛔自评、⛔与他本比、⛔修辞堆砌）'}},
  required:['title','length','volumes','clock','first30','reuse','reveal_ladder','antagonist_arc','rewrite_plan','why_best','outline']}
phase('构')
const 原P = agent(`你为《镇冢秘术》写「现书之全书剧情大纲」，作盲读之对照（⛔改进、⛔评价——照实写现书 510 章已写之剧情）。料：\`设定/全书记忆/剧情全图.md\` 之「一眼」「① 一页之脊」「⑤ 逐章一行」（只许 grep 与分页读）。照实按卷（九站）写 5000—6000 字之白话大纲：每卷依次 许诺、经过、兑现、新谜；人名、物名照正文所书（正文未书之名⛔添）。⛔改任何档、⛔git。只交结构化之答。`,
  {label: '构·原', phase: '构', schema: {type:'object', properties:{outline:{type:'string'}}, required:['outline']}})
const 构P = parallel(纲.map(([名, 文]) => () => agent(`你是《镇冢秘术》全书剧情之总设计·席${名}——全中国最顶尖之小说家与故事架构师。五席各领一纲、互不见稿；末由读者盲选、攻者驳之。
${愿}
${诊之要}
你之纲：**${文}**。
${料}
设计一份全新之全书剧情架构（不受现书 510 章之章段所缚；终局之事实与主题照现行之核，或书明其改与由）。交前以满分之尺自审，任一项不满即重写：①第1章即给读者全书最大之许诺；②每卷有兑现、⛔吊没胃口；③因果闭环、动机实；④⛔一段水；⑤人物令人共鸣、记得住；⑥终局必然而动人。只交结构化之答。`,
  {label: `构·${名}·${['二', '四', '五'].includes(名) ? 'F' : 'O'}`, phase: '构', schema: 构S, model: ['二', '四', '五'].includes(名) ? 'fable' : 'opus', effort: 'xhigh'})))   // 1203：三席 Fable（揭示、双线、自由）、二席 Opus（紧凑、人物）——盲读即兼比二模之设计
const [构, 原] = await Promise.all([构P, 原P])
const 有 = 构.map((x, i) => x && {席: 纲[i][0], 模: ['二', '四', '五'].includes(纲[i][0]) ? 'fable' : 'opus', ...x}).filter(Boolean)
if (有.length < 3) { log('构席有效 <3，止'); return {构, 原, 攻: null, 读: null} }
if (args && args.段 === '构') return {构: 有, 原, 攻: null, 读: null}
const 原卷 = [['柏冢／关中', 1, 41], ['楼兰／罗布泊', 42, 60], ['青溪／黔东南', 61, 272], ['巴蜀水下', 273, 330], ['贺兰', 331, 395], ['公输维护节点', 396, 425], ['东海潮汐', 426, 450], ['都市地下', 451, 480], ['骊山终卷', 481, 510]]
const 章注 = x => x.席 === '原'
  ? '【篇幅：全书 510 章·约 406 万字；各卷：' + 原卷.map(([n, a, b]) => `${n} 第${a}—${b}章（${b - a + 1}章）`).join('；') + '】\n'
  : '【篇幅：' + (x.length || '') + '；各卷：' + (x.volumes || []).map(v => `${v.name} 第${(v.chapters || [])[0]}—${(v.chapters || [])[1]}章（${(v.chapters || [])[1] - (v.chapters || [])[0] + 1}章）`).join('；') + '】\n'
const 截 = s => (s || '').length > 6500 ? s.slice(0, 6500) + '……（逾 6500 字截）' : (s || '')
const 本 = [...有, ...(原 ? [{席: '原', outline: 原.outline}] : [])].map(x => ({...x, 读文: 章注(x) + 截(x.outline)}))
phase('攻与读')
const 号 = ['本一', '本二', '本三', '本四', '本五', '本六'].slice(0, 本.length)
const 读S = {type:'object', properties:{
  rank:{type:'array', items:{type:'string', enum: 号}, minItems: 号.length, maxItems: 号.length, uniqueItems: true, description:'从最会一口气追到底到最不会'},
  drop_at:{type:'string', description:'其余各部你会在哪一卷、哪一处放下'},
  why:{type:'string', description:'第一名凭哪几处胜你'}}, required:['rank','drop_at','why']}
const 型 = [['老读者', '读了十多年盗墓与民俗悬疑网文的老读者，挑剔、没耐心'], ['追更者', '每天在手机上追更网文的读者，图爽、图钩子'], ['文学读者', '常读严肃文学的读者，看重人物与情感'], ['不读此类', '平时几乎不读悬疑盗墓类小说的大众读者'], ['最挑者', '眼光最挑、弃书最快的读者'], ['泛悬疑', '爱读各种悬疑推理小说的读者']]
const 读数 = (args && args.读) || 12
const 读 = parallel(Array.from({length: 读数}, (_, k) => () => {
  const 序 = k % 2 ? [...本].reverse() : 本
  const 转 = 序.map((_, i) => 序[(i + k) % 序.length])
  const 模 = 'opus', 型k = Math.floor(k / 2) % 6, label = `读·${k + 1}·${模}·${型[型k][0]}`
  return agent(`下面是${本.length}部长篇悬疑小说之全书剧情大纲（去名·${号.join('、')}）。其中几部是同一故事之不同写法，请各当作独立之书而判。

${转.map((x, i) => `〈${号[i]}〉\n${x.读文}`).join('\n\n')}

——以上为全文（每本首行之篇幅即你要读的长度）。你是一位读者：${型[型k][1]}。假如这几部都已写成，你只会一口气追到底的是哪一部？
规矩：⛔调用任何工具——只读上文，读毕直接交结构化之答。rank：从最会追到底到最不会（⛔重复）；drop_at：其余各部你会在哪一卷放下；why：第一名凭哪几处胜你。`,
    {label, phase: '攻与读', schema: 读S, model: 模}).then(r => r && ({...r, 序: r.rank.map(h => 转[号.indexOf(h)].席), _label: label}))
}))
const 攻S = {type:'object', properties:{
  per:{type:'array', items:{type:'object', properties:{seat:{type:'string'}, fatal:{type:'string', description:'致命之病（闭环之断、动机之虚、弃书之点），带卷章'}, fix:{type:'string'}, score:{type:'integer', description:'0—100'}}, required:['seat','fatal','fix','score']}},
  graft:{type:'string', description:'诸席中最该嫁接入胜者之物'}}, required:['per','graft']}
const 攻 = parallel([
  ['闭环', '逐席查新纲自身之全书逻辑闭环：因果之断、动机之虚、与世界之机（圣经三之律）相抵、终局能否必然推出——⛔以一稿诸裁为尺；并逐席核 reveal_ladder 八项是否俱在、首见是否 ≤100、反派是否以名与面当面'],
  ['弃书', '逐席查读者会在何处放下：吊没胃口之段、水段、兑现太迟、断层卡档、人物不立'],
].map(([名, 文]) => () => agent(`你是《镇冢秘术》全书剧情之攻者·${名}。${愿}
五席之全书架构：
${JSON.stringify(有.map(x => ({席: x.席, title: x.title, length: x.length, volumes: x.volumes, clock: x.clock, first30: x.first30, reveal_ladder: x.reveal_ladder, antagonist_arc: x.antagonist_arc, why_best: x.why_best, outline: x.outline})), null, 1)}
${料}
${文}；并核各席 outline 与其 volumes／reveal_ladder 是否相合；料只许 grep（⛔通读）。给每席 0—100 之分。只交结构化之答。`, {label: `攻·${名}`, phase: '攻与读', schema: 攻S, model: 'opus'})))
const [读果, 攻果] = await Promise.all([读, 攻])
return {构: 有, 原, 读: 读果, 攻: 攻果}

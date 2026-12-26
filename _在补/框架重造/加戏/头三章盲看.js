export const meta = {
  name: 'three-chapters-blind',
  description: '五个没有读过的人，从第1章读到第3章，各章打分',
  phases: [{ title: '读' }],
}
const S = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/头三章/书/第一卷'
const D = (type, description) => ({ type, description })
const OUT = { type: 'object', additionalProperties: false,
  properties: { ch1: D('number', '第1章的分'), ch2: D('number', '第2章的分'), ch3: D('number', '第3章的分'), all: D('number', '三章合起来的分'), overall: D('string', '总的感觉'), next: D('string', '想不想马上翻第4章，为什么'),
    best: { type: 'array', description: '最来劲的几处，抄原句', items: { type: 'string' } },
    minus: { type: 'array', description: '减分的几处', items: { type: 'object', additionalProperties: false, properties: { quote: D('string', '原句'), thought: D('string', '当时心里怎么想的'), points: D('number', '扣几分') }, required: ['quote', 'thought', 'points'] } } },
  required: ['ch1', 'ch2', 'ch3', 'all', 'overall', 'next', 'best', 'minus'] }
const 人 = ['一个管快递站的中年男人，晚上收了工躺在床上看小说', '一个幼儿园老师，三十出头，胆子小又爱看吓人的', '一个开网吧的，看过十来年网络小说，盗墓的看得最多', '一个农机站的修理工，五十来岁，平时爱听评书', '一个跑医药的女销售，坐高铁的时候看小说打发时间']
phase('读')
return await parallel(人.map((w, i) => () => agent(`你是${w}。手机上有一部小说的头三章：${S}/1.txt、${S}/2.txt、${S}/3.txt。你没有听说过这部小说，也不知道是谁写的，写得好坏都直说。从第1章第一行读到第3章最后一行，一段不要跳。读完以后：第1、2、3章各打一个分，三章合起来再打一个分（0—100），按你平时给小说打分的尺子来，不用客气，也不用故意挑刺；说说总的感觉；想不想马上翻第4章，为什么；最来劲的几处抄原句；叫你减分的几处抄原句，说当时心里怎么想的，各扣了几分。只读这三个文件，别的都不要看。`, { label: '读者' + (i + 1), schema: OUT })))

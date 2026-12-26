export const meta = {
  name: 'check-volume-2',
  description: '第一卷新稿二遍查：改过的地方有没有生出新毛病，再从头挑一遍',
  phases: [{ title: '查' }],
}
const ROOT = '/home/user/ojedmksaemckdsokjmenjncdklerfml/_在补/框架重造/加戏/癸'
const S = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: {
      chapter: { type: 'integer' },
      quote: { type: 'string', description: '正文原句，一字不差，10到60字，用来定位' },
      problem: { type: 'string', description: '毛病是什么；若是前后顶着，写明另一头在哪一章、原句是什么' },
      reader_asks: { type: 'string' },
      severity: { type: 'string', enum: ['硬伤', '扎眼', '小疙瘩'] },
      fix: { type: 'string', description: '最省的改法，直接给改好的句子' },
    }, required: ['chapter', 'quote', 'problem', 'reader_asks', 'severity', 'fix'] } },
    chapter_scores: { type: 'array', items: { type: 'object', properties: { chapter: { type: 'integer' }, score: { type: 'number' }, why: { type: 'string' } }, required: ['chapter', 'score', 'why'] } },
    overall: { type: 'string' },
  },
  required: ['findings', 'chapter_scores', 'overall'],
}
const BASE = `有一卷探险小说的完整稿子，四十七章，在 ${ROOT}/章/01.txt 到 47.txt。请先从第1章到第47章，一章不落、按顺序、一字一句地读完（一次读两三章，用 Read 工具；长的一章要读到末尾），边读边记，再下结论。
除了下面提到的「改动单」，不要读别的文件，也不要改任何文件。
书里的方言是有意的（关中话、河南话：嫑＝不要，恁＝你，俺＝我，弄啥＝干什么，咧＝了），不算毛病。叙述者是「我」，二十三岁，许多句子故意不写透，下文会给答案；所以每一条毛病，都先回到全卷里去找一遍答案，找不着才报。明摆着留给下一卷的（点火的人是谁、豁子跟十块是死是活、丁家后生的下落、师兄和「判」、西线死城）不要报。quote 必须是原文里一字不差的一句。
宁可少报，也要每一条都站得住；真的硬伤一条都不要漏。改法要最省：能删就删，能改一个词就改一个词，不要加新的情节。chapter_scores 请给四十七章各打一分（十分制，照一个挑剔的读者的感受，不留情面），why 用一句话说这一章最弱的地方在哪儿。
你这一趟专查：`
const LENS = [
  ['新', `【改动有没有生出新毛病】${ROOT}/改动单.txt 是刚刚改过的一百来处，「原」是改以前，「今」是改以后。通读全卷以后，拿着改动单一处一处回到正文里去看：改了以后跟前后几段接不接得上、跟别的章顶不顶、有没有哪一句话因为别处删了东西变得没有来由、有没有口气跟旁边不一样的句子、有没有同一个意思前后说重了。改得好的不用报，只报改坏了的、没有改干净的。`],
  ['账', `【对账跟讲理】时间、钟点、地点、走法、人数、每样东西在谁手里、每个人身上的伤、谁怎么知道的、钱数；每个人每走一步，换了我最省事的路是什么，他为什么不走；那件怪东西的规矩前后一不一致；反派的打算通不通。自己列一张表往下对，对不上的报上来。`],
  ['看', `【放不放得下】你是个读了二十年书、嘴很刁的读者，手指头就搁在关闭键上。哪儿你想跳、哪儿看腻了、哪儿是前面用过的套路、哪儿作者不放心读者又多说了一句、哪儿太工整叫你出戏、哪儿该疼没有疼、该怕没有怕、哪一章末尾没有勾住你，都指到句子，给出最省的改法（多半是删）。再说清楚：读完这一卷，你会不会马上去买下一卷，为什么。`],
  ['明', `【看不看得明白】专挑叫人读第二遍才懂的地方：谁在说话、谁在哪儿、东西长什么样、谁看得见谁看不见、动作怎么接上的、主语丢了没有、比方有没有把人弄糊涂；错字、漏字、标点、同一样东西叫法不一样、挨得很近的重复用词跟重复句式。打斗、逃跑、机关、林子这几场，请在脑子里把每个人的位置画出来，画不出来的就报。头一回看这本书、不懂方言的外省读者会卡在哪儿，也报。`],
]
phase('查')
const r = await parallel(LENS.map(([k, p]) => () => agent(BASE + p, { label: `二查:${k}`, phase: '查', schema: S }).then(x => ({ k, ...x }))))
return r

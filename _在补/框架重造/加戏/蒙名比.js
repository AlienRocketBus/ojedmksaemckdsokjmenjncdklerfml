export const meta = {
  name: 'blind-compare-before-after',
  description: '改前改后两版蒙着名字比，看哪一版更放不下',
  phases: [{ title: 'Compare' }],
}
const B = '/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/blind2'
const S = { type: 'object', properties: { vols: { type: 'array', items: { type: 'object', properties: {
  vol: { type: 'integer' }, winner: { type: 'string', enum: ['甲', '乙', '平'] }, margin: { type: 'string', enum: ['明显', '稍好', '平'] },
  jia: { type: 'integer' }, yi: { type: 'integer' }, why: { type: 'string' },
  drag: { type: 'array', items: { type: 'string' }, description: '赢的那一版里，哪一章哪一场反而拖了、多余、像硬塞的' },
  lost: { type: 'array', items: { type: 'string' }, description: '输的那一版里有、赢的那一版丢了的好处' } },
  required: ['vol', 'winner', 'margin', 'jia', 'yi', 'why', 'drag', 'lost'] } } }, required: ['vols'] }
const jobs = [[1, 10], [2, 9], [3, 8], [4, 7], [5, 6]]
phase('Compare')
const r = await parallel(jobs.map(p => () => agent(`你是最挑剔、也最爱看探险小说的读者，世上的好小说你都看过。下面是一部长篇探险小说的逐章剧情案，同一卷有甲、乙两版，大半相同，有的章不一样。两版谁先谁后你不晓得，也不用猜。
你要比的卷：${p.join('、')}。文件：${p.map(v => `${B}/${String(v).padStart(2, '0')}_甲.md 和 ${B}/${String(v).padStart(2, '0')}_乙.md`).join('；')}。
先用 diff 找出不一样的章，再把不一样的章连同前后各一两章，两版都一字一字读完。文件长，分几回看。
只问一件事：哪一版更好看，更揪心，更叫人觉得自己就在那儿，更放不下。各打一个分（满分100）。要老实：哪一场是多余的、硬塞的、拖慢了的，照直说；哪一场放开写了以后更疼、更险、更好笑，也照直说。why 里点出具体的场，别说空话。
只许读，不许改文件。用中文，平常话。`, { label: `compare:${p.join('+')}`, phase: 'Compare', schema: S })))
return r.filter(Boolean)

// 擂.js 之令文生成之自测（零 token）：以假 agent 跑全档，验无 ReferenceError、令无 undefined、禁读之单在、model/effort 二方同
import fs from 'fs'
const src = fs.readFileSync(new URL('./擂.js', import.meta.url), 'utf8').replace(/^export const meta/m, 'const meta')
const 记 = []
const agent = async (p, o) => { 记.push([p, o]); return {text: 'x', sheet: 's', tail_class: '同构', affected: '无', title: 't'} }
const parallel = async (fs_) => Promise.all(fs_.map(f => f()))
const phase = () => {}, log = () => {}
const fn = new Function('agent', 'parallel', 'phase', 'log', 'args', `return (async () => {${src}})()`)
const r = await fn(agent, parallel, phase, log, {W: 'W934'})
const 骨 = 记.filter(([, o]) => o.label.startsWith('骨'))
if (骨.length !== 9) throw new Error('骨席 ' + 骨.length)
for (const [p] of 骨) { if (p.includes('undefined')) throw new Error('undefined'); if (!p.includes('00_作者常令')) throw new Error('禁读之单缺') }
const ef = new Set(骨.map(([, o]) => o.effort)); if (ef.size !== 1) throw new Error('effort 不同 ' + [...ef])
if (!骨.some(([, o]) => o.model === 'opus') || !骨.some(([, o]) => o.model === 'fable')) throw new Error('model')
if (!r.对.一 || !r.对.四) throw new Error('对')
console.log('试擂·自测 5/5（九骨席之令俱成、无 undefined、禁读之单在、二方 effort 同、对之返）')

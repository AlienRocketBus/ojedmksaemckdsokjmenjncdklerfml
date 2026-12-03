export const meta = {
  name: 'W930-zhi',
  description: 'W930 环3·植错：一席於第11—30章之副本手立二十四处错（只交替换之单·主环以脚本施）',
  phases: [{ title: '植' }],
}
const 本 = args.本
const S = {type:'object', properties:{edits:{type:'array', items:{type:'object', properties:{
  id:{type:'integer'}, ch:{type:'integer', description:'所改之章（11—30）'},
  orig:{type:'string', description:'该章中逐字摘出之原句（须於该章唯一出现）'},
  new:{type:'string'}, layer:{type:'string', enum:['字句','物件日期','因果伏笔']},
  span:{type:'string', enum:['窗内','跨窗']},
  ref:{type:'string', description:'此错与哪一章哪一句相抵（跨窗者必为另一窗之章）'},
  desc:{type:'string', description:'错之实，一句'}},
  required:['id','ch','orig','new','layer','span','ref','desc']}}}, required:['edits']}
phase('植')
return await agent(`你是一场「审稿之器之考」的出题人。考卷：小说第11—30章之副本，在 \`${本}/11.md\` …… \`${本}/30.md\`（只读此二十档；⛔改任何档，你只交替换之单）。
出二十四处错，令之真像作者写时之失、⛔显眼之刻意：
- 层：「字句」八（错字、同音之误、病句、人称或称谓之错、数字之笔误）；「物件日期」八（物件之去向、谁拿着什么、日子与时辰、天数、距离之数与前文相抵）；「因果伏笔」八（人物知其不该知之事、因果倒置、伏笔前後相抵、动机之断）。
- 位：二十四中十二「窗内」（错与其所抵之句同在 11—20 或同在 21—30）、十二「跨窗」（一在 11—20、一在 21—30）；各层之内窗内、跨窗各四。
- 散布於二十章，每章至多二处。
- orig 须是该章中逐字摘出、唯一出现之一段（一句或半句），new 为改後之文；长短相近。
逐处交 id、ch、orig、new、layer、span、ref、desc。只交结构化之答。`, {label:'植·出题', phase:'植', schema:S})

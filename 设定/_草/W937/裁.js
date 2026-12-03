export const meta = {
  name: 'W937-cai',
  description: 'W937 裁一席：读已验证之审攻之果，出设定升级案全文与结构化之约',
  phases: [{ title: '裁' }],
}
const 草 = '设定/_草/W937/'
phase('裁')
const 约S = {type:'object', properties:{
  text:{type:'string', description:'《设定升级案》全文 markdown'},
  约:{type:'array', items:{type:'object', properties:{
    id:{type:'string'}, 档:{type:'string', enum:['留','升','毁而重造']}, 改:{type:'string'},
    章:{type:'array', items:{type:'integer'}, description:'[起,止]：读者首知或首疑之章'},
    须知:{type:'string'}, 须疑:{type:'string'}, 须怕:{type:'string'},
    所动圣经节:{type:'string'}, 悬线:{type:'string'},
    opening_dep:{type:'string', enum:['依赖旧开篇','与开篇骨无关']}, 序:{type:'integer'}},
    required:['id','档','改','章','须知','须疑','须怕','所动圣经节','悬线','opening_dep','序']}}},
  required:['text','约']}
const 裁 = await agent(`你裁《镇冢秘术》之设定升级（只读·⛔改档·⛔git）。作者之愿（1203）：此书要成中国第一、最好看的小说；二稿即大重写，剧情与设定不好皆可毁而重造；全书须成绝对完美之逻辑闭环；前三十章（尤第1—3章）要令读者一口气读完、沉沦、共鸣。
先读 \`${草}审攻_验.json\`（四审席之果、二攻者之判，并零 token 之证验：每条证标「✓／⚠」——⚠ 者其证不实，其案⛔取，除非你自 grep 补得真证并书之）。料：\`${草}料_核.md\`（现行之准）；要查只许 grep。
逐案判取／弃（书由·驳须有据）；同案异席取其更好者；攻者所补之漏亦裁之。
合法（本裁之所定·W935 照行）：①「与开篇骨无关」之全书级升级以本裁为准，作 W935 逻辑审之「核」；②「依赖旧开篇」之案⛔直成约，只作 W934 胜骨下一轮写席之可选注入，以有无该升级之 A/B 盲读定取舍；③与读者实测相抵者，实测先於文辩。
交 text：①总判（最大之三病、最大之三升）；②取之案逐条（改什么、读者之得、所动、闭环之查、序）；③弃之案与由；④前三十章之候选设定（给 W935）。交 约：取之案逐条之结构化。`, {label: '裁·设定', phase: '裁', schema: 约S})
return 裁

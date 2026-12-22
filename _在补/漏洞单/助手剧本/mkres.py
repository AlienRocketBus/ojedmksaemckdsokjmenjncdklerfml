# mkres.py：fix-once.js 改三样——①助手没交卷不许当成没毛病；②start='fix'：先把断了没改的那几组改完，再合成、重读；③临时文件只写自己新建的目录
import sys,os
Q=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(Q+'fix-once.js',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("const A = typeof args === 'string' ? JSON.parse(args) : args\n","/*DATA*/const DATA = {}\nconst A = Object.assign({}, DATA, typeof args === 'string' ? JSON.parse(args) : args)\n")
rep("除了我点名叫你写的那一个文件，什么都不写。","除了我点名叫你写的那一个文件，什么都不写。非要写小脚本，先跑 mktemp -d 新建一个只归你用的目录，写在那里头；除了你自己这样新建的目录，任何文件、任何目录都不许删、不许挪、不许改名。")
rep("【只读】不许改任何文件，不许用 git。","【只读】不许改、不许删、不许挪任何文件，不许用 git；非要写小脚本，先跑 mktemp -d 新建一个只归你用的目录，写在那里头，别处一概不碰。")
rep("        const a = (await parallel(L.map(([k, p]) => () => agent(","        const got = await parallel(L.map(([k, p]) => () => agent(")
rep("{ label: `${r}轮组${g.k}·拆${q + 1}${k}`, phase: '来拆', schema: ATT })))).filter(Boolean).flatMap(x => x.problems)",
    "{ label: `${r}轮组${g.k}·拆${q + 1}${k}`, phase: '来拆', schema: ATT })))\n        const gone = got.filter(x => !x).length; if (gone) return { k: g.k, hist, pend: got.filter(Boolean).flatMap(x => x.problems), err: `第${q + 1}遍拆有 ${gone} 路没有交卷，不算过关` }\n        const a = got.flatMap(x => x.problems)")
rep("        await agent(`${RULE(S)}\n\n【你的差事：退回重想】","        const z = await agent(`${RULE(S)}\n\n【你的差事：退回重想】")
rep("{ label: `${r}轮组${g.k}·重想${q + 1}`, phase: '来拆', schema: DONE })\n","{ label: `${r}轮组${g.k}·重想${q + 1}`, phase: '来拆', schema: DONE })\n        if (!z) return { k: g.k, hist, pend: a, err: `第${q + 1}遍重想没有交卷` }\n")
rep("const merge = (S, r, next) =>","""const mend = (S, r, P) => parallel(P.map(p => () => agent(`${RULE(S)}

【你的差事：退回重想】这一组管的是：${p.title}。补丁叫人拆出了毛病，都在下面。大的小的都要治好；你认定拆的人看错了的，在那一条的「好在」里写明凭据。换一种补法也行，退回原文只删不添也行。同一处已经拆过不止一回还站不住的，不要再打补丁，把那一场推倒重造。
${holeText(S, p.full, p.holes)}

直接改 ${S}/补/卷${v}组${p.k}/定稿.txt（先读它，再用 Edit 改，没有毛病的不动）。${FMT(S, p.k)}
跑出 ✓ 以后，把动过的那几章 改后_第NNN章.md 从头读一遍，前后接得上才交。

拆出来的毛病：${JSON.stringify(p.problems)}`, { label: `${r}轮组${p.k}·接着重想`, phase: '来拆', schema: DONE })))
const merge = (S, r, next) =>""")
rep("  const raw = (await parallel(J.map(([k, p]) => () => agent(`${HUNT(S)}\\n\\n${p}`, { label: `重读${r}·${k}`, phase: '整卷重读', schema: F }).then(x => ({ k, ...x }))))).filter(x => x && x.findings)\n",
"""  const hunt1 = (JJ, t) => parallel(JJ.map(([k, p]) => () => agent(`${HUNT(S)}\\n\\n${p}`, { label: `重读${r}·${k}${t}`, phase: '整卷重读', schema: F }).then(x => x && ({ k, ...x }))))
  let raw = (await hunt1(J, '')).filter(x => x && x.findings)
  const again = J.filter(j => !raw.some(x => x.k === j[0])); if (again.length) raw = raw.concat((await hunt1(again, '·再')).filter(x => x && x.findings))
""")
rep("  const ver = (await parallel(bs.map((b, i) =>","  const vers = await parallel(bs.map((b, i) =>")
rep("{ label: `复核${r}·${i + 1}`, phase: '复核', schema: V })))).filter(Boolean).flatMap(x => x.verdicts)","{ label: `复核${r}·${i + 1}`, phase: '复核', schema: V })))\n  const ver = vers.filter(Boolean).flatMap(x => x.verdicts), judged = new Set(ver.flatMap(x => x.ids)), unv = fs.filter(f => !judged.has(f.id))")
rep("  return { found: fs.length, lost, T,","  return { err: lost.length || unv.length ? `重读少 ${lost.length} 路、没有复核到的 ${unv.length} 条` : null, unverified: unv, found: fs.length, lost, T,")
rep("  if (!(r === (A.from || 1) && A.start === 'merge')) { rd = await round(S, r, holes, all); if (rd.err) return { v, err: rd.err, S, logs } }",
"""  const first = r === (A.from || 1)
  if (first && A.start === 'fix') { const z = await mend(S, r, A.pend); if (z.some(x => !x || !x.ok)) return { v, err: '接着重想没有交齐', S, r, z, logs } }
  else if (!(first && A.start === 'merge')) { rd = await round(S, r, holes, all); if (rd.err) return { v, err: rd.err, S, logs }; if (rd.res.some(x => !x || x.err)) return { v, err: '有的组没有拆完', S, r, rd, holes, logs } }""")
rep("  const h = await reread(next, m, r)\n","  const h = await reread(next, m, r)\n  if (h.err) return { v, err: h.err, S: next, r, h, logs }\n")
rep("    const e = await round(S, r + 1, holes, all); const nx","    const e = await round(S, r + 1, holes, all); if (e.err || e.res.some(x => !x || x.err)) return { v, err: '末一轮没有拆完', S, r: r + 1, e, holes, logs }\n    const nx")
# ④一回没交卷就再叫，最多三回；⑤一组拆两遍就去合卷，剩下的交给整卷重读；⑥十卷同时补，先看别卷改成什么样
rep("agent(`","ag(`",s.count("agent(`"))
rep("const v = A.v,","const ag = async (p, o) => { for (let i = 0; i < 3; i++) { let x = null; try { x = await agent(p, i ? { ...o, label: o.label + '·再' + i } : o) } catch (e) { x = null } if (x) return x } return null }\nconst QMAX = A.qmax || 2\nconst v = A.v,")
rep("for (let q = 0; q < 6; q++) {","for (let q = 0; q < QMAX; q++) {")
rep("你的最后输出是给程序读的数据，照给定的格式交。`\nconst FMT","""8. 十卷正在同时补，别的卷由别的人管。要引、要改别卷说过的事，先搜 ${ROOT}/fo1/补/ 底下各卷各组的 改动.md（grep -l 就能找到，那是别卷眼下的改法，还没有定），照它的新说法写，不要两边各改一个样；别卷的文件只许看，不许动。
你的最后输出是给程序读的数据，照给定的格式交。`
const FMT""")
open(Q+'fix-once2.js','w',encoding='utf8').write(s); print(len(s))

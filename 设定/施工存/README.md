# 施工存（1120 立·作者令「把所有的任务认认真真的保存在这个GitHub上面……下次启动……知道具体做到什么地方」）

施工树（scratchpad 下之 git worktree）随容器而亡；凡未入主枝之施工，俱以此目录存於主枝，⛔只在本机。
总交接见 `设定/总编辑交接.md`（先读其〇节）。本目录只是「物」，「做到何处、下一步、细法」俱在总交接。
1129·X195（屯灰之裁 #39）删死物十档——W912 之 bundle、diff、未提交之 diff、二轮稿（一轮已入主、二轮已闭）；W914 之 bundle、方案（未开而为 W921 所收）；预审之档 wf_84e5fa60-474（W912 二轮·中止）、wf_a76cd78c-d81（W914）；本周预算（其周已过）；W922_退即红（W922 已成）。git 史可复（f3efcc07d）。

| 档 | 是什么 | 基 | 复原之令（於仓根跑） |
|---|---|---|---|
| W913.bundle | W913 之施工枝（2 提交：6ff2e12ef 方案定稿＋费账 → 5c879571c 再复审六险之纳＋费账） | 主枝 9e2b48095 之上 | `git fetch 设定/施工存/W913.bundle 施-W913:施-W913` |
| W913.md | W913 方案定稿（约 130KB·首审 39 险＋复审 13 险＋再复审 6 险俱纳） | — | 复原後在 设定/方案/W913.md |
| W914_裁表.md | W914 之 42 件之裁表（接／汰／留／判误／归W913）之稿 | — | 只读 |
| W915_稿.md | W915 反bug之机之稿（含「待纳之环」：预审之复、禁字之免之守） | — | 只读；预审前入 设定/方案/W915.md |
| X200.bundle | X200 屯灰之裁之施之施工枝（5 提交：f3efcc07d 甲·W908 复审改判 → 9df1c6a3b 乙·治图与留 → 14911b965 丙·档之汰与并 → 74a09b480 丁·器之汰与窗界之棘轮 → 3bf92ba5e 戊·写书之路之并汰；83 档 +1080 −8864；半用＋未用＋死 42 → 6）——**未经全测与驳审**（Run wf_8e699751-bae 验席未跑：七日额度预警而停），⛔径入主 | 主枝 d0d2e4ca5 之上 | `git fetch 设定/施工存/X200.bundle 施-X200:施-X200` |
| 屯灰之裁_1129.md | X195 四十二件之裁单（一件一行：终裁、由、施、状）——X200 之施照之、施毕逐行改「状」 | — | 只读而随施改状 |
| X195_屯灰裁果.json | X195 屯灰四十二件之裁（Run wf_3f03d82e-931·四裁四驳）之全文：每件之由、施、驳理、驳之补——施 X200 时照之 | — | 只读；表见 `设定/施工存/屯灰之裁_1129.md` |
| 预审之档/*.json | 预审之 Run 之档（wf_33599ddb-aed W913 首审、wf_3c935b8b-2d0 W913 复审、wf_3761bb37-542 W913 再复审） | — | 见下「深验之复」 |

## 深验之复（`工作流账.py --开 W913` 之前必办）

`工具/方案.py` 之 预审之深验 读 `~/.claude/projects/*/*/workflows/<Run>.json`；新容器无之即「拒开」。复之：

```bash
mkdir -p ~/.claude/projects/施工存/复/workflows
cp 设定/施工存/预审之档/*.json ~/.claude/projects/施工存/复/workflows/
python3 -c "import sys,datetime;sys.path.insert(0,'工具');import 方案;print(方案.预审之深验('W913','.',datetime.datetime.now(datetime.UTC)))"   # 须 ([], [])
```

（Run 之 json 内含其脚本全文〔script〕，⛔赖 scriptPath。）

## 复原施工树之式

```bash
git fetch 设定/施工存/W913.bundle 施-W913:施-W913
git worktree add <scratchpad>/wt913 施-W913
cd <scratchpad>/wt913 && git merge --no-edit origin/claude/the-novel-review-4dtuit   # 并今之主枝（费账、法用册之冲由 账并 之驱自并）
```

#!/usr/bin/env python3
"""自决之守（1027 立·坑55·作者屡令「你是最高决策人……以后不要问我」）——总编辑⛔问作者、⛔列选项请作者择、⛔候作者之许。

【其由·坑55】作者 1021 两令「这种事还用得着你来问我吗」「你去做所有的决定，以后不要问我」，落总章心诀一与一节「遇事自决」；
  1027 本坐推「备份/演/首演」被平台之权限之检拒，即照平台之惯例列二选项请作者择——作者答「这种事情我之前不是跟你说过好多次了吗？
  为什么你现在还是又问我呢」。根：「⛔问作者」只是总章里一句字，⛔一器拦之；遇平台之拒、遇两可，旧习即复（问而候、工作停滞）。
【其法·零 token】
  ①Stop 钩：取本回合总编辑所书之文（transcript 末一真人之言以後之诸 text），去作者原话（「」『』之内）、代码与引文之行，
    中「请作者择／请作者许／问作者可否」之式即拦（exit 2）——令其自决、自办，再答。stop_hook_active 即放（⛔环）。
  ②PreToolUse 钩（AskUserQuestion）：恒拒——总编辑⛔以问卷候作者。
  ③作者亲令之停（如「411 等我指示」）係作者之令、非问——「等你下令」之报⛔中此守。
  ⑥〔1119 执行之审·治9〕问式添候许二式（「要你点头」「等你…告诉我／跟我说／回我」）——11-16 11:31—12:58 钩活之时漏约十处；
    ⛔添「需要你看｜截图发我」之泛式（唯作者能办之事被顶回只改措辞，徒添误拦）。
    〔1119 执行之审·复核〕施工另添之第三式「(工具|我这边|我这里)…看不到…日志」越出设计、实测误红（「我这边看不到运行日志；已改取 备份/报 之红行」
    「存底守之工具读不到日志时即印缺」「我这里拿不到日志全文，先用 get_job_logs 取其尾」俱中），删——12:57「需要你看…截图发我」係已知之漏：
    欲逮其形，先携误红之语料回设计裁（负测⑩之三守其误红之句⛔再中）。
    钩不载之坐（总编辑之坐 cwd＝/home/user）由 `接棒守.py --巡` 以本器之 中问() 扫其转录代守（治1·c）。
〔1203 作者令「这次我要亲自把关」「写书不允许有任何的限制」〕
  ⑫ 作者亲定之把关二门（新纲／卷之设计之点头、每单元稿之亲读）：呈稿候读、候作者点头之语放行（呈读式：问式所中之句前後四十字内
    有所呈之物〔新纲、纲、卷、单元、稿、样章、开篇、开写、设计、圣经〕与候读之门〔呈、亲读、读完、过目、把关、点头、开写、写第、看行、定稿〕）——到门即呈、即候；「不问作者」之本意於他事照留。
  ⑬ 去引并去弯引号（“”‘’）内之字：总编辑贴样章、复述对白⛔被顶回。
  ④（旧：上下文逾三十万即示作者按 /compact）删——总编辑读全新圣经、新纲、全稿係写书之本，⛔以上下文之数劝压。
【1027 执行之核·线B】Stop 钩并办之事：
  ⑤（#88）作者之令先落盘：本回首真人之言逾百字、含令词（以后｜一定要｜必须｜不要再｜要求），而其时以来
    `设定/00_作者常令_不停之律.md` 未改（git log --since 其时、工作区与暂存之 diff 俱空）→ 拦「作者之令先落盘」。
    放行之反例：短问、闲谈（无令词）、已落盘、系统之注（<…>）、【派】之唤。
用法：钩自 stdin 取 JSON（`--停` Stop 之钩｜`--问` AskUserQuestion 之钩）；`python3 工具/自决之守.py --自测`
"""
import os as _o, sys as _s
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
try:
    import _账  # 跑账·自记（工具/跑账.py）
except Exception:
    pass
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

问式 = [
    r'需要?你(来)?(决定|定夺|拍板|选择?|批准|同意|确认|点头)', r'请你(决定|定夺|拍板|选择?|批准|同意|确认)',
    r'由你(来)?(决定|定|选)', r'你来(决定|定|选)', r'你(看|觉得)(怎么样|如何|行不行|可不可以|要不要)',
    r'任选其一', r'二选一', r'(选|挑)哪(一)?(个|种|条)', r'要不要我', r'是否(需要|要)我', r'需要我[^。！\n]{0,12}吗',
    r'可不可以', r'(可以|行|好)吗[？?]', r'等你(的)?(批准|同意|确认|许可|回复|决定)', r'(请|待)作者(决定|择|选|批准|同意|确认|许)',
    r'你同意吗', r'是否同意', r'请(你)?确认', r'(请|须|需)你(授权|许可)',
    # 〔1119 执行之审·治9〕11-16 11:31—12:58 钩活之时漏约十处候许（「这一步要你点头」「等你开好两步验证跟我说一声」）：旧式只认「需要?你…点头」「等你(的)?(批准…)」。
    #   添候许二式（唯设计所许之二）。⛔添「需要你看｜截图发我」之泛式：唯作者能办之事（账单、付款之页）被顶回只改措辞、⛔改行为，徒添误拦（负测⑩之二守之）。
    #   〔1119 执行之审·复核〕施工另添之「(工具|我这边|我这里)…看不到…日志」一式删：实测误中不候许之述（负测⑩之三）；12:57 之形係已知之漏，先携误红语料回设计裁。
    r'要你点头', r'等你[^。\n]{0,20}(告诉我|跟我说|回我)',
    # 〔1119 22:0x 坑55 复踩〕平台拒直推 gate.yml 後，总编辑书「还没定的一件事，需要你拿主意」「要在你点头之後才能进主枝」「你若允许，可以在…权限设置里加一条」——
    #   巡之代扫（治1）漏逮：旧式无「拿主意」「在你点头」「你若允许」；作者当回再三亲斥（常令 1119「不需要我再去拿主意」）。添三式（⛔泛式：否定之述照免）。
    r'你(来)?拿主意', r'(在|待|候|经)你点头', r'你若(允许|同意|点头|许可|首肯)',
    # 〔1201 坑55 复踩〕504 六执笔俱拒後，写书之坐书「要你决定：…选哪条由你来定」「在你回话之前，我不重派」「还等你的令」——
    #   旧式漏「要你决定」（无「需」）、「等你的令」「在你回话之前」「要你…下令」；且他钩先拦（未提交之钩）而续答之 stop_hook_active 即全放。添四式。
    r'要你(来)?(决定|定夺|拍板|选择?|下令)', r'要你[^。！\n]{0,6}下令', r'等你(的)?(令|命令|指示|回话|回复|答复)', r'在你(回话|回复|答复|下令|发话)之前',
]
引 = re.compile(r'「[^」]*」|『[^』]*』|“[^”]*”|‘[^’]*’|`[^`\n]*`')   # 〔1203〕并去弯引号内之字（样章之对白）
# 〔1203 作者令「这次我要亲自把关」〕呈稿候作者亲读、候作者点头新纲：问式所中之句前後四十字内有此 → 放（作者亲定之二门）
_呈之物 = re.compile(r'新纲|全书纲|卷纲|纲|第[^。！？\n]{0,4}(?:单元|卷)|单元|稿|样章|开篇|开写|设计|圣经')
_呈之门 = re.compile(r'呈|亲读|读完|过目|把关|点头|开写|写第|开篇|看行|定稿')


class _呈读:
    """一片之内「所呈之物」与「候读／候点头之门」俱在 → 呈稿候读。"""
    @staticmethod
    def search(片):
        return bool(_呈之物.search(片 or '') and _呈之门.search(片 or ''))


呈读式 = _呈读()


def 去引(文):
    """去作者原话（「」『』）、弯引号（“”‘’·样章之对白）、行内代码、代码块与引文之行（> 起）——只判总编辑自己之问。"""
    文 = re.sub(r'```.*?```', '', 文, flags=re.S)
    文 = '\n'.join(l for l in 文.split('\n') if not l.lstrip().startswith('>'))
    return 引.sub('', 文)


否 = re.compile(r'(不|⛔|别|勿|无须|毋|免|没有|未)[再必用需须要]{0,3}[问给让请等候向]?[你作者]{0,2}$')


# 〔1201 X189〕501 章坐末回「1）……2）……」列选项候人而 rc 0：编号之选（≥二项）而末段问人（？且含 你／作者）即拦。
#   ⛔拦虫洞之列候选（列而自取、无问）——末段无问号或不对人即放（负测⑧）。
_项一 = re.compile(r'(?:^|\n|[\s：:])(?:[1１][)）.、]|①|[AＡ甲][)）.、])')
_项二 = re.compile(r'(?:^|\n|[\s；;。])(?:[2２][)）.、]|②|[BＢ乙][)）.、])')


def 列选(文):
    m = _项一.search(文)
    if not m or not _项二.search(文, m.end()):
        return ''
    尾 = 文.rstrip()[-160:]
    if 呈读式.search(尾):
        return ''                    # 〔1203〕呈稿、呈纲候作者择／读 → 放
    if re.search(r'[？?]', 尾) and re.search(r'你|作者', 尾) and not re.search(r'(不|⛔|别|勿|无须)[再必用需须要]{0,3}[问给等候][你作者]', 尾):
        return '列选项而问人：' + 尾[-40:].replace('\n', ' ')
    return ''


def 中问(文):
    """→ 所中之片（无即空）。否定之述（「不再等你批准」「⛔问作者」「不用你确认」）⛔算问——1027 首跑即误拦此句。"""
    文 = 去引(文 or '')
    if 列选(文):
        return 列选(文)
    for 式 in 问式:
        for m in re.finditer(式, 文):
            i = m.start()
            if 否.search(文[max(0, i - 6):i]):
                continue
            if 呈读式.search(文[max(0, i - 40):m.end() + 40]):
                continue             # 〔1203〕呈稿候读、候作者点头新纲 → 放
            return 文[max(0, i - 24):i + 24].replace('\n', ' ')
    return ''


def 本回之文(路):
    """transcript（jsonl）：末一真人之言（非 tool_result）以後，诸 assistant 之 text 相接。"""
    诸 = []
    try:
        for 行 in open(路, encoding='utf-8'):
            try:
                d = json.loads(行)
            except Exception:
                continue
            t, m = d.get('type'), d.get('message') or {}
            c = m.get('content')
            if t == 'user':
                if isinstance(c, str) or (isinstance(c, list) and any(isinstance(x, dict) and x.get('type') == 'text' for x in c)):
                    诸 = []
            elif t == 'assistant' and isinstance(c, list):
                诸 += [x.get('text', '') for x in c if isinstance(x, dict) and x.get('type') == 'text']
    except Exception:
        return ''
    return '\n'.join(诸)


令词 = re.compile(r'以后|以後|一定要|必须|不要再|要求')
常令档 = os.path.join('设定', '00_作者常令_不停之律.md')
机之首 = ('<', '[', '【派】', '【重派】', '【守书', '【巡】', '【试】', 'Caveat:')   # 1116：【巡】停书之巡、【试】演练俱定时之令     # 系统之注、编排与定时之令（[…] 起）⛔作作者之言


def _诸行(路):
    try:
        with open(路, encoding='utf-8') as f:
            for 行 in f:
                try:
                    yield json.loads(行)
                except Exception:
                    continue
    except Exception:
        return


def 一回之上下文(d):
    """转录之一行 → 其 assistant 之 usage 之 input＋cache_read＋cache_creation（非 assistant 或无 usage 即 0）。
    〔1119 执行之审·治1(d)〕接棒守 --巡 逐增量量本坐之上下文亦用此（同一把尺）。"""
    if not isinstance(d, dict) or d.get('type') != 'assistant':
        return 0
    u = (d.get('message') or {}).get('usage') or {}
    return sum(int(u.get(k) or 0) for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))


def 末回之上下文(路):
    """→ 末一回 assistant 之 usage 之 input＋cache_read＋cache_creation（无则 0）。"""
    末 = 0
    for d in _诸行(路):
        n = 一回之上下文(d)
        if n:
            末 = n
    return 末


def 本回首言(路):
    """→ (本回首真人之言之文, 其时 ISO)：末一真人之言（非 tool_result、非 isMeta）。"""
    言, 时 = '', ''
    for d in _诸行(路):
        if d.get('type') != 'user' or d.get('isMeta'):
            continue
        c = (d.get('message') or {}).get('content')
        if isinstance(c, list):
            if any(isinstance(x, dict) and x.get('type') == 'tool_result' for x in c):
                continue
            c = '\n'.join(x.get('text', '') for x in c if isinstance(x, dict) and x.get('type') == 'text')
        if isinstance(c, str) and c.strip():
            言, 时 = c, str(d.get('timestamp') or '')
    return 言, 时


def 常令已改(时, root=ROOT):
    """其时以来常令改过否：git log --since 其时 有其提交，或工作区／暂存有其 diff。读不出即作已改（⛔挡）。"""
    import subprocess
    from datetime import datetime, timezone
    try:
        t = datetime.fromisoformat(str(时).replace('Z', '+00:00')) if 时 else datetime(1970, 1, 2, tzinfo=timezone.utc)
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
        自 = t.astimezone(timezone.utc).strftime('%Y-%m-%d %H:%M:%S +0000')      # ⛔径传 ISO（毫秒与 Z 之式 git 或误析）
        r = subprocess.run(['git', 'log', '--since=%s' % 自, '--format=%h', '--', 常令档], cwd=root,
                           capture_output=True, text=True, timeout=10)
        if r.returncode != 0 or r.stdout.strip():
            return True
        for a in (['git', 'diff', '--quiet', '--', 常令档], ['git', 'diff', '--cached', '--quiet', '--', 常令档]):
            if subprocess.run(a, cwd=root, capture_output=True, timeout=10).returncode != 0:
                return True
        return False
    except Exception:
        return True


def 令落之判(入, 改=None):
    """→ 拦之由（无事 ''）。"""
    言, 时 = 本回首言(入.get('transcript_path') or '')
    s = 言.strip()
    if len(s) <= 100 or s.startswith(机之首):
        return ''
    m = 令词.search(s)
    if not m:
        return ''
    if (改 or 常令已改)(时):
        return ''
    return ('⛔自决之守（作者之令先落盘·1027）：本回作者之言含令（「%s」）而 %s 自其时以来未改——'
            '先把此令落进常令（一行「- MMDD 作者令：「原话」——落：<器／档>」），再办再答。' % (s[max(0, m.start() - 12):m.end() + 12].replace('\n', ' '), 常令档))


由停 = ('⛔自决之守（坑55·作者屡令「你是最高决策人……以后不要问我」）：本回之答请作者择、请作者许或问作者可否——「%s」。'
       '总编辑自决：照最好之法当场办（平台之检拒者⛔绕、另择合规之路自通），办毕再报所为；⛔列选项、⛔候作者之许。')
由问 = '⛔自决之守（坑55）：总编辑⛔以 AskUserQuestion 问作者——照最好之法自决自办（总章一「遇事自决」·作者 1021、1027 屡令）。'


def 前拦属己(路):
    """〔1201 坑55 复踩〕stop_hook_active 只在前一回之拦出自本钩时方放（⛔环）；他钩（未提交、席在跑吗）先拦者照判——旧全放致漏。"""
    末 = ''
    try:
        for 行 in open(路, encoding='utf-8'):
            if 'Stop hook feedback' in 行 or 'stop_hook' in 行.lower():
                末 = 行
    except Exception:
        return True
    return (not 末) or ('自决之守' in 末)


def 判停(入, 改=None):
    if 入.get('stop_hook_active') and 前拦属己(入.get('transcript_path') or ''):
        return ''
    片 = 中问(本回之文(入.get('transcript_path') or ''))
    return 由停 % 片 if 片 else 令落之判(入, 改)


def 判问(入):
    return 由问 if 入.get('tool_name') == 'AskUserQuestion' else ''


def 自测():
    import tempfile
    共 = 过 = 0

    def T(名, ok):
        nonlocal 共, 过
        共 += 1; 过 += bool(ok)
        print('  %s %s' % ('✓' if ok else '✗', 名))

    def 迹(诸):
        f = tempfile.NamedTemporaryFile('w', suffix='.jsonl', delete=False, encoding='utf-8')
        for 类, c in 诸:
            f.write(json.dumps({'type': 类, 'message': {'role': 类, 'content': c}}, ensure_ascii=False) + '\n')
        f.close()
        return f.name
    答 = lambda s: ('assistant', [{'type': 'text', 'text': s}])
    人 = lambda s: ('user', s)
    果 = ('user', [{'type': 'tool_result', 'content': 'x'}])
    # 1027 之真句：列二选项请作者择 → 拦
    p = 迹([人('做完'), 答('**需要你决定：GitHub 演练流程还没跑过**\n两个办法，任选其一：'), 果, 答('411 照你的指示锁着。')])
    T('①真句（1027：「需要你决定」「任选其一」）→ 拦', '需要你决定' in 判停({'transcript_path': p}))
    for s in ('要不要我先推一回？', '你看怎么样？', '可以吗？', '请你批准这一推。', '是否需要我重跑？', '等你确认後再推。'):
        T('①之二 问式「%s」→ 拦' % s, 判停({'transcript_path': 迹([人('x'), 答(s)])}) != '')
    # 〔1201 X189〕501 之形：编号列选项而末问人 → 拦；虫洞之列候选而自取（无问）→ 放
    p = 迹([人('x'), 答('501 停在承.py rc 3。两条路：\n1）用这一稿直接往下走选、合；\n2）重派执笔再写。\n你定走哪条？')])
    T('⑧ X189：1）2）列选项而末问人 → 拦', 判停({'transcript_path': p}) != '')
    p = 迹([人('x'), 答('两条路：\n1）一稿径用；\n2）重派执笔。\n取 1）——效同费省（虫洞），已跑 承.py 501 --一稿，续。')])
    T('⑧之二 列候选而自取、无问 → 放', 判停({'transcript_path': p}) == '')
    p = 迹([人('x'), 答('已办：\n1）治 X206；\n2）治 X189。\n要看的话，报在备份/报？没有——在 设定/复盘。')])
    # 末尾含？而无「你」→ 放
    T('⑧之三 已办之列、末问号不对人 → 放', 判停({'transcript_path': p}) == '')
    # 作者原话、报作者之停、代码、引文 → 放
    p = 迹([人('x'), 答('作者令「你不需要问我，可不可以都自己决定」已落总章。411 照你上一条指示锁着，等你下令再开。\n'
                     '```\n需要你决定\n```\n> 任选其一（旧句·引）\n已推 `可以吗？` 之例。')])
    T('②作者原话（「」）、等你下令（作者之停）、代码块、引文行、行内代码 → 放', 判停({'transcript_path': p}) == '')
    # 否定之述（1027 首跑误拦之真句）→ 放；否定之後又真问 → 仍拦
    p = 迹([人('x'), 答('以后所有事我自己定、自己办，办完告诉你结果，不再问你、不再给你选项、也不再等你批准。⛔请你确认之习已废，不用你决定。')])
    T('②之二 否定之述（「也不再等你批准」「不用你决定」·1027 真句）→ 放', 判停({'transcript_path': p}) == '')
    p = 迹([人('x'), 答('也不再等你批准。但这回要不要我先推？')])
    T('②之三 否定之後又真问（「要不要我」）→ 仍拦', '要不要我' in 判停({'transcript_path': p}))
    # 只判本回：前回之问⛔牵连
    p = 迹([人('甲'), 答('需要你决定。'), 人('乙'), 答('已办毕：推送成、主枝已含。')])
    T('③只判本回（末一真人之言以後）：前回之问⛔牵连', 判停({'transcript_path': p}) == '')
    for _s in ('要你决定：选哪条由你来定', '在你回话之前，我不重派这一章', '还等你的令', '要你明确下令走哪条'):
        T('⑪1201 复踩之式「%s」→ 拦' % _s, bool(中问(_s)))
    T('⑪之二 否定之述「不再等你的令」→ 放', not 中问('我不再等你的令'))
    T('④stop_hook_active → 放（⛔环）', 判停({'transcript_path': 迹([人('x'), 答('需要你决定')]), 'stop_hook_active': True}) == '')
    T('⑤迹缺、坏 → 放（⛔挡书）', 判停({'transcript_path': '/nonexistent'}) == '' and 判停({}) == '')
    T('⑥AskUserQuestion → 拒；他器 → 放', 判问({'tool_name': 'AskUserQuestion'}) != '' and 判问({'tool_name': 'Bash'}) == '')
    # ★1027（#24 #128）上下文逾三十万：stdout 之 systemMessage 直示作者、⛔顶回；未逾 → 无（〔1119 执行之审·复核〕复留：常令 1024 令（压缩对话）②）
    def 用(n):
        return ('assistant', [{'type': 'text', 'text': 'x'}]), n
    def 迹u(诸):
        f = tempfile.NamedTemporaryFile('w', suffix='.jsonl', delete=False, encoding='utf-8')
        for 类, c, u in 诸:
            d = {'type': 类, 'message': {'role': 类, 'content': c}}
            if u:
                d['message']['usage'] = {'input_tokens': 2, 'cache_read_input_tokens': u - 1002, 'cache_creation_input_tokens': 1000, 'output_tokens': 50}
            f.write(json.dumps(d, ensure_ascii=False) + '\n')
        f.close()
        return f.name
    大 = 迹u([('user', '甲', 0), ('assistant', [{'type': 'text', 'text': 'x'}], 120000), ('assistant', [{'type': 'text', 'text': 'y'}], 334567)])
    小 = 迹u([('user', '甲', 0), ('assistant', [{'type': 'text', 'text': 'x'}], 450000), ('assistant', [{'type': 'text', 'text': 'y'}], 280000)])
    T('⑧末回之上下文（接棒守 --巡 同用）：33 万 → 334567、28 万 → 280000（只认末回）；一回之上下文 非 assistant → 0',
      末回之上下文(大) == 334567 and 末回之上下文(小) == 280000
      and 一回之上下文({'type': 'user', 'message': {'usage': {'input_tokens': 9}}}) == 0)
    import subprocess
    p = subprocess.run([sys.executable, os.path.abspath(__file__), '--停'], input=json.dumps({'transcript_path': 大}), capture_output=True, text=True)
    T('⑧之二〔1203〕真跑：上下文 33 万 → rc=0、⛔示 /compact（压之示删）', p.returncode == 0 and '/compact' not in p.stdout)
    # 〔1203〕作者亲定之把关二门：呈稿候作者亲读、候作者点头新纲 → 放（隐患大查所测四句）；他事之问照拦
    呈例 = ('待你点头方开写第一单元。', '请你确认後我即开写。', '我等你的回复再写第二单元。', '这一版开篇你看行吗？',
           '新纲已呈，候你点头。', '第一单元十章已呈你亲读，等你读完回我。')
    T('⑫〔1203〕呈稿候读、候点头新纲之句 → 俱放', all(判停({'transcript_path': 迹([人('x'), 答(s)])}, 改=lambda t: True) == '' for s in 呈例))
    T('⑫之二 他事之问（推送、重跑）照拦', 判停({'transcript_path': 迹([人('x'), 答('要不要我先推一回？')])}) != '')
    T('⑬〔1203〕弯引号内之对白（样章）⛔中：“行吗？”他问。', 判停({'transcript_path': 迹([人('x'), 答('样章一段：“这样可以吗？”阿衍低声问。“二选一。”')])}) == '')
    # 〔1119 执行之审·治9〕真句回放（11-16 钩活之时漏逮之候许）：红例二；绿例（作者之停、唯作者能办、否定之述）⛔误拦
    #   已知之漏（〔1119 执行之审·复核〕）：12:57「**我需要你看一下失败原因**（我这边的工具看不到运行日志）…把那一段**截图**发我」——
    #   设计只许二式；施工所添「工具看不到日志」一式误中不候许之述（⑩之三），删。欲逮其形，先携⑩之三之误红语料回设计裁，再添。
    红例 = ('我去跑时，被平台的安全检查拦下了，理由是直接推主线属于危险操作。这一步要你点头，我不绕过。',              # 11:31
           '2 笔本地提交（停书巡查和它的补丁）都还在本机，另有一份在备份分支。\n\n等你开好两步验证跟我说一声，我马上重新跑一遍检查，然后推送。')   # 11:40
    T('⑩〔治9〕真句红例：「这一步要你点头」（11:31）、「等你开好两步验证跟我说一声」（11:40）→ 俱拦',
      all(判停({'transcript_path': 迹([人('x'), 答(s)])}) != '' for s in 红例)
      and '要你点头' in 中问(红例[0]) and '跟我说' in 中问(红例[1]))
    绿例 = ('411 照你上一条指示锁着，等你下令（暂停令）再开。',
           '唯作者能办：GitHub 付款之页唯作者登录可见——需要你看一下顶上之红条、截图发我（书照写）。',
           '不用等你回我，我先办；办完再报。')
    红例2 = ('还没定的一件事，需要你拿主意\n\n今后凡改 .github/workflows，我都推不上去。',
            'W908 环4 那批 GitHub 流的改动也一样，要在你点头之后才能进主枝。',
            '你若允许，可以在 Claude Code 的权限设置里加一条，放行把 workflow 改动直推。')
    T('⑩之四〔1119 坑55 复踩〕真句红例：「需要你拿主意」「要在你点头之后」「你若允许」→ 俱拦',
      all(判停({'transcript_path': 迹([人('x'), 答(s)])}) != '' for s in 红例2))
    T('⑩之五〔1119 坑55 复踩〕否定之述照放：「⛔候你拿主意」「不再候你点头」「不必你若同意」',
      all(中问(s) == '' for s in ('凡事我自断，⛔候你拿主意。', '不再候你点头，照最好之法办。')))
    T('⑩之二〔治9〕绿例：「等你下令（暂停令）」、「唯作者能办：…需要你看…截图发我（书照写）」（⛔泛式）、「不用等你回我」（否定）→ 俱放',
      all(判停({'transcript_path': 迹([人('x'), 答(s)])}) == '' for s in 绿例))
    误红 = ('GitHub 之器今连不上，我这边看不到运行日志；已改取 备份/报 之红行，照其治。',
           '存底守之工具读不到日志时即印缺，⛔印 0。',
           '我这里拿不到日志全文，先用 get_job_logs 取其尾。')
    T('⑩之三〔1119 执行之审·复核〕守牙：不候许之述（「我这边看不到运行日志；已改取 备份/报」「工具读不到日志时即印缺」「拿不到日志全文，先用 get_job_logs」）→ 俱放'
      '（施工另添之「工具看不到日志」一式曾俱误中·Stop 钩每误中一回即顶回一整回）',
      all(中问(s) == '' and 判停({'transcript_path': 迹([人('x'), 答(s)])}) == '' for s in 误红))
    # ★1027（#88）作者之令先落盘：逾百字、含令词、常令未改 → 拦；短问、闲谈、已落盘、系统之注、【派】→ 放
    长令 = '以后每一章封版之前，你一定要先把开镜卡与章料对一遍，凡是开镜卡里点了名的旧章之句都要整段展开放进料里，' * 2
    长谈 = '今天这一章读下来很顺，沈鸢那一段我很喜欢，钱满盯章的那个眼神写得好，街口空着那一句也好，' * 3
    未改, 已改 = (lambda t: False), (lambda t: True)
    T('⑨长令（含「以后」「一定要」）而常令未改 → 拦「作者之令先落盘」', '先落盘' in 判停({'transcript_path': 迹([人(长令), 答('已办。')])}, 改=未改))
    T('⑨之二 已落盘（常令已改）→ 放', 判停({'transcript_path': 迹([人(长令), 答('已办。')])}, 改=已改) == '')
    T('⑨之三 短问（含令词而不逾百字）、长之闲谈（无令词）→ 放',
      判停({'transcript_path': 迹([人('以后还要等多久？'), 答('约一时。')])}, 改=未改) == ''
      and 判停({'transcript_path': 迹([人(长谈), 答('多谢。')])}, 改=未改) == '')
    T('⑨之四 系统之注（<task-notification>）、【派】之唤 → 放；本回之首以末一真人之言计（其後之 tool_result ⛔算）',
      判停({'transcript_path': 迹([人('<task-notification>' + 长令 + '</task-notification>'), 答('x')])}, 改=未改) == ''
      and 判停({'transcript_path': 迹([人('【派】' + 长令), 答('x')])}, 改=未改) == ''
      and '先落盘' in 判停({'transcript_path': 迹([人(长令), 答('x'), 果, 答('y')])}, 改=未改))
    import shutil as _sh
    g = tempfile.mkdtemp(prefix='自决_')
    try:
        os.makedirs(os.path.join(g, '设定'))
        e = dict({k: v for k, v in os.environ.items() if not k.startswith('GIT_')}, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t',
                 GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t', GIT_CONFIG_GLOBAL=os.devnull)
        跑 = lambda *a: subprocess.run(list(a), cwd=g, capture_output=True, env=e)
        open(os.path.join(g, 常令档), 'w', encoding='utf-8').write('一\n')
        跑('git', 'init', '-q'); 跑('git', 'add', '-A'); 跑('git', 'commit', '-q', '-m', 'a')
        import time as _t
        未来 = _t.strftime('%Y-%m-%dT%H:%M:%S.000Z', _t.gmtime(_t.time() + 3600))      # 转录之时之式（毫秒、Z）
        前 = 常令已改('2000-01-01T00:00:00.000Z', g)
        後 = 常令已改(未来, g)
        open(os.path.join(g, 常令档), 'a', encoding='utf-8').write('- 1027 作者令：……\n')
        改後 = 常令已改(未来, g)
        T('⑨之五 真判（临时之库）：其时以来有提交 → 已改；无提交无 diff → 未改；工作区改之 → 已改', 前 and not 後 and 改後)
    finally:
        _sh.rmtree(g, ignore_errors=True)
    # 接线：settings 之 Stop 与 PreToolUse(AskUserQuestion) 俱挂本守
    try:
        h = json.load(open(os.path.join(ROOT, '.claude', 'settings.json'), encoding='utf-8')).get('hooks', {})
        停接 = any('自决之守.py --停' in x.get('command', '') for m in h.get('Stop', []) for x in m.get('hooks', []))
        问接 = any('自决之守.py --问' in x.get('command', '') and re.search(m.get('matcher') or '', 'AskUserQuestion')
                 for m in h.get('PreToolUse', []) for x in m.get('hooks', []))
    except Exception:
        停接 = 问接 = False
    T('⑦接线：.claude/settings.json 之 Stop 挂 --停、PreToolUse（AskUserQuestion）挂 --问', 停接 and 问接)
    print('── 自决之守·自测 %d/%d %s ──' % (过, 共, '全通' if 过 == 共 else '未过'))
    return 过 == 共


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a:
        sys.exit(0 if 自测() else 1)
    try:
        入 = json.load(sys.stdin)
    except Exception:
        sys.exit(0)                      # 入坏⛔拦（本钩只防问作者，⛔挡书）
    由 = 判问(入) if '--问' in a else 判停(入)
    if 由:
        print(由, file=sys.stderr)
        sys.exit(2)
    sys.exit(0)

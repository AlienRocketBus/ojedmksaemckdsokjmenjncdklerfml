# -*- coding: utf-8 -*-
"""改稿（正版与旧稿之守·零 token；1210 作者令）。

作者原话：「我们这个最新稿，一定要作为小说的这个最新稿，这个是最基本的。一定要有一个机制……
所有的那个旧稿也都不能扔，都要保存着，都要有一个修改记录……每次只要我们修改，你都要在这个 GitHub 端都要有这么一个修改记录。」

三条死规矩（全测「正版与改稿录」之格守之，读者可见之闸，红即推不上去）：
  一、正版只在一处：`九鼎镇气/正文/第NNN章_*.md` 就是这一章的最新稿。改稿只改它；⛔另起「放开稿」放在别处
      （`正文/_候/` 里只许放旧稿与改前之存，档名须带「旧定稿」「改前」「封版前」之类；见 _候_活稿式）。
  二、每一版都存：每改一回，这一版整章另存一份到 `正文/_旧稿/第NNN章/v<版次>_<月日>_<指纹>.md`，⛔删、⛔改。
  四、封版文件夹：仓之最上层 `封版/` 只放每章之最终版（与正版逐字同）并一页 README（章、版、日、指纹、审定否）；
      器自同步，全测核：多一个字、少一章、多一章，俱红。（1210 作者令「封版的那个文件夹，我们都要存我们那个最终版本」）
      每章另有一份最终版 Word（`封版/第NNN章_*.docx`），由正版自动生成、改一次稿自动重出；全测逐件核其内容与正版相合。
      （1210 作者令「我们要最终版的那个word文档」；只用标准库生成，不靠外装之包）
  五、每存一版即上云：`--记` 存毕即跑 `工具/存底.py --存`，把此刻一切推上 GitHub 之 `备份/存底`（不等正式提交）。
  三、每一版都记：`正文/改稿录.json`（器读）与 `正文/改稿录.md`（人读）逐版记：第几版、哪天、指纹、改了什么、存在哪。
      正版之指纹须等於改稿录里这一章末一版之指纹——改了没记，即红。

用：
  python3 工具/改稿.py --记 3 "改了什么"   # 改完一章即跑：存这一版、记一笔、重生改稿录.md
  python3 工具/改稿.py --自记             # 提交时钩子跑：凡正版与末一版不同者，自存自记（注「提交时自动存档」）
  python3 工具/改稿.py --验               # 诸条规矩逐条验（0 绿｜1 红）
  python3 工具/改稿.py --同步             # 把正版逐字同步进 封版/（--记、--自记 已自带）
  python3 工具/改稿.py --补史 [3="注"…]   # 一次性：自 git 历史把各章过去每一版补进旧稿库与改稿录（当前未提交之正版可给注）
  python3 工具/改稿.py --自测
"""
import hashlib, json, os, re, subprocess, sys, tempfile, shutil, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
正文 = os.path.join(ROOT, '九鼎镇气', '正文')
旧库 = os.path.join(正文, '_旧稿')
录J = os.path.join(正文, '改稿录.json')
录M = os.path.join(正文, '改稿录.md')
封版 = os.path.join(ROOT, '封版')   # 仓之最上层：只放每章之最终版（正版之逐字副本，器自同步、全测核）
章式 = re.compile(r'^第(\d{3})章_[^/]+\.md$')
章式W = re.compile(r'^第(\d{3})章_[^/]+\.docx$')
_候_活稿式 = re.compile(r'^第\d{3}章_[^_/]+_放开稿\.md$')   # 「活」的另一份稿：⛔（正版只在 正文/）


def 指纹(路):
    return hashlib.sha256(open(路, 'rb').read()).hexdigest()


def 诸章(根=None):
    根 = 根 or 正文
    out = {}
    for f in sorted(os.listdir(根)):
        m = 章式.match(f)
        if m and os.path.isfile(os.path.join(根, f)) and not re.search(r'改前|旧定稿|放开稿|封版前', f):
            out[int(m.group(1))] = f
    return out


def 读录(p=None):
    p = p or 录J
    if not os.path.exists(p):
        return {'说明': '', '章': {}}
    return json.load(open(p, encoding='utf-8'))


def 写录(d, pj=None, pm=None):
    pj = pj or 录J; pm = pm or 录M
    d['说明'] = ('每章每一版之记（1210 作者令「旧稿都不能扔，都要保存着，都要有一个修改记录」）。'
               '正版＝正文/第NNN章_*.md；每版全文存 正文/_旧稿/第NNN章/；本档由 工具/改稿.py 写，⛔手改。')
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(pj, 'a', encoding='utf-8').write('\n')
    open(pm, 'w', encoding='utf-8').write(生MD(d))


def 生MD(d):
    L = ['# 改稿录（《九鼎镇气》正文每章每一版）', '',
         '> 正版（最新稿）只在 `九鼎镇气/正文/第NNN章_*.md`；仓里只留最新一版的存档，历次旧版（1222 作者令移出仓）全文在 GitHub 的提交里：`git show <提交>:九鼎镇气/正文/<存档>`。',
         '> 本页由 `工具/改稿.py` 自动生成；全测「正版与改稿录」逐版核对：正版与末一版不同、旧稿缺一版，都推不上去。', '']
    for k in sorted(d['章'], key=int):
        vs = d['章'][k]
        L.append('## 第%d章（共 %d 版，末一版即正版）' % (int(k), len(vs)))
        L.append('')
        L.append('| 版 | 日子 | 指纹 | 改了什么 | 存档 |')
        L.append('|---|---|---|---|---|')
        for v in vs:
            L.append('| %d | %s | `%s` | %s | `%s` |' % (v['版'], v['日'], v['指'][:12], v['注'].replace('|', '｜').replace('\n', ' '), v['档'] + ('（在提交 %s）' % v['移出'] if v.get('移出') else '')))
        L.append('')
    return '\n'.join(L)


def _存(d, n, 档名, 内容路或文, 注, 日, 根=None, is_text=False):
    """存一版：内容写进旧稿库、记一笔。→ 新版之条"""
    根 = 根 or 正文
    k = str(n)
    vs = d['章'].setdefault(k, [])
    文 = 内容路或文 if is_text else open(内容路或文, encoding='utf-8').read()
    h = hashlib.sha256(文.encode('utf-8')).hexdigest()
    if vs and vs[-1]['指'] == h:
        return None
    if any(v['指'] == h for v in vs):
        # 改回了某一旧版：照样记一版（存档同文），⛔漏记
        pass
    版 = len(vs) + 1
    子 = os.path.join(根, '_旧稿', '第%03d章' % n)
    os.makedirs(子, exist_ok=True)
    名 = 'v%02d_%s_%s.md' % (版, 日, h[:12])
    open(os.path.join(子, 名), 'w', encoding='utf-8').write(文)
    条 = {'版': 版, '日': 日, '指': h, '注': 注, '档': '_旧稿/第%03d章/%s' % (n, 名), '正版档': 档名}
    vs.append(条)
    return 条


def 记(n, 注, 日=None, 根=None):
    根 = 根 or 正文
    章们 = 诸章(根)
    assert n in 章们, '正文里没有第%d章' % n
    d = 读录(os.path.join(根, '改稿录.json'))
    条 = _存(d, n, 章们[n], os.path.join(根, 章们[n]), 注, 日 or time.strftime('%m%d'), 根)
    写录(d, os.path.join(根, '改稿录.json'), os.path.join(根, '改稿录.md'))
    if 根 == 正文:
        同步封版()
    return 条


def _封版录(根):
    p = os.path.join(根, '封版录.json')
    if not os.path.exists(p):
        return {}
    return {int(x['号']): x.get('封', '') for x in json.load(open(p, encoding='utf-8')).get('章', [])}


def 生封版README(根, d):
    封们 = _封版录(根)
    L = ['# 封版（《九鼎镇气》每章之最终版）', '',
         '> 这个文件夹只放每一章的**最终版**（正版、最新稿），跟 `九鼎镇气/正文/` 里的正版**逐字相同**，由 `工具/改稿.py` 自动同步；',
         '> 全测「正版与改稿录」逐字核对：这里多一个字、少一章、多一章，都推不上去。',
         '> 逐版的修改记录在 `九鼎镇气/正文/改稿录.md`；网页版在仓库最上层 `九鼎镇气_小说.html`。', '',
         '> 每章的**最终版 Word** 也在这里（`第NNN章_*.docx`），由正版自动生成、内容与正版相同；改一次稿，Word 自动重出。', '',
         '| 章 | 正版 | 最终版 Word | 第几版 | 改于 | 指纹 | 作者审定 |', '|---|---|---|---|---|---|---|']
    for n, f in 诸章(根).items():
        vs = d['章'].get(str(n), [])
        v = vs[-1] if vs else None
        L.append('| 第%d章 | `%s` | `%s` | %s | %s | `%s` | %s |' % (n, f, _Word名(f), v['版'] if v else '—', v['日'] if v else '—', v['指'][:12] if v else '—', ('已审定（%s）' % 封们[n]) if n in 封们 else '待审定'))
    return '\n'.join(L) + '\n'


# ── 最终版 Word（1210 作者令「我们要最终版的那个word文档」）──────────────────────────────
# 每章一份，随正版自动重出；只用标准库，同稿同版必出同样之部件（全测逐件复核）。析章与网页同一法（工具/小说.py 之 析章）。
_W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
_RN = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'


def _Word名(f):
    return f[:-3] + '.docx'


def _xe(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _runs(s):
    out = []
    for i, part in enumerate(re.split(r'\*\*(.+?)\*\*', s)):
        if part:
            out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ('<w:rPr><w:b/></w:rPr>' if i % 2 else '', _xe(part)))
    return ''.join(out)


def _p(式, s):
    return '<w:p>%s%s</w:p>' % (('<w:pPr><w:pStyle w:val="%s"/></w:pPr>' % 式) if 式 else '', _runs(s))


_W样 = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:styles xmlns:w="%s">'
       '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="宋体" w:cs="Times New Roman"/>'
       '<w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="en-US" w:eastAsia="zh-CN"/></w:rPr></w:rPrDefault>'
       '<w:pPrDefault><w:pPr><w:spacing w:after="0" w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
       '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
       '<w:pPr><w:spacing w:after="100" w:line="400" w:lineRule="auto"/><w:ind w:firstLineChars="200" w:firstLine="480"/><w:jc w:val="both"/></w:pPr></w:style>'
       '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
       '<w:pPr><w:keepNext/><w:spacing w:before="360" w:after="200"/><w:ind w:firstLineChars="0" w:firstLine="0"/><w:jc w:val="center"/><w:outlineLvl w:val="0"/></w:pPr>'
       '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="黑体"/><w:b/><w:sz w:val="36"/><w:szCs w:val="36"/></w:rPr></w:style>'
       '<w:style w:type="paragraph" w:customStyle="1" w:styleId="Dateline"><w:name w:val="Dateline"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
       '<w:pPr><w:spacing w:after="400"/><w:ind w:firstLineChars="0" w:firstLine="0"/><w:jc w:val="center"/></w:pPr>'
       '<w:rPr><w:rFonts w:eastAsia="楷体"/><w:color w:val="666666"/></w:rPr></w:style>'
       '<w:style w:type="paragraph" w:customStyle="1" w:styleId="Meta"><w:name w:val="Meta"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
       '<w:pPr><w:spacing w:after="0" w:line="300" w:lineRule="auto"/><w:ind w:firstLineChars="0" w:firstLine="0"/><w:jc w:val="center"/></w:pPr>'
       '<w:rPr><w:color w:val="8C2F1F"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style>'
       '<w:style w:type="paragraph" w:customStyle="1" w:styleId="SceneBreak"><w:name w:val="SceneBreak"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
       '<w:pPr><w:spacing w:before="160" w:after="260"/><w:ind w:firstLineChars="0" w:firstLine="0"/><w:jc w:val="center"/></w:pPr>'
       '<w:rPr><w:color w:val="999999"/></w:rPr></w:style>'
       '<w:style w:type="paragraph" w:styleId="Footer"><w:name w:val="footer"/><w:basedOn w:val="Normal"/>'
       '<w:pPr><w:spacing w:after="0"/><w:ind w:firstLineChars="0" w:firstLine="0"/><w:jc w:val="center"/></w:pPr>'
       '<w:rPr><w:color w:val="888888"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style></w:styles>') % _W


def Word部件(章路, 条=None, 档名=None):
    """正版一章 → 最终版 Word 之诸部件 {名: bytes}。条＝改稿录末一版（印於页首：第几版、改於、指纹）。"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import 小说
    题, 头, 段 = 小说.析章(章路)
    档名 = 档名 or os.path.basename(章路)
    体 = []
    if 条:
        体.append(_p('Meta', '最终版 · 第%d版 · 改于%s · 指纹 %s' % (条['版'], 条['日'], 条['指'][:12])))
        体.append(_p('Meta', '与 GitHub 仓库「封版/%s」逐字相同；改一次稿，这份 Word 自动重出' % 档名))
    体.append(_p('Heading1', 题))
    if 头:
        体.append(_p('Dateline', 头))
    for t, s in 段:
        体.append(_p('SceneBreak', '＊　　＊　　＊') if t == 'hr' else _p('', s))
    文 = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document xmlns:w="%s" xmlns:r="%s"><w:body>%s'
         '<w:sectPr><w:footerReference w:type="default" r:id="rId3"/><w:pgSz w:w="11906" w:h="16838"/>'
         '<w:pgMar w:top="1440" w:right="1701" w:bottom="1440" w:left="1701" w:header="851" w:footer="992" w:gutter="0"/></w:sectPr>'
         '</w:body></w:document>') % (_W, _RN, ''.join(体))
    脚 = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:ftr xmlns:w="%s" xmlns:r="%s"><w:p><w:pPr><w:pStyle w:val="Footer"/></w:pPr>'
         '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
         '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>') % (_W, _RN)
    CT = 'application/vnd.openxmlformats-officedocument.wordprocessingml.'
    件 = {
        '[Content_Types].xml': ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                                '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                                '<Default Extension="xml" ContentType="application/xml"/>'
                                '<Override PartName="/word/document.xml" ContentType="%sdocument.main+xml"/>'
                                '<Override PartName="/word/styles.xml" ContentType="%sstyles+xml"/>'
                                '<Override PartName="/word/settings.xml" ContentType="%ssettings+xml"/>'
                                '<Override PartName="/word/footer1.xml" ContentType="%sfooter+xml"/>'
                                '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
                                '</Types>') % (CT, CT, CT, CT),
        '_rels/.rels': ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                        '<Relationship Id="rId1" Type="%s/officeDocument" Target="word/document.xml"/>'
                        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
                        '</Relationships>') % _RN,
        'docProps/core.xml': ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                              'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>%s</dc:title><dc:creator>九鼎镇气</dc:creator></cp:coreProperties>') % _xe('九鼎镇气 ' + 题 + ('（第%d版）' % 条['版'] if 条 else '')),
        'word/_rels/document.xml.rels': ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                                         '<Relationship Id="rId1" Type="%s/styles" Target="styles.xml"/>'
                                         '<Relationship Id="rId2" Type="%s/settings" Target="settings.xml"/>'
                                         '<Relationship Id="rId3" Type="%s/footer" Target="footer1.xml"/>'
                                         '</Relationships>') % (_RN, _RN, _RN),
        'word/document.xml': 文,
        'word/styles.xml': _W样,
        'word/settings.xml': ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:settings xmlns:w="%s"><w:defaultTabStop w:val="420"/>'
                              '<w:characterSpacingControl w:val="compressPunctuation"/><w:compat><w:compatSetting w:name="compatibilityMode" '
                              'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>') % _W,
        'word/footer1.xml': 脚,
    }
    return {k: v.encode('utf-8') for k, v in 件.items()}


def Word字节(件):
    import io, zipfile
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w', zipfile.ZIP_DEFLATED) as z:
        for 名 in ['[Content_Types].xml', '_rels/.rels', 'docProps/core.xml', 'word/_rels/document.xml.rels',
                   'word/document.xml', 'word/styles.xml', 'word/settings.xml', 'word/footer1.xml']:
            zi = zipfile.ZipInfo(名, date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
            z.writestr(zi, 件[名])
    return b.getvalue()


def Word合否(路, 件):
    """档里之部件与应有之部件逐件相同否（比内容、不比压缩之字节，换机亦稳）；档头档尾多一字节亦不合"""
    import zipfile
    try:
        b = open(路, 'rb').read()
        e = b.rfind(b'PK\x05\x06')
        if not b.startswith(b'PK\x03\x04') or e < 0 or len(b) != e + 22 + int.from_bytes(b[e + 20:e + 22], 'little'):
            return False
        with zipfile.ZipFile(路) as z:
            return sorted(z.namelist()) == sorted(件) and all(z.read(k) == v for k, v in 件.items())
    except Exception:
        return False


def _末条(d, n):
    vs = d['章'].get(str(n), [])
    return vs[-1] if vs else None


def 同步封版(根=None, 封根=None):
    """把正版逐字复制进 封版/；删 封版/ 里已不是正版之章档；重写 README。→ 改了几档"""
    根 = 根 or 正文; 封根 = 封根 or 封版
    os.makedirs(封根, exist_ok=True)
    改 = 0
    章们 = 诸章(根)
    for n, f in 章们.items():
        src = os.path.join(根, f); dst = os.path.join(封根, f)
        if not os.path.exists(dst) or open(src, 'rb').read() != open(dst, 'rb').read():
            shutil.copyfile(src, dst); 改 += 1
    d = 读录(os.path.join(根, '改稿录.json'))
    for n, f in 章们.items():   # 最终版 Word：内容不合即重出
        件 = Word部件(os.path.join(根, f), _末条(d, n)); wp = os.path.join(封根, _Word名(f))
        字 = Word字节(件)
        if not os.path.exists(wp) or open(wp, 'rb').read() != 字:
            open(wp, 'wb').write(字); 改 += 1
    for f in os.listdir(封根):
        if (章式.match(f) and f not in 章们.values()) or (章式W.match(f) and f not in [_Word名(x) for x in 章们.values()]):
            os.remove(os.path.join(封根, f)); 改 += 1
    r = 生封版README(根, d)
    rp = os.path.join(封根, 'README.md')
    if not os.path.exists(rp) or open(rp, encoding='utf-8').read() != r:
        open(rp, 'w', encoding='utf-8').write(r); 改 += 1
    return 改


def 验封版(根=None, 封根=None):
    根 = 根 or 正文; 封根 = 封根 or 封版
    红 = []
    if not os.path.isdir(封根):
        return ['无 封版/ 文件夹（python3 工具/改稿.py --同步）']
    章们 = 诸章(根)
    for n, f in 章们.items():
        dst = os.path.join(封根, f)
        if not os.path.exists(dst):
            红.append('封版/ 缺第%d章（%s）' % (n, f))
        elif open(dst, 'rb').read() != open(os.path.join(根, f), 'rb').read():
            红.append('封版/ 之第%d章与正版不是同一版（python3 工具/改稿.py --同步）' % n)
    d = 读录(os.path.join(根, '改稿录.json'))
    for n, f in 章们.items():
        wp = os.path.join(封根, _Word名(f))
        if not os.path.exists(wp):
            红.append('封版/ 缺第%d章之最终版 Word（python3 工具/改稿.py --同步）' % n)
        elif not Word合否(wp, Word部件(os.path.join(根, f), _末条(d, n))):
            红.append('封版/ 之第%d章 Word 与正版不合（python3 工具/改稿.py --同步）' % n)
    for f in os.listdir(封根):
        if (章式.match(f) and f not in 章们.values()) or (章式W.match(f) and f not in [_Word名(x) for x in 章们.values()]):
            红.append('封版/ 里多了一档：%s（不是正版）' % f)
    rp = os.path.join(封根, 'README.md')
    if not os.path.exists(rp) or open(rp, encoding='utf-8').read() != 生封版README(根, 读录(os.path.join(根, '改稿录.json'))):
        红.append('封版/README.md 与正版、改稿录不合（python3 工具/改稿.py --同步）')
    return 红


def 自记(根=None):
    根 = 根 or 正文
    d = 读录(os.path.join(根, '改稿录.json'))
    新 = []
    for n, f in 诸章(根).items():
        vs = d['章'].get(str(n), [])
        if not vs or vs[-1]['指'] != 指纹(os.path.join(根, f)):
            条 = _存(d, n, f, os.path.join(根, f), '提交时自动存档（改了什么见该提交之说明）', time.strftime('%m%d'), 根)
            if 条:
                新.append((n, 条['版']))
    if 新:
        写录(d, os.path.join(根, '改稿录.json'), os.path.join(根, '改稿录.md'))
    if 根 == 正文:
        同步封版()
    return 新


def 验(根=None):
    """→ [红之条]"""
    根 = 根 or 正文
    红 = []
    pj = os.path.join(根, '改稿录.json'); pm = os.path.join(根, '改稿录.md')
    if not os.path.exists(pj):
        return ['无改稿录（python3 工具/改稿.py --补史 或 --记）']
    d = 读录(pj)
    for n, f in 诸章(根).items():
        vs = d['章'].get(str(n))
        if not vs:
            红.append('第%d章：改稿录里没有它（python3 工具/改稿.py --记 %d "…"）' % (n, n)); continue
        if vs[-1]['指'] != 指纹(os.path.join(根, f)):
            红.append('第%d章：正版改了没记（正版之指纹≠改稿录末一版；python3 工具/改稿.py --记 %d "改了什么"）' % (n, n))
    for k, vs in d['章'].items():
        for i, v in enumerate(vs):
            p = os.path.join(根, v['档'])
            if v['版'] != i + 1:
                红.append('第%s章：版次不连（第%d条记作第%d版）' % (k, i + 1, v['版']))
            if v.get('移出') and i + 1 < len(vs):      # 〔1222·作者令：老东西全部移出仓〕历次旧版不留在仓里，全文在 GitHub 的提交 v['移出'] 里（git show <提交>:九鼎镇气/正文/<档>）
                pass
            elif not os.path.exists(p):
                红.append('第%s章第%d版之旧稿不在：%s（旧稿⛔删）' % (k, v['版'], v['档']))
            elif 指纹(p) != v['指']:
                红.append('第%s章第%d版之旧稿被改过：%s（旧稿⛔改）' % (k, v['版'], v['档']))
            if not v.get('注', '').strip():
                红.append('第%s章第%d版没写改了什么' % (k, v['版']))
    for f in sorted(os.listdir(根)):
        if 章式.match(f) and re.search(r'改前|旧定稿|放开稿|封版前', f):
            红.append('正文/ 根下只放正版，%s 是旧稿或另一份稿——挪去 正文/_候/' % f)
    候 = os.path.join(根, '_候')
    if os.path.isdir(候):
        for f in sorted(os.listdir(候)):
            if _候_活稿式.match(f):
                红.append('_候 里有一份「活」的稿：%s——正版只在 正文/，新稿直接改正版（旧的改名带「改前」「旧定稿」存着）' % f)
    if os.path.exists(pm) and open(pm, encoding='utf-8').read() != 生MD(d):
        红.append('改稿录.md 与 改稿录.json 不合（python3 工具/改稿.py --记 或 --自记 重生）')
    if not os.path.exists(pm):
        红.append('无 改稿录.md')
    if 根 == 正文:
        红 += 验封版()
    return 红


def 补史(注们=None):
    """自 git 历史补齐：各章正版档与旧「放开稿」档之每一个提交过的版本，按提交时序，去重，逐版存、逐版记；末了补上当前正版。"""
    def git(*a):
        return subprocess.run(['git', '-c', 'core.quotePath=false'] + list(a), cwd=ROOT, capture_output=True, text=True).stdout
    d = 读录()
    if d['章']:
        print('改稿录已有，⛔重补（只许 --记 往後添）'); return False
    for n, f in 诸章().items():
        题 = f[:-3]
        路们 = [('九鼎镇气/正文/' + f, '正版线'), ('九鼎镇气/正文/_候/%s_放开稿.md' % 题, '放开稿线')]
        版们 = []
        for p, 线 in 路们:
            for ln in git('log', '--format=%H\t%ct\t%cd\t%s', '--date=format:%m%d', '--', p).splitlines():
                c, ts, 日, 题目 = ln.split('\t', 3)
                文 = subprocess.run(['git', 'show', '%s:%s' % (c, p)], cwd=ROOT, capture_output=True).stdout
                if not 文:
                    continue
                版们.append((int(ts), 日, 文.decode('utf-8'), '〔%s〕%s（提交 %s）' % (线, 题目[:90], c[:9])))
        版们.sort(key=lambda x: x[0])
        已 = set()
        for ts, 日, 文, 注 in 版们:
            h = hashlib.sha256(文.encode('utf-8')).hexdigest()
            if h in 已:
                continue
            已.add(h)
            _存(d, n, f, 文, 注, 日, is_text=True)
        # 当前正版（含未提交之改）
        cur = open(os.path.join(正文, f), encoding='utf-8').read()
        vs = d['章'].get(str(n), [])
        if not vs or vs[-1]['指'] != hashlib.sha256(cur.encode('utf-8')).hexdigest():
            _存(d, n, f, cur, (注们 or {}).get(n, '（补史时之正版，含未提交之改）'), time.strftime('%m%d'), is_text=True)
    写录(d)
    for k, vs in sorted(d['章'].items(), key=lambda x: int(x[0])):
        print('  第%s章：补得 %d 版' % (k, len(vs)))
    return True


def 自测():
    R = []
    t = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(t, '_候'))
        z = os.path.join(t, '第001章_试.md')
        open(z, 'w', encoding='utf-8').write('一稿')
        R.append(('无录即红', bool(验(t))))
        记(1, '头一版', '1210', t)
        R.append(('记後即绿', 验(t) == []))
        open(z, 'w', encoding='utf-8').write('二稿')
        R.append(('改了没记即红', any('改了没记' in x for x in 验(t))))
        新 = 自记(t)
        R.append(('自记补上一版、即绿', 新 == [(1, 2)] and 验(t) == []))
        d = 读录(os.path.join(t, '改稿录.json'))
        R.append(('两版俱存、旧稿全文在', len(d['章']['1']) == 2 and open(os.path.join(t, d['章']['1'][0]['档']), encoding='utf-8').read() == '一稿'))
        os.remove(os.path.join(t, d['章']['1'][0]['档']))
        R.append(('删旧稿即红', any('旧稿不在' in x for x in 验(t))))
        open(os.path.join(t, d['章']['1'][0]['档']), 'w', encoding='utf-8').write('一稿')
        open(os.path.join(t, '_候', '第002章_试_放开稿.md'), 'w', encoding='utf-8').write('x')
        R.append(('_候 藏活稿即红', any('活」的稿' in x for x in 验(t))))
        os.rename(os.path.join(t, '_候', '第002章_试_放开稿.md'), os.path.join(t, '_候', '第002章_试_放开稿_改前1210.md'))
        R.append(('改前之存不红', 验(t) == []))
        R.append(('记同一版不重记', 记(1, '又记', '1210', t) is None))
        fb = os.path.join(t, '封版'); os.makedirs(fb)
        R.append(('封版缺章即红', any('缺第1章' in x for x in 验封版(t, fb))))
        同步封版(t, fb)
        R.append(('同步後封版即绿、逐字同', 验封版(t, fb) == [] and open(os.path.join(fb, '第001章_试.md'), encoding='utf-8').read() == '二稿'))
        open(os.path.join(fb, '第001章_试.md'), 'w', encoding='utf-8').write('二稿改了一字')
        R.append(('封版与正版差一字即红', any('不是同一版' in x for x in 验封版(t, fb))))
        同步封版(t, fb)
        import zipfile
        with zipfile.ZipFile(os.path.join(fb, '第001章_试.docx')) as zf:
            文 = zf.read('word/document.xml').decode('utf-8')
        R.append(('最终版 Word 已出、载正版之文与版次', 验封版(t, fb) == [] and '二稿' in 文 and '第2版' in 文))
        a = open(os.path.join(fb, '第001章_试.docx'), 'rb').read(); 同步封版(t, fb)
        R.append(('Word 定式：再同步一字节不变', a == open(os.path.join(fb, '第001章_试.docx'), 'rb').read()))
        open(z, 'w', encoding='utf-8').write('# 第1章 试\n\n三稿**重**\n'); 记(1, '三稿', '1210', t)
        R.append(('改了稿而 Word 未重出即红', any('Word 与正版不合' in x for x in 验封版(t, fb))))
        同步封版(t, fb)
        with zipfile.ZipFile(os.path.join(fb, '第001章_试.docx')) as zz:
            w = zz.read('word/document.xml').decode('utf-8')
        R.append(('同步後 Word 载三稿、粗体', '三稿' in w and '<w:b/>' in w and 验封版(t, fb) == []))
        open(os.path.join(fb, '第001章_试.docx'), 'wb').write(Word字节(Word部件(z)))
        R.append(('Word 被换成别的（无版次）即红', any('Word 与正版不合' in x for x in 验封版(t, fb))))
        os.remove(os.path.join(fb, '第001章_试.docx'))
        R.append(('Word 缺即红', any('缺第1章之最终版 Word' in x for x in 验封版(t, fb))))
        同步封版(t, fb); open(os.path.join(fb, '第001章_试.docx'), 'ab').write(b'x')
        R.append(('Word 档尾多一字节即红', any('Word 与正版不合' in x for x in 验封版(t, fb))))
    finally:
        shutil.rmtree(t)
    for nm, ok in R:
        print('  %s %s' % ('✓' if ok else '⛔', nm))
    print('改稿·自测 %d/%d' % (sum(o for _, o in R), len(R)))
    return all(o for _, o in R)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--自测' in a:
        sys.exit(0 if 自测() else 1)
    if '--补史' in a:
        注们 = {}
        for x in a:
            m = re.match(r'^(\d+)=(.+)$', x, re.S)
            if m: 注们[int(m.group(1))] = m.group(2)
        sys.exit(0 if 补史(注们) else 1)
    if '--自记' in a:
        新 = 自记()
        print('✓ 自记：%s' % ('、'.join('第%d章第%d版' % x for x in 新) if 新 else '无新版'))
        sys.exit(0)
    if '--记' in a:
        i = a.index('--记'); n = int(a[i + 1]); 注 = a[i + 2] if len(a) > i + 2 else ''
        assert 注.strip(), '须写改了什么'
        条 = 记(n, 注)
        print('✓ 第%d章第%d版已存已记：%s；封版/ 已同步' % (n, 条['版'], 条['档']) if 条 else '· 第%d章正版与末一版同，不重记' % n)
        if 条:   # 每存一版即上云（GitHub 备份/存底；不碰工作区）
            try:
                r = subprocess.run([sys.executable, os.path.join(ROOT, '工具', '存底.py'), '--存', '第%d章第%d版：%s' % (n, 条['版'], 注[:60])], cwd=ROOT, capture_output=True, text=True, timeout=180)
                print('✓ 已推上 GitHub 之存底枝' if r.returncode == 0 else '⚠ 存底未成（%s）——提交推送时照样上云' % (r.stdout + r.stderr).strip()[-120:])
            except Exception as e:
                print('⚠ 存底未成（%s）——提交推送时照样上云' % e)
        sys.exit(0)
    if '--同步' in a:
        print('✓ 封版/ 同步：改 %d 档' % 同步封版()); sys.exit(0)
    if '--验' in a:
        红 = 验()
        print('✓ 正版即最新稿、每版俱存俱记' if not 红 else '⛔ ' + '\n⛔ '.join(红))
        sys.exit(0 if not 红 else 1)
    print(__doc__)

# 正文 md → Word：出word.py 输出.docx 章.md …
import sys,re
from docx import Document
from docx.shared import Pt,Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
d=Document(); s=d.sections[0]; s.page_width,s.page_height=Cm(21),Cm(29.7)
for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(s,m,Cm(2.4))
def 字(r,f,z,b=False):
    r.font.name=f; r.font.size=Pt(z); r.bold=b
    rp=r._element.get_or_add_rPr(); rf=rp.find(qn('w:rFonts')); rf.set(qn('w:eastAsia'),f)
for k,p in enumerate(sys.argv[2:]):
    for l in open(p,encoding='utf8').read().split('\n'):
        l=l.strip()
        if not l: continue
        q=d.add_paragraph(); f=q.paragraph_format; f.line_spacing=1.5; f.space_after=Pt(4)
        if l.startswith('# '):
            if k: f.page_break_before=True
            q.style=d.styles['Heading 1']; q.alignment=WD_ALIGN_PARAGRAPH.CENTER; 字(q.add_run(l[2:]),'黑体',18,True); f.space_after=Pt(8)
        elif re.fullmatch(r'-{3,}',l): q.alignment=WD_ALIGN_PARAGRAPH.CENTER; 字(q.add_run('＊　＊　＊'),'宋体',12); f.space_before=Pt(8); f.space_after=Pt(8)
        elif re.match(r'^(正月|二月).{1,8}·余',l): q.alignment=WD_ALIGN_PARAGRAPH.CENTER; 字(q.add_run(l),'宋体',11)
        else: f.first_line_indent=Pt(24); 字(q.add_run(l),'宋体',12)
d.save(sys.argv[1])

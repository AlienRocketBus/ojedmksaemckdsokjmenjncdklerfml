# 用法：python3 验盲.py wf_xxx  看五个读的人眼前有过什么：有没有人转给他作者的话、动过书以外的东西没有、看见过分数没有
import json,glob,re,sys,os
W='/root/.claude/projects/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/subagents/workflows/'+sys.argv[1]
for f in sorted(glob.glob(W+'/agent-*.jsonl')):
    bad=[];cmds=[];first=''
    for l in open(f):
        try: d=json.loads(l)
        except: continue
        a=d.get('attachment') or {}; m=d.get('message') or {}; c=m.get('content')
        if a.get('type')=='queued_command': bad.append('转来的话:'+a.get('prompt','')[:80])
        if a.get('type')=='task_reminder' and a.get('itemCount',0): bad.append('任务单有%s条'%a['itemCount'])
        if isinstance(c,str):
            if 'user request]' in c[:80]: bad.append('转来作者的话:'+c[-120:])
            elif not first: first=c.split('follows:')[-1].strip()[:24]
        if isinstance(c,list):
            for x in c:
                if x.get('type')=='tool_use' and x['name']!='StructuredOutput':
                    s=json.dumps(x['input'],ensure_ascii=False); cmds.append(s)
                    if '书/第一卷' not in s and not s.startswith('{"command": "cd ') : bad.append(x['name']+':'+s[:140])
                    if re.search(r'_在补|书稿_|加戏|框架重造|九鼎镇气/|git |盲看|\.\./',s): bad.append('出了书:'+s[:140])
    print(os.path.basename(f)[:14],first,'｜用了%d回工具｜'%len(cmds),'干净' if not bad else bad)

#!/bin/bash
# newbase.sh 目录名：从现在的书脑生成一份基底
S=/tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad
mkdir -p $S/$1/补; cp /tmp/claude-0/-home-user-ojedmksaemckdsokjmenjncdklerfml/9d500635-a9c5-5d5c-a575-d10b75c8a014/scratchpad/qi/{贴,合贴,查,章,牵,洞,备料2}.py $S/$1/ 2>/dev/null; cp $S/cha3/查.py $S/cha3/已知待作者定.md $S/$1/
cp /home/user/ojedmksaemckdsokjmenjncdklerfml/九鼎镇气/正文/第00[12]章*.md $S/$1/
python3 $S/$1/备料2.py 新 | grep -c 细

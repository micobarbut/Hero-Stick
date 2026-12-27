cd /home/claude/t; sed "s/0\.2\.9 (101)/0.3.5 (119)/g; s/VER='101'/VER='119'/g; s/VN='0\.2\.9'/VN='0.3.5'/g; s/webp?v=101/webp?v=118/g" nx/h48.py > nx/h49.py
python3 -c "
s=open('nx/h49.py').read(); i=s.rindex('#POSES\n'); s=s[:i]+open('h49b.txt').read()+s[i:]; open('nx/h49.py','w').write(s)"
python3 nx/h49.py | tail -c 80
python3 - <<'P'
import re
s=open('/home/claude/hero-stick/next/index.html').read(); b=max(re.findall(r'<script>(.*?)</script>',s,re.S),key=len); open('/tmp/x.js','w').write(b)
P
node --check /tmp/x.js

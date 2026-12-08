import sys, json, subprocess
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from closing import closing
slug=sys.argv[1]; SRC=os.environ.get('AUDIT_SRC','/tmp/audits-src'); d=f'{SRC}/{slug}'
m=json.load(open(f'{d}/meta.json'))
body=open(f'{d}/body.md').read()
open(f'{d}/report.md','w').write(body+'\n'+closing(m['brand'],m['page'],m['outcome'],m.get('faq','')))
r=subprocess.run(['node','scripts/encrypt-audit.mjs',f'{d}/report.md',slug,m['password'],m['brand']],cwd=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')),capture_output=True,text=True)
print(r.stdout[-400:], r.stderr[-800:])

"""mkad.py N SLUG TITLE HEAD DEK BODY DRAW: assemble an ad from ad-390's head and helpers, insert it first in the index."""
import re,glob,os,sys
N,slug,title,t,d,bodyf,drawf=sys.argv[1:]
os.chdir('/home/claude/prions/even-odd-partners')
s=open('ad-390-the-books-balanced.html').read()
head=s[:s.find('<body>')].replace('No. 390 · The books, balanced',f'No. {N} · {title}')
scr=s[s.find('function orbit'):s.find('orbit("st"')]
box2=s[s.find('function box2'):s.find('orbit("wf"')]
fn=f'ad-{N}-{slug}.html'
taken=[f for f in glob.glob(f'ad-{N}-*.html') if f!=fn]
if taken: sys.exit(f'REFUSED: No. {N} is taken by {taken[0]}; pull and use the next free number')
open(fn,'w').write(head+open(bodyf).read()+scr+box2+open(drawf).read()+'\n</script>\n</body></html>')
x=open('index.html').read()
ent=(f'<a class="it" href="{fn}"><span class="no">No. {N}</span><span class="t">{t}</span><span class="d">{d}</span></a>\n   ')
i=re.search(r'<a class="it" href="ad-4[0-9][0-9]-',x).start(); x=x[:i]+ent+x[i:]
n=len(set(re.findall(r'ad-(\d+)',' '.join(glob.glob('ad-*.html')))))
x=re.sub(r'\d+ advertisements from',f'{n} advertisements from',x); open('index.html','w').write(x); print(fn,n,x.count(fn))

import sys,re,glob,os
def f(d):
 return"\n".join(re.sub(r"(.)\1+",lambda m:f"{len(m[0])}{m[1]}",l[2:])if l[0]=="E"else re.sub(r"(\d+)(.)",lambda m:m[2]*int(m[1]),l[2:])for l in d.splitlines()if l.strip())
d=sys.stdin.read()
if d:print(f(d))
else:
 for p in glob.glob("/input/*.in"):
  os.makedirs("/output",exist_ok=True)
  open("/output/"+os.path.basename(p)[:-3]+".out","w").write(f(open(p).read())+"\n")

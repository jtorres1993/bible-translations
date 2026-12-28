"""python3 merge.py CODE : puts <code>/fresh/<Book>/N.txt (verses written by hand) over the converted text in out/<code>.json"""
import json,os,sys
c=sys.argv[1];p=f'/root/w/out/{c}.json';d=json.load(open(p));n=0
for b,cs in d['v'].items():
    for i,ch in enumerate(cs):
        f=f'/root/w/{c}/fresh/{b}/{i+1}.txt'
        if os.path.exists(f):
            L=open(f).read().rstrip('\n').split('\n');assert len(L)==len(ch),(b,i+1);cs[i]=[x.strip() for x in L];n+=len(L)
json.dump(d,open(p,'w'),ensure_ascii=False);print(c,n,'fresh verses')

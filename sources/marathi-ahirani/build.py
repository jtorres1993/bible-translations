import sys;sys.argv=['x'];import conv,json,re,collections
S=conv.load(conv.SRC['MRI']);T=conv.load(conv.TGT['ahr']);tb={k[0] for k in T}
raw=json.load(open('/home/user/bible-translations/existing/mr/IRVMAR.json'))
out={k:conv.text(v).strip() for k,v in S.items() if k[0] not in tb and v.strip()}
json.dump({f'{b} {c}:{v}':t for (b,c,v),t in out.items()},open('/root/w/ahr/ahr.json','w'),ensure_ascii=False)
bk=collections.Counter(k[0] for k in out);print(len(bk),len(out),bk)
bad=[(k,t) for k,t in out.items() if re.search('[|\x01\x02A-Za-z<>\\[\\]*]|  |ननं|नाना|सस',t)];print(len(bad),bad[:25])
print([k for k in out if not .7<len(out[k])/len(S[k])<1.35][:20])
print(collections.Counter(c for t in out.values() for c in t if not '\u0900'<=c<='\u0963').most_common(40))

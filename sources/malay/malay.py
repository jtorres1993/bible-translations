import json,re,sys,collections
sys.path.insert(0,'/root/w/malay')
V=json.load(open('/root/w/x-last5-out/id.json'))['v']
WD="[A-Za-zé'’-]+"
C=collections.Counter();CL=collections.Counter()
for b in V.values():
  for c in b:
    for t in c:
      for w in re.findall(WD,t):
        C[w]+=1
        if w[0].islower():CL[w]+=1
for l in list(CL):
  if C[l.capitalize()]>12*CL[l] and l not in('adapun','hatta','hata','kudus'):del CL[l]
def rd(f):
  o={}
  for x in open('/root/w/malay/'+f).read().replace('\n','|').split('|'):
    if '=' in x:a,b=x.split('=',1);o.setdefault(a.strip(),b.strip())
  return o
PL=rd('plain.txt')
NOLAH=set('setelah telah salah belah sebelah masalah kalah jumlah celah lelah olah alah pilah seolah allah lembah lidah jenazah bersalah lah ialah ulah'.split())
NOKAH=set('berkah nikah langkah rekah naskah bekah tengkah'.split())
def base(l):
  """old word -> plain modern word(s)"""
  if l in PL:return PL[l]
  for suf,no in(('lah',NOLAH),('kah',NOKAH),('pun',{'ampun','himpun','pimpun','berhimpun','rumpun','terhimpun','mengampun','menghimpun','penghimpun','tahun'})):
    if l.endswith(suf) and l not in no and (CL[l[:-3]]>=1 or l[:-3] in PL) and len(l)>5:
      return base(l[:-3])
  return l
VERB=re.compil if 0 else re.compile('^(me[mn]|meng|menj|ber|di(?!a$|ri|am|ni)|ter|per|takut|lupa|ingat|percaya|harap|benci|sayang|kasih|suka|pandang|cinta|dengar|lihat|tahu)')
PRO={'dia','daku','dikau','mereka','engkau','kau','aku','kamu','kami','kita','ia','nya'}
FUT=set('jadi mati datang makan minum masuk pergi ada tinggal hidup lari jatuh binasa keluar turun naik kembali balik duduk tahu habis lepas tumbuh tidak sampai bangkit takluk melahirkan menang hilang malu takut lenyap rebah kena punya mau dapat beri buat selamat tetap aku kau kamu kami percaya kenyang lapar bangun tidur pulang undur mundur roboh luput suci najis harus celaka gugur layu kering penuh tunduk sujud ingat lupa benci kasih suka senang sadar pecah terbit muncul padam hancur gemetar heran ikut pindah lahir'.split())
def plainverse(v):
  v=v.replace('’',"'")
  v=re.sub(r'\bdari ?pada\b','dari',v);v=re.sub(r'\bDari ?pada\b','Dari',v)
  v=re.sub(r'\bdaripada\b','dari',v);v=re.sub(r'\bDaripada\b','Dari',v)
  v=re.sub(r'\bakan tetapi\b','tapi',v);v=re.sub(r'\bAkan tetapi\b','Tapi',v)
  v=re.sub(r'\bmereka itu\b','mereka',v);v=re.sub(r'\bMereka itu\b','Mereka',v)
  v=re.sub(r'\bbarang siapa\b','siapa',v);v=re.sub(r'\bBarang siapa\b','Siapa',v)
  v=re.sub(r'\bpadang (belantara|tiah)\b','padang gurun',v)
  v=re.sub(r'\bdengan segeranya\b','cepat',v);v=re.sub(r'\bbahwa sesungguhnya\b','sesungguhnya',v,flags=re.I)
  v=re.sub(r'\b[Kk]emudian dari itu\b',lambda m:'Sesudah itu' if m[0][0]=='K' else 'sesudah itu',v)
  v=re.sub(r'\b(a)dalah firman\b','kata',v)
  v=re.sub(r'\bAdapun akan\b','Tentang',v);v=re.sub(r'\bAkan hal\b','Tentang',v)
  v=re.sub(r'(?<=, )maka (?=(kalau|jikalau|jika|apabila)\b)','',v)
  v=re.sub(r'\b(oleh|dengan|dari|karena|kepada|bagi) (dia|Dia) itu\b',r'\1 \2',v)
  tk=re.split('('+WD+')',v);o=[];n=len(tk);prev='';start=True
  for i,w in enumerate(tk):
    if i%2==0:
      o.append(w)
      if re.search('[.!?:;“‘"]',w):start=True;prev=''
      elif ',' in w:prev=','
      continue
    l=w.lower();nx=tk[i+2].lower() if i+2<n and tk[i+1]==' ' else '';nx0=tk[i+2] if i+2<n else ''
    r=None
    if l=='maka':
      if start:r='Lalu' if re.match('^(kata|ber|me|di[^a]|ter|pergi|datang|sahut|jawab|firman|titah|sembah|turun|naik|masuk|keluar|sampai|kembali|bangun|duduk|sujud|lari|pulang|tinggal|mati)',nx) else ''
      else:r='lalu' if prev==',' and re.match('^(di[^a]|ber|me|pergi|datang|turun|naik|masuk|keluar|sampai|kembali|mati)',nx) else ''
    elif l=='pun':r='pun' if prev in('seorang','satu') else ''
    elif l=='lah':r=''
    elif l in('suatupun','satupun'):r='apa pun'
    elif l=='seorangpun':r='seorang pun'
    elif l=='sekalipun':r='walau' if start or prev==',' else 'pun'
    elif l.endswith('pun') and w[0].isupper() and C[w[:-3]]>2 and not CL[l[:-3]] and l not in PL:r=w[:-3]
    elif l=='akan':
      fut=bool(re.match('^(me|ber|di[^ar]|ter|ke.*an$)',nx)) or base(nx) in FUT
      if nx in('dia','daku','dikau','mereka') and re.match('^(me|ber|di[^a]|ter)',tk[i+4].lower() if i+4<n else ''):fut=False
      if start and not fut:r='tentang'
      elif not fut and prev=='tapi':r='tentang'
      elif prev and VERB.match(prev) and not fut and prev.startswith(('percaya','harap','berharap')):r='kepada'
      elif not fut and nx not in('dia','mereka'):r=''
      elif prev and not fut and VERB.match(prev) and not prev.startswith('ter') and prev!='diri':r='kepada' if prev.startswith(('percaya','harap','berharap')) else ''
      elif nx in('dia','daku','dikau','mereka') and prev in PRO|{''}:r='akan'
      elif nx in('dia','daku','dikau'):r=''
      elif nx in('menjadi','jadi') and prev and not start:r='untuk' if prev not in PRO else 'akan'
      elif start:r='akan' if re.match('^(me|ber|di|ter)',nx) else 'tentang'
      else:r='akan'
    elif l=='adalah':r='ada' if (start or prev==',') else 'yaitu'
    elif l=='sekali':r='sekali' if nx in('lagi','setahun','pun') or prev in('','satu','dua','tiga','tujuh') else 'sangat~'
    elif l in('barang',) and nx in('siapa','yang','apa','ke','seorang','apa-apa'):r='apa' if nx=='yang' else ''
    elif l=='bin' and nx0[:1].isupper():r='anak'
    elif l=='dapat' and prev=='tak':r='dapat'
    elif w[0].isupper() and not start and CL[l]==0:r=w
    elif w in('Allah','Tuhan','TUHAN','Roh','Yesus','Kristus','Anak'):r=w
    elif w[0].isupper() and start and CL[l]==0 and l not in PL and base(l)==l:r=w
    elif re.match('^[a-z]+-(Nya|Ku|Mu|Nyalah|Mulah|Kulah)$',w) or re.match('^[A-Z][a-z]+-(Nya|Ku|Mu)(lah|kah|pun)?$',w):
      a,s=w.split('-');s=re.sub('(lah|kah|pun)$','',s);x=base(a.lower());r=(x if x else a.lower())+'-'+s
    elif re.match('^(Ku|Kau|Di)[a-z]{3,}$',w) and not start and CL[l]:r=w[:len(w)-len(l)]+base(l);r=r[0].upper()+r[1:]
    else:r=base(l)
    if r and w[0].isupper() and w[0]!=r[0] and (start or w in('Ia','Dia','Aku','Engkau','Daku','Dikau','Kami','Iapun','Engkaulah','Akulah')):r=r[0].upper()+r[1:]
    if r=='':
      o.append('\0'+('^' if start and w[0].isupper() else ''))
      if start and w[0].isupper():pass
      continue
    if o and '\0^' in o[-2:] and r[0].islower():r=r[0].upper()+r[1:]
    elif len(o)>=2 and o[-2]=='\0^':pass
    start=False;prev=r.split()[-1].lower() if r else prev
    o.append(r)
  s=''.join(o)
  s=re.sub(' ?\0\\^?(?=[,.;:!?”])','',s);s=re.sub('\0\\^? ?','',s)
  s=re.sub(r'(\S+) sangat~',r'sangat \1',s).replace('~','')
  s=re.sub(r'\b(\w+), \1\b',r'\1, \1',s);s=re.sub(' +',' ',s);s=re.sub(r'(^|[“:.] ?),\s*',r'\1',s)
  s=re.sub(r'\b(sudah|dan|itu|dia) \1\b',r'\1',s)
  s=re.sub(r'\b[Tt]erlalu sangat|sangat sangat\b','sangat',s);s=re.sub(r'\bapa apa-apa','apa-apa',s);s=re.sub(r'\bdan-(Nya|Ku|Mu)\b',r'dengan-\1',s);s=re.sub(r'(\w+) (sangat)(?=[.,;:!?”]|$)',r'sangat \1',s)
  PN='(dia|aku|kau|kamu|mereka|kami|kita|Dia|Aku|Kau|Kami)'
  s=re.sub(r'\b(tidak|Tidak) (juga |pernah |lagi )?'+PN+r'(?= [a-z])',lambda m:(m[3].capitalize() if m[1][0]=='T' else m[3])+' tidak '+(m[2] or '').strip()+('' if not m[2] else ''),s)
  s=re.sub(r'\b(tidak|Tidak) (dapat|boleh|mau) '+PN+r'(?= [a-z])',lambda m:(m[3].capitalize() if m[1][0]=='T' else m[3])+' tidak '+m[2],s)
  s=re.sub(r'\bdia itu (?=me|ber|di[^a]|sudah|akan)','dia ',s)
  for a,b_ in((' Dia','-Nya'),(' dia','nya'),(' aku','ku'),(' kau','mu'),(' kamu','mu'),(' Aku','-Ku'),(' Kau','-Mu')):s=re.sub(r'\b([Kk]epada)'+a+r'\b',r'\1'+b_,s)
  s=re.sub(' +',' ',s).strip()
  return s[0].upper()+s[1:] if s and v[0].isupper() else s
import dia
dia.VOC.update(CL);dia.VOC.update(x for v in PL.values() for x in v.split())
DIA=dict(dia.DIA)
import dia2
dia2.setvoc(dia.VOC);DIA.update(dia2.DIA)
def conv(v,code):
  p=plainverse(v)
  p=re.sub(r'\b([Bb]enci) (?:akan|kepada) ',r'\1 ',p)
  p=re.sub(r'\b([Dd])apat (?=([a-z]+)(?: (yang))?)',lambda m:m[0] if re.match('^(me[a-z]{3}|ber[a-z]{3}|di[a-z]{3}|ter[a-z]{3}|tidak|dia|kau|kamu|aku|kami|kita|mereka|juga|lagi|kepada)',m[2]) or (m[2] in FUT and not m[3]) or code=='kxd' else ('Men' if m[1]=='D' else 'men')+'dapat ',p)
  p=re.sub(r'\b(dahaga) akan\b',r'\1 kepada',p);p=re.sub(r'(?<=[a-z]) akan (mereka|dia|kau|kamu|aku)\b(?! (?:me|di|ber|ter|tidak))',r' \1',p);p=re.sub(r'\bdepan depan',r'depan',p)
  if code in('bew','bjn'):p=re.sub(r'\bsamamu manusia\b','sesamamu',p)
  return DIA[code](p)
if __name__=='__main__':
  codes=[a for a in sys.argv[1:] if a in DIA] or ['jax','kxd'];refs=[a for a in sys.argv[1:] if a not in codes]
  if refs:
    for r in refs:
      b,cv=r.rsplit(' ',1);c,v=cv.split(':');a,z=(v.split('-')+[v])[:2]
      for j in range(int(a),int(z)+1):
        t=V[b][int(c)-1][j-1];print(b[:4],c,j,t);print('    pl',plainverse(t))
        for k in codes:print('   ',k,conv(t,k))
  else:
    for k in codes:
      o={b:[[conv(v,k) for v in c] for c in V[b]] for b in V}
      json.dump({'v':o,'gaps':[],'merged':[]},open(f'/root/w/out/{k}.json','w'),ensure_ascii=False)
      print(k,sum(len(c) for b in o.values() for c in b),sum(1 for b in o.values() for c in b for v in c if not v or '\0' in v))

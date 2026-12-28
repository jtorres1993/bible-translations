import re
W="[A-Za-zé'-]+"
def P(t):return dict(x.split('=',1) for x in t.replace('\n','|').split('|') if '=' in x)
J=P('''mendapat=dapat|tidak=dak|tidakkah=dak|bukan=bukan|akan=bakal|mau=nak|sudah=sudah|ini=ko|itu=tu|begitu=macam tu|begini=macam ko|seperti=macam|seakan-akan=macam|dia=dio|kau=kau|mereka=mereka|semua=galo|semuanya=galonyo|karena=karno|sebab=sebab|supaya=biak|kalau=kalu|bila=bilo|waktu=waktu|tapi=tapi|laki-laki=lanang|perempuan=betino|istri=bini|suami=laki|istrinya=bininyo|istrimu=binimu|istriku=biniku|suaminya=lakinyo|besar=besak|besar-besar=besak-besak|kecil=kecik|pergi=pegi|bagaimana=cemano|bagaimanakah=cemano|mengapa=ngapo|mana=mano|apa=apo|siapa=siapo|berapa=berapo|sekarang=kini|lihat=tengok|melihat=nengok|dilihat=ditengok|dilihatnya=ditengoknyo|tidur=tiduk|ambil=ambik|mengambil=ngambik|diambil=diambik|diambilnya=diambiknyo|bawa=bawak|membawa=mbawak|dibawa=dibawak|dibawanya=dibawaknyo|beri=kasih|memberi=ngasih|memberikan=ngasihkan|diberikan=dikasihkan|diberi=dikasih|diberikannya=dikasihkannyo|kuberikan=kukasihkan|diberinya=dikasihnyo|bilang=bilang|bicara=ngomong|bapak=bapak|ibu=mak|ibunya=maknyo|ibumu=makmu|ibuku=makku|saja=bae|hanya=cuma|lagi=lagi|juga=jugo|dulu=dulu|besok=besok|malam=malam|pagi=pagi|sore=petang|rumah=rumah|air=aek|airnya=aeknyo|sungai=batanghari|sungai-sungai=batanghari|bisa=biso|dapat=biso|boleh=boleh|jatuh=jatuh|anak-anak=budak-budak|anak kecil=budak kecik|takut=takut|marah=marah|membuat=mbuat|menyuruh=nyuruh|disuruh=disuruh|mencari=nyari|menjadi=jadi|punya=punyo|kepada=ke|kepadanya=ke dio|kepadamu=ke kau|kepadaku=ke aku|kepada-nya=ke Dio|kepada-mu=ke Kau|kepada-ku=ke Aku|pada=pado|untuk=untuk|bagi=untuk|dengan=dengan|dengannya=samo dio|denganmu=samo kau|denganku=samo aku|cepat=cepat|lama=lamo|benar=benar|sana=sano|sini=siko|masuk=masuk|keluar=keluar|mendengar=ndengar|melakukan=ngelakukan|jalan=jalan|tentang=soal|harus=harus|yaitu=yaitu|jangan=jangan|pelacur=pelacur|bodoh=bodoh|pandai=pandai|tahu=tau|diketahui=ditau|bagus=elok|indah=elok|sakit=sakit|pohon=batang|binatang=binatang|negeri=negeri|hati=ati|hatinya=atinyo|hatimu=atimu|hatiku=atiku|hitam=itam|hijau=ijau|hidup=idup|hidupnya=idupnyo|hidupmu=idupmu|hilang=ilang|hari=ari|harinya=arinyo|hujan=ujan|hutan=utan|sebentar=sebentar|semoga=moga-moga|mungkin=mungkin|sesudah=sudah|antara=antaro|kemah=kemah|para=para|lalu=lalu|raja=rajo|firman=firman|surga=surgo|kita=kito|roti=roti|celaka=celako''')
KEEPO=set('bersama paha dewa berhala dosa doa surga dewata takhta permata raksa taurat hawa huma pahala agama nyawa unta'.split())-{'bersama','dosa'}
def jax(s):
  s=re.sub(r'\bsangat (\w+)',r'\1 nian',s)
  s=re.sub(r'\banak perempuan','anak betino',s);s=re.sub(r'\banak laki-laki','anak lanang',s)
  s=re.sub(r'\bdi mana\b','di mano',s)
  def f(m):
    w=m[0];l=w.lower()
    if w[0].isupper() and m.start()>0 and l not in J and not re.search(r'(^|[.!?:“] ?)$',s[:m.start()]) and '-' not in w:return w
    if w in('Allah','Tuhan','Yesus','Kristus','Roh','Anak'):return w
    r=J.get(l)
    if r is None and re.match('.*-(nya|mu|ku)$',l):
      a,b=l.rsplit('-',1);x=J.get(a) or root(a);r=x+'-'+{'nya':'Nyo','mu':'Mu','ku':'Ku'}[b];
      return r[0].upper()+r[1:] if w[0].isupper() else r
    if r is None:
      if w[0].isupper() and l not in VOC and not re.search('(nya|ku|mu)$',l):return w
      r=root(l)
    return r[0].upper()+r[1:] if w[0].isupper() else r
  def root(l):
    if '-' in l:
      return '-'.join(root(x) if x else x for x in l.split('-'))
    if l in J:return J[l]
    m=re.match('^(.{3,})(nya|ku|mu)$',l);suf=''
    if m and m[1] in VOC and l not in('hanya','tanya','bertanya','punya','jamu','semu','tamu','temu','bertemu','kaku','laku','berlaku','suku','paku'):l=m[1];suf={'nya':'nyo'}.get(m[2],m[2])
    if l in J and suf:return J[l]+suf
    m=re.match('^(ku|kau|di)(.{3,})$',l)
    if m and m[2] in J and len(m[2])>3 and l not in('dikata',):return m[1]+J[m[2]]+suf
    l=re.sub('^ber(?=[bcdfgjklmnprstwy])','be',l) if len(l)>6 and not l.startswith('berita') else l
    l=re.sub('^ter(?=[bcdfgjklmnpstw])','te',l) if len(l)>6 and not l.startswith(('teruna','terang')) else l
    if l.endswith('a') and l not in KEEPO and len(l)>2:l=l[:-1]+'o'
    if l.endswith('a') and l in('di',):pass
    return l+suf
  s=re.sub(W,f,s)
  s=re.sub(r'\b(galo) (orang|bangsa|negeri|\w+) tu\b',r'\1 \2 tu',s)
  s=re.sub(r'\bjangan dak\b','jangan idak',s);s=re.sub(r'\bdak(?=[,.;?!”]|$)','idak',s)
  return s
K=P('''tidak=inda|tidakkah=indakah|akan=kan|sudah=sudah|ini=ani|itu=atu|begitu=macam atu|begini=macam ani|seperti=macam|seakan-akan=macam|dia=ia|kau=kau|mereka=durang|semua=samua|karena=pasal|sebab=sabab|kalau=mun|bila=bila|waktu=masa|tapi=tapi|laki-laki=laki-laki|perempuan=bini-bini|istri=bini|istrinya=bininya|istrimu=binimu|istriku=biniku|suami=laki|suaminya=lakinya|besar=basar|kecil=damit|anak kecil=anak damit|pergi=pigi|bagaimana=macam mana|bagaimanakah=macam mana|mengapa=kanapa|sekarang=masa ani|kita=kitani|lihat=liat|melihat=maliat|dilihat=diliat|dilihatnya=diliatnya|melihatnya=maliatnya|orang=urang|orang-orang=urang-urang|seorang=saurang|ibu=indung|ibunya=indungnya|ibumu=indungmu|ibuku=indungku|bapak=bapa|bapaknya=bapanya|bapakmu=bapamu|bapakku=bapaku|saja=saja|hanya=cuma|bisa=dapat|bilang=bagitau|bicara=bacakap|berkata=bakata|kepada=arah|kepadanya=arahnya|kepadamu=arahmu|kepadaku=arahku|kepada-nya=arah-Nya|kepada-mu=arah-Mu|kepada-ku=arah-Ku|untuk=untuk|bagi=untuk|cepat=lakas|hari=ari|harinya=arinya|besok=isuk|sore=patang|sana=sana|bohong=bulak|tahu=tau|harus=mesti|tentang=pasal|uang=usin|sumur=talaga|nenek=nini|nenek moyang=nini muyang|sepatu=kasut|cantik=bisai|indah=bisai|bagus=bisai|mungkin=barangkali|semoga=mudahan|pohon=puhun|kamar=bilik|sapi=lambu|sangat=banar|sesudah=lapas|tiba-tiba=takajut|binatang=binatang|marah=sasak|tidur=tidur|duduk=duduk|membuat=mambuat|mau=mau|bukan=bukan|kelihatan=nampak|hujan=ujan|hitam=itam|hijau=ijau|hidung=idung|hilang=ilang|hutan=utan|hidup=idup|dengar=dangar|negeri=nagari|penjara=jil|memberi=mambari|memberikan=mambarikan|danau=danau|celaka=calaka|firman=firman''')
EE='meja dewa dewata dewala ekor leher besok nenek boleh merah heran elok sore pendek bebas beda beta petak sehat meski kemah lereng seret benteng oleh aneh ejek deret geser heboh hemat setan syaitan tewas rela belok lewat dewasa leluasa perak mezbah toleh meterai debu cemeti monyet gelang sen perkemahan bela lebar_ kere ela teko efod daerah peti_ reda gentar_ sengketa jendela sela roboh lonceng telor'.split()
EE=[x for x in EE if not x.endswith('_')]
EPAT=re.compile('('+'|'.join(sorted(EE,key=len,reverse=True))+')')
LOAN=set('roti roh nabi rohani doa dosa korban imam-imam rasul taurat efod talenta solo injil zaitun kerubiun kurnia sinagoga sabat'.split())
def kr(l):
  if '-' in l:return '-'.join(kr(x) if x else x for x in l.split('-'))
  if l in K:return K[l]
  if l in LOAN:return l
  m=re.match('^(.{3,})(nya|ku|mu)$',l);suf=''
  if m and m[1] in VOC and l not in('hanya','tanya','punya','temu','tamu','laku','suku','paku'):l=m[1];suf=m[2]
  if l in K and ' ' not in K[l]:return K[l]+suf
  m=re.match('^(ku|kau|di)(.{3,})$',l)
  if m and m[2] in K and ' ' not in K[m[2]]:return m[1]+K[m[2]]+suf
  m=EPAT.search(l);i=l
  a=''
  if m and not(m[1] in('bela','rela','sela','beda','sen','ela','reda','debu','beta') and l not in(m[1],'di'+m[1],'me'+m[1],'mem'+m[1],'ber'+m[1])):
    x=l[:m.start()].replace('e','a');y=m[1];z=l[m.end():].replace('e','a')
    y=y if y in('dewa','dewata','setan','meja','daerah','mezbah','efod','kemah') else y.replace('e','i')
    l=x+y+z
  else:l=l.replace('e','a')
  l=re.sub('^bar(?=[bcdfgjklmnprstwy])','ba',l) if i.startswith('ber') and len(l)>6 else l
  l=re.sub('^tar(?=[bcdfgjklmnpstw])','ta',l) if i.startswith('ter') and len(l)>6 and i[:6]!='terang' else l
  l=l.replace('o','u')
  return l+suf
def kxd(s):
  s=re.sub(r'\bsangat (\w+)',r'\1 banar',s)
  s=re.sub(r'\banak perempuan','anak bini-bini',s);s=re.sub(r'\bnenek moyang','nini muyang',s);s=re.sub(r'\banak kecil','anak damit',s)
  def f(m):
    w=m[0];l=w.lower()
    if w in('Allah','Tuhan','Yesus','Kristus','Roh','Anak'):return w
    if w[0].isupper() and l not in K and l not in VOC and '-' not in w and not re.search('(nya|ku|mu)$',l):return w
    if w[0].isupper() and m.start()>0 and l not in K and not re.search(r'(^|[.!?:“] ?)$',s[:m.start()]) and '-' not in w:return w
    mm=re.match('^(.+)-(nya|mu|ku)$',l)
    if l in K:r=K[l]
    elif mm:r=kr(mm[1])+'-'+mm[2].capitalize()
    else:r=kr(l)
    return r[0].upper()+r[1:] if w[0].isupper() else r
  return re.sub(W,f,s)
VOC=set()
DIA={'jax':jax,'kxd':kxd}

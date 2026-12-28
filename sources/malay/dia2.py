"""Betawi (bew) and Banjar (bjn) from the plain Malay of malay.py"""
import re,importlib.util
W="[A-Za-zé'-]+"
def P(t):return dict(x.split('=',1) for x in t.replace('\n','|').split('|') if '=' in x)
_s=importlib.util.spec_from_file_location('dia_b','/root/w/malay/dia.py');bj=importlib.util.module_from_spec(_s);_s.loader.exec_module(bj)
VOC=set()
# ---------------- Betawi
B=P('''mendapat=dapet|mulai=mulai|sesama=sesame|sampai=sampe|ramai=rame|lantai=lante|tidak=kagak|tidakkah=kagak|bukan=bukan|bukankah=bukannye|jangan=jangan|akan=bakal|mau=mau|sudah=udah|belum=belon|ini=ini|itu=entu|begitu=begitu|begini=begini|seperti=kayak|seakan-akan=kayak|dia=die|ia=die|aku=aye|kau=lu|engkau=lu|kamu=lu pade|mereka=mereka|kami=kite|kita=kite|semua=semue|semuanya=semuenye|karena=lantaran|sebab=sebab|supaya=biar|kalau=kalo|bila=kalo|waktu=waktu|ketika=waktu|tapi=tapi|laki-laki=laki|perempuan=perempuan|istri=bini|suami=laki|istrinya=bininye|istrimu=bini lu|istriku=bini aye|suaminya=lakinye|besar=gede|besar-besar=gede-gede|kecil=kecil|pergi=pegi|bagaimana=gimane|bagaimanakah=gimane|mengapa=ngapain|mana=mane|apa=ape|apakah=ape|siapa=siape|siapakah=siape|berapa=berape|sekarang=sekarang|lihat=liat|melihat=ngeliat|dilihat=diliat|dilihatnya=diliatnye|tidur=tidur|ambil=ambil|mengambil=ngambil|bawa=bawa|membawa=ngebawa|dibawa=dibawa|dibawanya=dibawanye|beri=kasi|memberi=ngasi|memberikan=ngasiin|diberikan=dikasiin|diberi=dikasi|diberikannya=dikasiinnye|kuberikan=aye kasiin|diberinya=dikasinye|bicara=ngomong|berbicara=ngomong|berkata=ngomong|kata=kate|katanya=katenye|bapak=babe|bapaknya=babenye|bapakmu=babe lu|bapakku=babe aye|ibu=enyak|ibunya=enyaknye|ibumu=enyak lu|ibuku=enyak aye|saja=aje|hanya=cuma|lagi=lagi|juga=juga|dulu=dulu|besok=besok|malam=malem|rumah=rumah|air=aer|sungai=kali|sungai-sungai=kali-kali|bisa=bisa|dapat=bisa|boleh=boleh|kepada=ame|kepadanya=ame die|kepadamu=ame lu|kepadaku=ame aye|kepada-nya=ame Die|kepada-mu=ame Lu|kepada-ku=ame Aye|pada=di|untuk=buat|bagi=buat|oleh=ame|olehnya=ame die|oleh-nya=ame Die|dengan=ame|dengannya=ame die|denganmu=ame lu|denganku=ame aye|dengan-nya=ame Die|dengan-ku=ame Aye|dengan-mu=ame Lu|cepat=cepet|lama=lame|benar=bener|sana=sono|situ=situ|sini=sini|melakukan=ngelakuin|membuat=bikin|dibuat=dibikin|dibuatnya=dibikinnye|buat=bikin|menjadi=jadi|punya=punye|tentang=soal|harus=kudu|yaitu=yaitu|tahu=tau|mengetahui=tau|diketahui=ketauan|bagus=bagus|indah=bagus|cantik=cakep|sakit=sakit|pohon=puhun|negeri=negeri|hati=ati|hitam=item|hijau=ijo|hidup=idup|hilang=ilang|hari=ari|hujan=ujan|hutan=utan|habis=abis|hidung=idung|sebentar=sebentar|sesudah=abis|setelah=abis|antara=antare|lalu=terus|semoga=moga-moga|mungkin=kali|raja=raje|surga=sorge|datang=dateng|dalam=dalem|dekat=deket|empat=empat|dengar=denger|mendengar=ngedenger|didengar=didenger|segar=seger|simpan=simpen|menyimpan=nyimpen|teman=temen|senang=seneng|asam=asem|tajam=tajem|pendek=pendek|sampai=sampe|pandai=pinter|bodoh=bego|uang=duit|banyak=banyak|takut=takut|masuk=masuk|keluar=keluar|memakai=make|pakai=pake|dipakai=dipake|mencari=nyari|menyuruh=nyuruh|duduk=duduk|berdiri=bediri|berjalan=jalan|ingin=pengen|lebih=lebih|bertanya=nanya|menjawab=nyaut|jawab=saut|sahut=saut|orang tua=orang tue|tua=tue|muda=mude|marah=marah|pulau=pulo|kerbau=kebo|cahaya=cahaye|hamba=hambe|hambamu=hambe lu|hamba-mu=hambe Lu|hambaku=hambe aye|hamba-ku=hambe Aye|dan=ame|atau=ato|para=para|agar=biar|bunuh=bunuh|membunuh=ngebunuh|nama=name|anak-anak=anak-anak''')
B['dan']='dan'
KEEPE=set('paha dewa berhala dewata takhta permata raksa taurat hawa huma agama rasa unta kita cuma bisa juga bawa ngebawa dibawa di ke para yehuda sabda doa dosa'.split())
def betawi(s):
  s=re.sub(r'\bsangat (\w+)',r'\1 banget',s)
  s=re.sub(r'\banak perempuan','anak perempuan',s);s=re.sub(r'\banak laki-laki','anak laki',s)
  s=re.sub(r'\b[Kk]arena itu\b',lambda m:'Makanye' if m[0][0]=='K' else 'makanye',s)
  s=re.sub(r'\b([Aa])pa yang\b',r'\1pa nyang',s);s=re.sub(r'\byang\b','nyang',s);s=re.sub(r'\bYang\b','Nyang',s)
  def ending(l):
    if l in KEEPE:return l
    if l.endswith('a') and len(l)>2:return l[:-1]+'e'
    return l
  def root(l):
    if l in('nyang','apa'):return {'apa':'ape'}.get(l,l)
    if l in B:return B[l]
    if '-' in l:return '-'.join(root(x) if x else x for x in l.split('-'))
    m=re.match('^(.{3,})(nya|ku|mu)$',l);suf=''
    if m and (m[1] in VOC or m[1] in B) and l not in('hanya','tanya','bertanya','punya','jamu','semu','tamu','temu','bertemu','kaku','laku','berlaku','suku','paku','buku','siku'):
      l=m[1];suf={'nya':'nye','ku':' aye','mu':' lu'}[m[2]]
    if l in B and suf:return B[l]+suf
    m=re.match('^(ku|kau)(.{3,})$',l)
    if m and m[2] in VOC and l not in('kurang','kurban','kuasa','kudus','kuning','kunci','kumpul','kubur','kuda','kurus','kurnia'):return {'ku':'aye ','kau':'lu '}[m[1]]+root(m[2])+suf
    m=re.match('^di(.{3,})$',l)
    if m and m[1] in B and ' ' not in B[m[1]]:return 'di'+B[m[1]]+suf
    a=l
    if re.search('^(me|di|ber|ter|ke).{4,}kan$',a) or (a.endswith('kan') and a[:-2] not in VOC and not a.startswith(('pe','ke')) and (a[:-3] in VOC and len(a)>6 or len(a)>=8)):
      a=a[:-3];a=ending(a) if False else a;a+='in' if not a.endswith('i') else 'in'
    # active prefix
    if re.match('^me[a-z]{4,}',a) and a in(l,l[:-3]+'in') and not a.startswith(('merah','mereka','meja','memang','menang','mezbah','melayu','mesti','meski','merdeka','medan','megah','melata','menara','menantu','mentah','meterai','mempelai','merdu','merpati','mendung')):
      if a.startswith('meng'):a='ngh'+a[5:] if False else 'ng'+a[4:]
      elif a.startswith('meny'):a=a[2:]
      elif a.startswith('menc'):a='ny'+a[4:]
      elif a.startswith(('mend','menj','menz')):a='nge'+a[3:]
      elif a.startswith('memb'):a='nge'+a[3:]
      elif a.startswith(('memp','memf')):a='m'+a[4:] if not a.startswith('memper') else 'm'+a[3:]
      elif a.startswith('mem') or a.startswith('men'):a=a[2:]
      else:a='nge'+a[2:]
      a=re.sub('^ngg','ngg',a);a=re.sub('^ngh','ng',a)
      return (ending(a))+suf
    a=re.sub('^ber(?=[bcdfgjklmnprstwy])','be',a) if len(a)>6 and not a.startswith('berita') else a
    a=re.sub('^ter(?=[bcdfgjklmnpstw])','te',a) if len(a)>7 and not a.startswith(('teruna','terang')) else a
    return ending(a)+suf
  def f(m):
    w=m[0];l=w.lower()
    if w in('Allah','Tuhan','Yesus','Kristus','Roh'):return w
    q=re.match('^(Allah|Tuhan)(mu|ku|nya)$',w)
    if q:return q[1]+{'mu':' lu','ku':' aye','nya':'nye'}[q[2]]
    if re.match('^(Ku|Kau)[a-z]{3,}$',w) and re.sub('^(ku|kau)','',l) in VOC and l not in('kurang','kurban','kuasa','kudus','kuning','kunci','kumpul','kubur','kuda','kurus','kurnia','kuat','kulit','kursi','kuala'):return ('Lu ' if l.startswith('kau') else 'Aye ')+root(re.sub('^(ku|kau)','',l))
    st=m.start()==0 or re.search(r'(^|[.!?:;“] ?)$',s[:m.start()])
    if w[0].isupper() and l not in B and '-' not in w and (not st or l not in VOC and not re.search('(nya|ku|mu)$',l)):return w
    mm=re.match('^(.+)-(nya|mu|ku)$',l)
    if l in B:r=B[l]
    elif mm:r=root(mm[1])+{'nya':'-Nye','mu':' Lu','ku':' Aye'}[mm[2]]
    else:
      r=root(l)
    return r[0].upper()+r[1:] if w[0].isupper() else r
  s=re.sub(W,f,s)
  s=re.sub(r'\b(ame) (ame)\b',r'\1',s)
  return s
# ---------------- Banjar
bj.K.clear();bj.K.update(P('''tidak=kada|tidakkah=kadakah|bukan=lain|akan=pacang|sudah=sudah|belum=balum|ini=ini|itu=itu|begitu=kaya itu|begini=kaya ini|seperti=kaya|seakan-akan=kaya|mendapat=mandapat|aku=aku|kau=ikam|engkau=ikam|kamu=buhan ikam|dia=inya|ia=inya|mereka=buhannya|semua=samunyaan|semuanya=samunyaan|karena=karana|sebab=sabab|supaya=supaya|agar=supaya|kalau=amun|bila=amun|waktu=wayah|ketika=wayah|tapi=tapi|laki-laki=lalakian|perempuan=babinian|istri=bini|istrinya=bininya|istrimu=bini ikam|istriku=biniku|suami=laki|suaminya=lakinya|besar=ganal|besar-besar=ganal-ganal|kecil=halus|kecil-kecil=halus-halus|pergi=tulak|bagaimana=kayapa|bagaimanakah=kayapa|mengapa=kanapa|sekarang=wayahini|kita=kita|lihat=lihat|orang=urang|orang-orang=urang-urang|seorang=saurang|ibu=uma|ibunya=umanya|ibumu=uma ikam|ibuku=umaku|bapak=abah|bapaknya=abahnya|bapakmu=abah ikam|bapakku=abahku|saja=haja|hanya=hanya|bisa=kawa|dapat=kawa|boleh=bulih|mau=handak|ingin=handak|bicara=bapandir|berbicara=bapandir|berkata=baucap|kata=ujar|katanya=ujarnya|katamu=ujar ikam|kataku=ujarku|kepada=lawan|kepadanya=lawan inya|kepadamu=lawan ikam|kepadaku=lawan aku|kepada-nya=lawan-Nya|kepada-mu=lawan Pian|kepada-ku=lawan-Ku|dengan=lawan|dengannya=lawan inya|denganmu=lawan ikam|denganku=lawan aku|dengan-nya=lawan-Nya|dengan-mu=lawan Pian|dengan-ku=lawan-Ku|dan=wan|untuk=gasan|bagi=gasan|dari=matan|cepat=lakas|besok=isuk|pagi=baisukan|sore=kamarian|sekali=sakali|tahu=tahu|harus=musti|tentang=masalah|uang=duit|air=banyu|airnya=banyunya|cantik=bungas|indah=bungas|bagus=baik|marah=sarik|pohon=puhun|binatang=binatang|negeri=nagri|beri=bari|memberi=mambari|memberikan=mambariakan|diberikan=dibariakan|sangat=banar|sesudah=limbah|setelah=limbah|lalu=imbah itu|membuat=maulah|dibuat=diulah|dibuatnya=diulahnya|buat=ulah|kuda=kuda|rumah=rumah|jalan=jalan|panjang=panjang|tinggi=tinggi|takut=takutan|sembunyi=basumbunyi|semoga=mudahan|mungkin=pinanya|menangis=manangis|berdiri=badiri|duduk=duduk|tidur=guring|anjing=hadupan|ular=ular|bohong=bungul|banyak=banyak|celaka=cilaka|firman=firman|mencari=mancari|menjadi=manjadi|cari=cari|padi=banih|sawah=pahumaan|ladang=pahumaan|bodoh=bungul|pandai=pintar|bertemu=batamu|teman=kawan|hilang=hilang|jangan=jangan|para=para|lagi=lagi|punya=ampun|kambing=kambing|kampung=kampung|bersama=basama|sungai=sungai|ke=ka|musuh=musuh|berhala=barhala'''))
del bj.K['bohong']
def akan(l,r):
  if l.endswith('kan') and r.endswith('kan') and l[:-2] not in VOC and not l.startswith(('pe','ke')) and (len(l)>=8 or len(l)>6 and l[:-3] in VOC):return r[:-3]+('kan' if r[:-3].endswith('a') else 'akan')
  return r
def banjar(s):
  s=re.sub(r'\bsangat (\w+)',r'\1 banar',s)
  s=re.sub(r'\banak perempuan','anak binian',s);s=re.sub(r'\banak laki-laki','anak lakian',s);s=re.sub(r'\bnenek moyang','padatuan',s);s=re.sub(r'\banak-anak','kakanakan',s)
  s=re.sub(r'\bjangan (?=[a-z])','jangan ',s)
  def f(m):
    w=m[0];l=w.lower()
    if w in('Allah','Tuhan','Yesus','Kristus','Roh','Anak'):return w
    q=re.match('^(Allah|Tuhan)(mu|ku|nya)$',w)
    if q:return q[1]+{'mu':' ikam','ku':'ku','nya':'nya'}[q[2]]
    if re.match('^(Ku|Kau)[a-z]{3,}$',w) and re.sub('^(ku|kau)','',l) in VOC and l not in('kurang','kurban','kuasa','kudus','kuning','kunci','kumpul','kubur','kuda','kurus','kurnia','kuat','kulit','kursi','kuala'):return ('Pian ' if l.startswith('kau') else 'Ku')+bj.kr(re.sub('^(ku|kau)','',l))
    st=m.start()==0 or re.search(r'(^|[.!?:;“] ?)$',s[:m.start()])
    if w[0].isupper() and l not in bj.K and '-' not in w and (not st or l not in VOC and not re.search('(nya|ku|mu)$',l)):return w
    mm=re.match('^(.+)-(nya|mu|ku)$',l)
    if l in bj.K:r=bj.K[l]
    elif mm:r=akan(mm[1],bj.kr(mm[1]))+({'nya':'-Nya','ku':'-Ku'}.get(mm[2]) or ' Pian')
    else:
      m2=re.match('^(.{3,})mu$',l);m3=re.match('^(kau)(.{3,})$',l)
      if m2 and m2[1] in VOC and l not in('jamu','semu','tamu','temu','bertemu'):r=bj.kr(m2[1])+' ikam'
      elif m3 and m3[2] in VOC:r='ikam '+bj.kr(m3[2])
      else:r=bj.kr(l)
      r=akan(l,r)
      if 0 and l.endswith('kan') and r.endswith('kan') and l[:-2] not in VOC and (len(l)>=8 or len(l)>6 and l[:-3] in VOC):r=r[:-3]+'akan' if not r[:-3].endswith('a') else r[:-3]+'akan'[1:]
    if not st and w in('Kau','Engkau'):return 'Pian'
    return r[0].upper()+r[1:] if w[0].isupper() else r
  s=re.sub(W,f,s)
  return re.sub(r'\bLain (?=inya|aku|ikam)','Lain ',s)
def setvoc(v):VOC.update(v);bj.VOC.update(v)
DIA={'bew':betawi,'bjn':banjar}

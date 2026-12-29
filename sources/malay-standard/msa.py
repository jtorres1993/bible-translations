"""Standard Malay (zlm): 20 Old Testament books from the Indonesian TSI, 19 from the old Malay Bible (Klinkert 1879)."""
import json,re,sys
sys.path[:0]=['/root/w/malay']
R='/home/user/bible-translations/'
def rd(f):
  o={}
  for x in open('/root/w/msa/'+f).read().replace('\n','|').split('|'):
    if '=' in x:a,b=x.split('=',1);o[a.strip()]=b.strip()
  return o
M=rd('words.txt');N=rd('names.txt')
A=json.load(open(R+'existing/id/TL.json'));B=json.load(open(R+'existing/id/INDOBO.json'));KJ=json.load(open(R+'existing/en/KJV.json'))['books']
BS=json.load(open(R+'existing/en/BSB.json'))['books']
OT=list(KJ)[:39];MOD=[b for b in OT if b in B['books']];OLD=[b for b in OT if b not in MOD]
WD="[A-Za-zé’'\x01-]+"
CL='(lah|kah|nya|ku|mu|-Ku|-Mu|-Nya)?(lah|kah)?'
def low(l):
  if l in M:return M[l]
  m=re.match('^(.{2,}?)'+CL+'$',l)
  for suf in ('lah','kah','nya','ku','mu','-Ku','-Mu','-Nya','nyalah','mulah','kulah','nyakah'):
    if l.endswith(suf):
      a=l[:-len(suf)]
      if a in M:
        x=M[a]
        if ' ' in x and suf in('lah','kah') and 0:return x
        return x+suf
  for pre in ('ku','kau','se','ber','ter'):
    if l.startswith(pre) and l[len(pre):] in M and len(l)-len(pre)>4 and pre in('ku','kau'):return pre+M[l[len(pre):]]
  if '-' in l:
    p=l.split('-')
    q=[(low(x) or x) for x in p]
    if q!=p:return '-'.join(q)
  return None
def cap(w,r):return r[0].upper()+r[1:] if w[0].isupper() and r else r
def word(m,s):
  w=m[0];k=w.strip("’'")
  if not k:return w
  if 'lahan-lahan' in k.lower():return w
  if k in N:return w.replace(k,N[k])
  l=k[0].lower()+k[1:]
  if k.isupper() and len(k)>1:return w
  r=low(l)
  if r is None:return w
  return w.replace(k,cap(k,r))
FEM=re.compil if 0 else re.compile(r'\b(Lea|Rahel|Miryam|Mikhal|Mikal|Merab|perempuan|Ahola|Oholah|Samaria)\b')
NUM='satu|dua|tiga|empat|lima|enam|tujuh|lapan|sembilan|sepuluh|sebelas'
def malay(s):
  s=s.replace("’","’")
  s=re.sub(r'\b([Kk])akak laki-laki',lambda m:'Abang' if m[1]=='K' else 'abang',s)
  if not FEM.search(s):s=re.sub(r'\bkakak(?=\b|nya|mu|ku|-kakak)','abang',s);s=s.replace('abang-kakak','abang-abang')
  s=re.sub(r'\b([Pp])ada saat (itu|ini)\b',r'\1ada masa \2',s);s=re.sub(r'\b([Ss])aat (ini|itu)\b',lambda m:('M' if m[1]=='S' else 'm')+'asa '+m[2],s)
  s=re.sub(r'\b([Tt])empat tidur\b',lambda m:'Katil' if m[1]=='T' else 'katil',s)
  s=re.sub(r'\b(kaki|bukit|pinggang|hati) (punggung)\b',r'\1 \2',s)
  s=re.sub(r'\bumbai',r'umbai',s)
  s=re.sub(WD,lambda m:word(m,s),s)
  s=re.sub(r'\b([Tt])anggal ('+NUM+r')((?: belas| puluh(?: (?:'+NUM+'))?)?)\\b',lambda m:cap(m[1],'hari ')+('pertama' if m[2]=='satu' and not m[3] else 'ke'+m[2]+m[3]),s)
  s=re.sub(r'\b((?:di|me)?perbuat|dibuat) dari\b',r'\1 daripada',s)
  s=re.sub(r'\b((?:lebih|kurang) (?:[a-z-]+ )?)dari\b(?! mana)',r'\1daripada',s)
  s=re.sub(r'\b(berbeza|terdiri|sebahagian|seorang|salah satu|salah seorang) dari\b',r'\1 daripada',s)
  s=re.sub(r'\bkerana itu\b','kerana itu',s)
  s=re.sub(r'\bkamu semua(nya)?\b','kamu semua',s)
  s=re.sub(r'\b(mesti) (tidak)\b','tidak boleh',s);s=re.sub(r'\btidak mesti\b','tidak perlu',s)
  s=re.sub(r'\bberkahwin dengan mengahwini\b','berkahwin dengan',s)
  s=re.sub(r'\bpegawai-pegawai pegawai','pegawai-pegawai',s)
  s=re.sub(r'\bbahagian belakang belakang','bahagian belakang',s)
  s=re.sub(r'\bseluruh (kumpulan) kumpulan',r'seluruh \1',s)
  s=re.sub(r'\bjala-jala\b','jala',s)
  s=re.sub(r'(\d),(\d)(?!\d\d)',r'\1.\2',s);s=re.sub(r'(?<=\d)\.(?=\d{3}\b)',',',s)
  s=re.sub(r'\b(ketika)(yaitu|tatkala|orang|datanglah|suatu)\b',r'\1 \2',s).replace('ketika yaitu','ketika itu')
  s=re.sub(r'\b(se(?:olah-olah|akan-akan))-(?:olah|akan)\b',r'\1',s).replace('selama-lamanya-lamanya','selama-lamanya').replace('saudara-mara-saudara-mara','saudara-mara').replace('perundang-jemputan','perundangan')
  s=re.sub(r'\b([a-z]{3,}) \1\b(?!-)',r'\1',s)
  s=re.sub(r'  +',' ',s)
  return s
def lord(s,b,c,v):
  e=BS[b][c][v] or ''
  big=len(re.findall(r"\b(?:LORD|JEHOVAH)\b",e))
  small=len(re.findall(r'\bLord\b',e))
  s=re.sub(r'\b(Tuhan|TUHAN),? Hua\b','Tuhan ALLAH',s)
  if big and not small:s=re.sub(r'\bTuhan\b(?! ALLAH)','TUHAN',s)
  return s
O=rd('old.txt')
SKIP=set('pantas budak senang kebajikan undangan menaruh ditaruh taruh taruhlah kota perhimpunan bicara'.split())
VB='me[a-z]{3,}|di[a-z]{3,}|ber[a-z]{3,}|ter[a-z]{3,}|ku[a-z]{4,}|kau[a-z]{3,}|datang|jadi|menjadi|pergi|ada|masuk|keluar|turun|naik|binasa|tinggal|mati|hidup|lari|jatuh|hancur|kembali|tidak|tiada|makan|minum|duduk|tahu|habis|rebah|kena|roboh|rusak|percaya|takut|malu|suci|najis|sampai|bangkit|kekurangan|kelaparan'
KEEP='takut|hal|ingat|tahu|percaya|kasih|lupa|benci|rindu|ganti|ketakutan|setuju|sayang|yakin|harap|sadar|dahaga|lapar|kehendak'
PUN='adapun ataupun walaupun meskipun sungguhpun biarpun kendatipun sekalipun maupun ampun himpun berhimpun rumpun tahun bangun pimpun penghimpun menghimpun mengampun racun susun'.split()
DG='satu dua tiga empat lima enam tujuh lapan sembilan'.split()
def say(n):
  o=[]
  if n>=1000:o.append(('sejuta' if n//1000==1 else DG[n//1000-1]+' juta'));n%=1000
  if n>=100:o.append('seratus' if n//100==1 else DG[n//100-1]+' ratus');n%=100
  if n>=20:o.append(DG[n//10-1]+' puluh');n%=10
  elif n>=12:o.append(DG[n-11]+' belas');n=0
  elif n==11:o.append('sebelas');n=0
  elif n==10:o.append('sepuluh');n=0
  if n:o.append(DG[n-1])
  return ' '.join(o)
def val(w):
  if not w:return 1
  w=w.strip().replace('delapan','lapan').split();x=0
  for i in w:
    if i in DG:x+=DG.index(i)+1
    elif i=='puluh':x*=10
    elif i=='belas':x+=10
    elif i=='sepuluh':x+=10
    elif i=='sebelas':x+=11
  return x
DW='(?:satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh|sebelas)'
def big(s):
  s=s.replace('beribu laksa','berpuluh-puluh ribu').replace('berlaksa-laksa','berpuluh-puluh ribu')
  D='((?:'+DW+' puluh |'+DW+' belas |)(?:'+DW+' )?)'
  def g(m):
    k,l,r=0,0,0;t=m[0].strip()
    a=re.match('^(?:(.*?)keti|)(.*)$',t);k=0
    if 'keti' in t:x,t=t.split('keti',1);k=1 if x.strip()=='se' else val(x)
    if 'laksa' in t:x,t=t.split('laksa',1);l=1 if x.strip()=='se' else val(x)
    if 'ribu' in t:x=t.split('ribu')[0];r=1 if x.strip()=='se' else val(x)
    return say(k*100+l*10+r)+' ribu'+(' ' if m[0].endswith(' ') else '')
  P=r'\b(?:(?:se|'+DW+r'(?: puluh| belas)? )keti\b ?)?(?:(?:se|'+DW+r'(?: puluh| belas)? )laksa\b ?)?(?:(?:se|'+DW+r' )ribu\b)?'
  def h(m):
    if not re.search('keti|laksa',m[0]):return m[0]
    r=g(m) if m[0][0].islower() else None
    return r or cap(m[0],g(re.match('(?s)(.*)',m[0].lower())))
  return re.sub(P,h,s,flags=re.I)
def lite(s):
  s=big(s)
  s=re.sub(r'\borang-orang kafir\b','bangsa-bangsa lain',s)
  s=s.replace("’","'")
  s=re.sub(r'\bdari ?pada\b','daripada',s);s=re.sub(r'\bDari ?pada\b','Daripada',s)
  s=re.sub(r'\b([Mm])ereka itu\b',r'\1ereka',s)
  s=re.sub(r'\b([a-zA-Z-]{2,}?)pun\b',lambda m:m[0] if m[0].lower() in PUN else m[1]+' pun',s)
  s=re.sub(r'\b[Ss]erwa (sekalian|segala) alam\b','semesta alam',s);s=re.sub(r'\b[Ss]eru sekalian alam\b','semesta alam',s)
  s=re.sub(r'\b[Ss]ama sekali\b',lambda m:m[0],s)
  s=re.sub(r'\b(orang|bangsa|segala) kafir\b',lambda m:('segala ' if m[1]=='segala' else '')+'bangsa lain',s)
  s=re.sub(r'\b[Pp]ada sekali peristiwa,? ?(pada)?',lambda m:cap(m[0],'pada suatu ketika')+(',' if m[1] else '')+(' pada' if m[1] else ''),s)
  s=re.sub(r'\b[Oo]leh karena\b',lambda m:cap(m[0],'oleh kerana'),s);s=re.sub(r'\bkarena sebab\b','kerana',s)
  s=re.sub(r'\b[Oo]rang isi\b',lambda m:cap(m[0],'penduduk'),s);s=re.sub(r'\bisi negeri\b','penduduk negeri',s)
  ST=r'(^|(?<=[.!?:;“‘"] ))'
  for _ in range(2):
    s=re.sub(ST+r'(Sebermula|Hata|Hatta|Arakian|Syahdan|Maka|Bahwa|Bermula|Kelakian|Shahdan)\b,? *(\w)',lambda m:m[1]+m[3].upper() if m[2]!='Bahwa' or m[3] else m[0],s)
  s=re.sub(r', maka ((?:'+VB+r')(?:lah)?\b)',lambda m:', lalu '+m[1] if m[1].endswith('lah') else ', maka '+m[1],s)
  # "akan" before the object of a verb is old usage
  s=re.sub(r'\b(orang)lah akan ',r'\1 ',s)
  s=re.sub(r'\b((?:me|di|ku|kau|ber)[a-z-]{3,}(?:nya|lah|Nya)?|oleh\w*|orang|baginda|Kau[a-z]+|Ku[a-z]+|di[a-z]+-Nya) akan (?!(?:'+VB+r')\b)',lambda m:m[0] if m[1] in('dirinya','demikian','kepada','kepadanya','bahawa','berita') else m[1]+' ',s)
  s=re.sub(r'\b(?<!hal )(?!(?:'+KEEP+r')\b)([a-z]+) akan (mereka|dia|daku|dikau|kamu|engkau|aku|kami)\b(?! (?:'+VB+r')\b)',r'\1 \2',s)
  s=re.sub(r'\bada ([a-z]+)lah\b',r'ada \1lah',s)
  s=re.sub(r'\badalah (ia|dia) (?=(?:itu )?[a-z])',r'\1 ',s) if 0 else s
  s=re.sub(r'\bia itu\b(?=[ ,;.])','ia',s)
  s=re.sub(r'\b(\w[\w-]*)( adanya)(?=[.;,!?])',r'\1',s)
  s=re.sub(r'\b[Hh]endaklah (kiranya )?(?=(aku|kami)\b)',lambda m:cap(m[0],'biarlah '),s)
  def f(m):
    w=m[0];l=w[0].lower()+w[1:]
    if l in O:
      r=O[l];return cap(w,r)
    for suf in('nya','ku','mu','lah','kah','-Nya','-Ku','-Mu'):
      if l.endswith(suf) and l[:-len(suf)] in O and O[l[:-len(suf)]]:return cap(w,O[l[:-len(suf)]]+suf)
    return w
  s=re.sub(WD,f,s)
  s=re.sub(r"\b((?:se\w+|suatu|barang)(?: [\w'-]+)? pun) tidak(?: ada)? yang\b",lambda m:cap(m[0],'tidak ada '+m[1][0].lower()+m[1][1:]+' yang'),s,flags=re.I)
  s=re.sub(r'\b([Tt])idak(lah)?( juga| lagi)? (aku|kami|kita|engkau|kamu|ia|mereka|dia|baginda|Engkau|Ia|Aku)\b(?! (?:itu|ini|yang)\b)( (?:akan|dapat|boleh|mau|hendak|telah|pernah)\b)?',lambda m:cap(m[1],m[4])+' tidak'+(m[3] or '')+(m[5] or ''),s)
  s=re.sub(r'\b([Dd])ari pada',r'\1aripada',s);s=re.sub(r'\borang orang asing','orang asing',s)
  s=re.sub(r'\bAdapun akan (?!'+VB+')','Tentang ',s);s=re.sub(r'(^|[.!?] )Akan (?!'+VB+')',lambda m:m[1]+'Tentang ',s)
  s=re.sub(r'\bbunga air mawar','bunga mawar',s);s=re.sub(r'\bdari kerana','kerana',s);s=re.sub(r'\bdari karena','kerana',s)
  s=re.sub(r' +([,.;:!?])',r'\1',s);s=re.sub(r'^[ ,;]+','',s);s=re.sub('  +',' ',s)
  s=re.sub(r'(^|[.!?] )([a-z])',lambda m:m[1]+m[2].upper(),s)
  return s
def old(s,b,c,v):
  s=lite(re.sub(r'\bPadang Tiah\b','padang gurun',s))
  if b=='Psalms' and c==135:s=re.sub('^Tentang Dia','Kepada Dia',s)
  s=lord(s,b,c,v)
  s=malay(re.sub(r'\b('+'|'.join(SKIP)+r')(?=\b|nya|ku|mu)',lambda m:'\1'.join(m[1]),s)).replace('\1','')
  return re.sub(r'\b([Ii])a tu\b',r'\1aitu',s)
def verse(b,c,v):
  t=(B if b in MOD else A)['books'][b][c][v]
  if not t:return None
  return malay(t) if b in MOD else old(t,b,c,v)
if __name__=='__main__':
  if sys.argv[1:]:
    for r in sys.argv[1:]:
      b,cv=r.rsplit(' ',1);c,vv=cv.split(':');a,z=(vv.split('-')+[vv])[:2]
      for j in range(int(a),int(z)+1):print(b[:5],c,j,(B if b in MOD else A)['books'][b][int(c)-1][j-1],'\n    ',verse(b,int(c)-1,j-1))
  else:
    o={b:[[verse(b,i,j) for j in range(len(c))] for i,c in enumerate(KJ[b])] for b in OT}
    json.dump(o,open('/root/w/msa/zlm.json','w'),ensure_ascii=False);print(sum(bool(v) for b in o.values() for c in b for v in c))

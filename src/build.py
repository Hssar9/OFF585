import sys,json,re,warnings
warnings.filterwarnings('ignore')
sys.path.insert(0,'.')
from cards_base import C as OLD
from cards26 import N as NEW
from terms import T as TERMS
import eng_to_ipa as ipa
from collections import Counter
TOP={'fem':['FEM & trusses','اجزای محدود و خرپا'],'la':['Matrices & linear systems','ماتریس و دستگاه خطی'],'dyn':['SDOF dynamics','دینامیک یک درجه آزادی'],'proc':['Stochastic processes','فرایند تصادفی و طیف'],'prob':['Probability & distributions','احتمال و توزیع‌ها'],'ext':['Extremes & long-term','مقادیر حدی و بلندمدت'],'reg':['Regression & models','رگرسیون و مدل‌ها']}
FS='formula sheet 2026 (1).pdf'
APPK=[(r'Rayleigh',2,'Rayleigh'),(r'Gumbel',2,'Gumbel'),(r'Weibull',2,'Weibull'),(r'quantile|z = 1',6,'Gaussian table'),(r'DAF|amplification',8,'DAF'),(r'ωₙ|damping ratio|ζ',7,'Equation of motion, ωₙ, ξ'),(r'spectral moment|mₙ|spectrum',4,'Spectral moments, S(ω)'),(r'T_z|up-crossing',5,'T_z'),(r'regression|R²',4,'Linear regression'),(r'Cov|correlation coefficient',3,'Covariance, correlation'),(r'long-term integral|F_long',4,'Long-term distribution'),(r'truss|bar',11,'Truss element matrices'),(r'beam',12,'Beam shape functions'),(r'Variance|variance',3,'Basic statistics'),(r'Bᵀ|B matrix|∫ Bᵀ',10,'k = ∫BᵀcB dV')]
cnt=Counter(); cards=[]
def years(s):
    return sorted({int('20'+y) for y in re.findall(r'E(\d\d)',s or '')},reverse=True)
for c in OLD:
    cnt[c['t']]+=1; cid=f"{c['t']}-{cnt[c['t']]:02d}"
    ys=years(c['s']); txt=c['qe']+' '+c['ae']
    app=[]
    for pat,p,name in APPK:
        if re.search(pat,txt) and not any(a[0]==p for a in app): app.append([p,name])
    typ='fo' if re.search(r'[=√∫]',c['ae']) and re.search(r'formula|What is|Equation|matrix',c['qe']) else 'th'
    if c['qe'].startswith(('When','Why','How do you choose','Which')) : typ='se' if 'When' in c['qe'] or 'Which' in c['qe'] else typ
    pri='P1' if 2026 in ys else ('P2' if ys else ('P3' if c['t']=='reg' else 'P2'))
    src=[[f"{y} exam",q] for y,q in []]
    srcs=[]
    for part in re.split(r'\s*·\s*',c['s'] or ''):
        m=re.match(r'E(\d\d)\s*(.*)',part)
        if m: srcs.append([f"OFF585 exam 20{m.group(1)}",m.group(2)])
    cards.append(dict(id=cid,topic=c['t'],sub='',type=typ,pri=pri,diff=1,years=ys,origin='concept',qe=c['qe'],qf=c['qf'],ae=c['ae'],af=c['af'],src=srcs,app=app,pre=[],info=dict(todo=1)))
for c in NEW:
    d=dict(origin='concept',sub='',pre=[],app=[],src=[]); d.update(c); cards.append(d)
ids=[c['id'] for c in cards]; assert len(ids)==len(set(ids))
def find(sub,t=None):
    r=[c['id'] for c in cards if sub.lower() in c['qe'].lower() and (t is None or c['topic']==t)]
    assert r, sub; return r[0]
papers=[dict(id='x2026',title=['OFF585 exam 2026 (authentic questions)','امتحان OFF585 سال ۲۰۲۶ (سؤال‌های واقعی)'],minutes=240,note=['Questions from the real 2026 exam. Model answers are mine (no official solution); marking guidance is estimated.','سؤال‌ها از امتحان واقعی ۲۰۲۶. جواب‌های نمونه را خودم نوشته‌ام (حل رسمی وجود ندارد) و راهنمای نمره‌دهی تخمینی است.'],
  parts=[['1a',2.5,find('pinned at one end and loaded perpendicular')],['1b',2.5,find('polynomial of order p')],['1c',2.5,find('DOFs of one truss element')],['1d',2.5,'e26-q1-d'],['2',20,'e26-q2-int'],['3a',5,find('Order the sets')],['3b',5,'e26-q3-b'],['3c',5,find('which part is aleatory')],['3d',5,'e26-q3-d'],['4a–b',12,'e26-q4-ab'],['4c',6,'e26-q4-c'],['4d',6,'e26-q4-d'],['4e',6,'e26-q4-e'],['5a',5,'e26-q5-a'],['5b',5,'e26-q5-b'],['5c',5,'e26-q5-c'],['5d',5,'e26-q5-d']]),
 dict(id='mockA',title=['Mock exam A (generated, 2026 style)','امتحان آزمایشی A (ساخته‌شده، به سبک ۲۰۲۶)'],minutes=90,note=['A generated short mock in the 2026 style. It does not predict the real exam; marks are estimated.','یک امتحان آزمایشی کوتاه به سبک ۲۰۲۶. پیش‌بینی امتحان واقعی نیست و نمره‌ها تخمینی‌اند.'],
  parts=[['1',5,'e26-q1-d2'],['2',5,'e26-q1-a-se'],['3',10,'e26-q2-09'],['4',5,'e26-q3-b-v'],['5',5,'sel-01'],['6',5,'err-01'],['7',5,'err-02'],['8',10,find('Variance of an SDOF response')]])]
# dictionary
D={}
for f in ['/mnt/user-data/uploads/1724ea19-dict1.txt','/mnt/user-data/uploads/589b39fb-dict2.txt','/home/claude/fc/src/extra_dict.txt']:
    for line in open(f,encoding='utf8'):
        p=line.rstrip('\n').split('|')
        if len(p)>=3 and p[0]: D[p[0].lower()]=[p[1],p[2],(p[3] if len(p)>3 else '')]
IR=json.load(open('/home/claude/fc/dict.json'))['IR']
V={'iː':'ی','i':'ی','ɪ':'ِ','eɪ':'ِی','e':'ِ','ɛ':'ِ','æ':'َ','ɑ':'ا','ɔ':'ا','oʊ':'و','o':'و','ʊ':'ُ','u':'و','ʌ':'َ','ə':'ِ','aɪ':'ای','aʊ':'او','ɔɪ':'اُی','ɝ':'ِر','ɚ':'ِر','ər':'ِر'}
Cn={'tʃ':'چ','dʒ':'ج','p':'پ','b':'ب','t':'ت','d':'د','k':'ک','g':'گ','f':'ف','v':'و','θ':'ث','ð':'ذ','s':'س','z':'ز','ʃ':'ش','ʒ':'ژ','h':'ه','m':'م','n':'ن','ŋ':'نگ','l':'ل','r':'ر','j':'ی','w':'و'}
INIT={'ɪ':'اِ','e':'اِ','ɛ':'اِ','æ':'اَ','ʌ':'اَ','ə':'اِ','ʊ':'اُ','i':'ای','iː':'ای','u':'او','ɑ':'آ','ɔ':'آ','oʊ':'او','o':'او','aɪ':'آی','aʊ':'آو','eɪ':'اِی','ɝ':'اِر','ɚ':'اِر','ɔɪ':'اُی'}
def fa_pron(ip):
    s=re.sub(r'[ˈˌ]','',ip); out=[]
    for w in s.split():
        i=0; first=True; res=''
        while i<len(w):
            for L in (2,1):
                seg=w[i:i+L]
                if L==2 and seg in Cn: res+=Cn[seg]; i+=2; first=False; break
                if seg in V or seg in INIT:
                    res+= (INIT.get(seg,'ا'+V.get(seg,'')) if first else V.get(seg,'')); i+=L; first=False; break
                if L==1:
                    res+=Cn.get(seg,''); i+=1; first=False
        out.append(res)
    return ' '.join(out)
def get_ipa(w):
    r=ipa.convert(w)
    return '' if '*' in r else r
words=list(D.keys())+list(TERMS.keys())
IPA={}
for w in words:
    r=get_ipa(w.replace('-',' '))
    if r: IPA[w]=[r,fa_pron(r)]
TT={k:list(v) for k,v in TERMS.items()}
data=dict(version='2026-12-17.b1',topics=TOP,cards=cards,papers=papers,formulaSheet=dict(file=FS,pages={1:'Table of contents',2:'Probabilistic models (Poisson, exponential, Gaussian, Gumbel, Rayleigh, Weibull)',3:'Basic statistics; sample characteristics; transformation of variables',4:'Joint distribution; long-term distribution; linear regression; stationary processes (R, S, spectral moments)',5:'T_z; derivative spectra',6:'Standard Gaussian table',7:'Integration & derivatives; trigonometry; equation of motion (T, ωₙ, ξ)',8:'DAF; phase angle',9:'Solid mechanics: truss and Euler–Bernoulli beam equations',10:'Basic element matrices (k, m, f)',11:'Force matrices; coordinate transformation T; truss N, B, k',12:'Truss mass and force; beam shape functions',13:'Beam B, k, m, f',14:'Inverse of a 2×2 matrix'}))
js='window.FC2='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\nwindow.FC2DICT='+json.dumps(dict(D=D,IR=IR,IPA=IPA,T=TT),ensure_ascii=False,separators=(',',':'))+';\n'
open('data2.js','w').write(js)
print(len(cards),len(js.encode()),Counter(c['type'] for c in cards),Counter(c['pri'] for c in cards),len(IPA))
print(fa_pron(get_ipa('stiffness')),fa_pron(get_ipa('probability')),fa_pron(get_ipa('matrix')),fa_pron(get_ipa('ergodic')))

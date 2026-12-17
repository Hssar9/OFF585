/* OFF585 learning system: FSRS flashcards, practice, exam simulation, vocabulary, dashboard, backup.
   Needs: window.FC2 (content), window.FC2DICT (dictionary), window.FSRS (ts-fsrs UMD), window.katex. */
(function(){
'use strict';
var DATA=window.FC2, DIC=window.FC2DICT||{D:{},IR:{},IPA:{},T:{}}, root=document.getElementById('fcx');
if(!root||!DATA) return;
root.classList.add('nodict');
var CARDS=DATA.cards, BYID={}, TOP=DATA.topics;
CARDS.forEach(function(c){BYID[c.id]=c;});
var TYPES={th:['Theory','تئوری'],fo:['Formula','فرمول'],se:['Formula selection','انتخاب فرمول'],ca:['Calculation','محاسبه'],de:['Derivation','اثبات'],er:['Error detection','پیدا کردن اشتباه'],ap:['Formula sheet','برگه‌ی فرمول'],re:['Concept recognition','تشخیص مفهوم'],co:['Comparison','مقایسه'],in:['Full exam problem','مسئله‌ی کامل امتحان']};
var ORIG={exam:['Original exam question','سؤال اصلی امتحان'],adapted:['Adapted exam question','سؤال امتحان با تغییر'],generated:['New practice question','سؤال تمرینی جدید'],concept:['Concept card','کارت مفهومی']};

/* ------------------------------------------------ storage: IndexedDB with localStorage fallback */
var KEY='off585-fc-v3', OLDKEY='off585-fc-v2', S=null, dbp=null;
function idb(){ if(dbp) return dbp; dbp=new Promise(function(res){ try{var r=indexedDB.open('off585fc',1);
  r.onupgradeneeded=function(){r.result.createObjectStore('kv');}; r.onsuccess=function(){res(r.result);}; r.onerror=function(){res(null);};}catch(e){res(null);} }); return dbp; }
function idbGet(){return idb().then(function(db){ if(!db) return null; return new Promise(function(res){try{var t=db.transaction('kv').objectStore('kv').get(KEY);t.onsuccess=function(){res(t.result||null);};t.onerror=function(){res(null);};}catch(e){res(null);}});});}
var saveT=null;
function save(){ clearTimeout(saveT); saveT=setTimeout(saveNow,300); }
function saveNow(){ var s=JSON.stringify(S); try{localStorage.setItem(KEY,s);}catch(e){}
  idb().then(function(db){ if(db) try{db.transaction('kv','readwrite').objectStore('kv').put(s,KEY);}catch(e){} }); }
function blank(){return {v:3,cards:{},log:[],bm:{},vocab:{},days:{},set:{newPerDay:15,examDate:'',fs:100,rate:0.9},created:Date.now()};}

/* ------------------------------------------------ FSRS */
var F=window.FSRS, sched=F.fsrs(F.generatorParameters({enable_fuzz:true,request_retention:0.9}));
var R={again:F.Rating.Again,hard:F.Rating.Hard,good:F.Rating.Good,easy:F.Rating.Easy};
function revive(c){ if(!c) return null; var o=Object.assign({},c); o.due=new Date(c.due); if(c.last_review) o.last_review=new Date(c.last_review); return o; }
function getCard(map,id){ return revive(map[id]); }
function review(map,id,rating){ var now=new Date(), c=getCard(map,id)||F.createEmptyCard(now);
  var r=sched.next(c,now,rating), nc=r.card; map[id]=Object.assign({},nc,{due:nc.due.toISOString(),last_review:nc.last_review?nc.last_review.toISOString():null}); return nc; }
function preview(map,id){ var now=new Date(), c=getCard(map,id)||F.createEmptyCard(now), p=sched.repeat(c,now), o={};
  [['again',R.again],['hard',R.hard],['good',R.good],['easy',R.easy]].forEach(function(x){o[x[0]]=p[x[1]].card.due;}); return o; }
function ivl(d){ var m=(d-new Date())/60000; if(m<60) return Math.max(1,Math.round(m))+(fa()?' دقیقه':' min'); var h=m/60; if(h<24) return Math.round(h)+(fa()?' ساعت':' h'); var dd=h/24; return (dd<30?Math.round(dd)+(fa()?' روز':' d'):Math.round(dd/30)+(fa()?' ماه':' mo')); }
function status(id){ var c=S.cards[id]; if(!c) return 'new'; var st=c.stability||0; if(c.lapses>=2||c.difficulty>=7.5) return 'hard'; return st>=21?'mastered':'learning'; }
function isDue(id,now){ var c=S.cards[id]; return c&&new Date(c.due)<=now; }

/* ------------------------------------------------ helpers */
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;}
function btn(c,h,f,title){var b=el('button',c,h);b.type='button';if(title){b.title=title;b.setAttribute('aria-label',title);}if(f)b.onclick=function(e){e.stopPropagation();f(e);};return b;}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function fa(){return !!S.set.ui_fa;}
function L(en,f){return fa()?f:en;}
function today(){var d=new Date();return Math.floor((d.getTime()-d.getTimezoneOffset()*60000)/86400000);}
function dayRec(){var t=today();S.days[t]=S.days[t]||{n:0,sec:0,nw:0};return S.days[t];}
function streak(){var t=today(),n=0;if(!S.days[t]||!S.days[t].n)t--;while(S.days[t]&&S.days[t].n){n++;t--;}return n;}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=a[i];a[i]=a[j];a[j]=x;}return a;}
var PRI={P1:1,P2:2,P3:3,P4:4};

/* math + tappable words. $$..$$ display, $..$ inline. English text gets word spans. */
function rich(s,words){
  var out='', re=/\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g, last=0, m;
  function txt(t){ var e=esc(t); return words?e.replace(/[A-Za-z][A-Za-z'\-]*[A-Za-z]|[A-Za-z]/g,function(w){return '<span class="fcw">'+w+'</span>';}):e; }
  while((m=re.exec(s))){ out+=txt(s.slice(last,m.index)); var tex=m[1]||m[2], disp=!!m[1];
    try{ out+=(disp?'<div class="x5-mathd">':'<span class="x5-math">')+window.katex.renderToString(tex,{displayMode:disp,throwOnError:false,strict:'ignore'})+(disp?'</div>':'</span>'); }catch(e){ out+='<code>'+esc(tex)+'</code>'; }
    last=re.lastIndex; }
  return out+txt(s.slice(last));
}
function block(cls,s,isFa){ var d=el('div',cls+(isFa?' x5-fa':' x5-en')); d.setAttribute('dir',isFa?'rtl':'ltr'); if(isFa) d.lang='fa'; d.innerHTML=rich(s||'',!isFa); return d; }
function plain(s){ return String(s||'').replace(/\$\$?([^$]+)\$\$?/g,' ').replace(/\\[a-z]+/g,' ').replace(/[{}_^]/g,' '); }

/* ------------------------------------------------ speech */
var voice=null;
function pickVoice(){ try{ var vs=speechSynthesis.getVoices(); voice=vs.find(function(v){return /en[-_]GB/i.test(v.lang);})||vs.find(function(v){return /^en/i.test(v.lang);})||null; }catch(e){} }
if('speechSynthesis' in window){ pickVoice(); speechSynthesis.onvoiceschanged=pickVoice; }
function speak(t){ if(!('speechSynthesis' in window)){ toast(L('Speech is not available on this device.','تلفظ صوتی روی این دستگاه در دسترس نیست.')); return; }
  try{ speechSynthesis.cancel(); var u=new SpeechSynthesisUtterance(plain(t)); u.lang=voice?voice.lang:'en-GB'; if(voice) u.voice=voice; u.rate=S.set.rate||0.9; speechSynthesis.speak(u);}catch(e){} }
function toast(t){ var x=el('div','x5-toast',esc(t)); document.body.appendChild(x); setTimeout(function(){x.remove();},2600); }

/* ------------------------------------------------ vocabulary popup */
var POS={n:'اسم · noun',v:'فعل · verb',adj:'صفت · adjective',adv:'قید · adverb',prep:'حرف اضافه · preposition',conj:'حرف ربط · conjunction',pron:'ضمیر · pronoun',det:'معرّف · determiner',num:'عدد · number',abbr:'مخفف · abbreviation'};
function cands(w){var c=[w],IR=DIC.IR,add=function(x){if(x&&x.length>1&&c.indexOf(x)<0)c.push(x);};
  if(IR[w])add(IR[w]);
  [['ies','y'],['ied','y'],['ier','y'],['ily','y'],['ally',''],['ly',''],['es',''],['s','']].forEach(function(p){if(w.length>p[0].length+1&&w.slice(-p[0].length)===p[0]&&!(p[0]==='s'&&/ss$/.test(w)))add(w.slice(0,-p[0].length)+p[1]);});
  [['ing',3],['ed',2],['er',2],['est',3]].forEach(function(p){if(w.length>p[1]+2&&w.slice(-p[1])===p[0]){var s=w.slice(0,-p[1]);add(s);add(s+'e');if(/([b-df-hj-np-tv-z])\1$/.test(s))add(s.slice(0,-1));}});
  if(w.indexOf('-')>0){add(w.replace(/-/g,''));var ps=w.split('-');add(ps[ps.length-1]);}
  return c;}
function lookup(w){ w=w.toLowerCase(); if(DIC.T[w]) return {key:w,term:DIC.T[w]};
  var c=cands(w); for(var i=0;i<c.length;i++){ if(DIC.T[c[i]]) return {key:c[i],term:DIC.T[c[i]]}; if(DIC.D[c[i]]) return {key:c[i],e:DIC.D[c[i]]}; } return null; }
var pop=el('div','x5-pop'); pop.hidden=true; document.body.appendChild(pop);
function closePop(){ pop.hidden=true; root.querySelectorAll('.fcw.on').forEach(function(x){x.classList.remove('on');}); }
function phraseAt(span){ // longest technical term containing this word (up to 4 words)
  var par=span.closest('.x5-en'); if(!par) return null; var ws=[].slice.call(par.querySelectorAll('.fcw')), i=ws.indexOf(span), best=null;
  for(var a=Math.max(0,i-3);a<=i;a++) for(var b=Math.min(ws.length-1,i+3);b>=i;b--){ if(b-a<1) continue;
    var ph=ws.slice(a,b+1).map(function(x){return x.textContent.toLowerCase();}).join(' ');
    var hit=DIC.T[ph]?ph:(DIC.T[ph.replace(/s$/,'')]?ph.replace(/s$/,''):null);
    if(hit&&(!best||b-a>best.n)) best={key:hit,n:b-a,spans:ws.slice(a,b+1)}; }
  return best; }
function showPop(span){
  closePop(); var ph=phraseAt(span), w=span.textContent, r, spans=[span];
  if(ph){ r={key:ph.key,term:DIC.T[ph.key]}; spans=ph.spans; } else r=lookup(w);
  spans.forEach(function(s){s.classList.add('on');});
  var key=r?r.key:w.toLowerCase(), ip=DIC.IPA[key]||DIC.IPA[w.toLowerCase()];
  var h='<div class="x5-pop-h"><b>'+esc(r?r.key:w)+'</b>';
  h+='<span class="x5-pop-b"><button type="button" data-a="say" aria-label="Pronounce">🔊</button><button type="button" data-a="save" aria-label="Save word">'+(S.vocab[key]?'★':'☆')+'</button></span></div>';
  if(ip) h+='<div class="x5-pop-ipa">/'+esc(ip[0])+'/ <span dir="rtl" lang="fa">'+esc(ip[1])+'</span></div>';
  if(r&&r.term){ var t=r.term; h+='<div class="x5-pop-fa" dir="rtl" lang="fa">'+esc(t[0])+'</div><div class="x5-pop-d"><b>Meaning:</b> '+esc(t[1])+'</div><div class="x5-pop-d"><b>In OFF585:</b> '+esc(t[2])+'</div><div class="x5-pop-ex">'+esc(t[3])+'</div><div class="x5-pop-exf" dir="rtl" lang="fa">'+esc(t[4])+'</div>'; }
  else if(r){ h+='<div class="x5-pop-pos">'+esc(POS[r.e[0]]||r.e[0]||'')+'</div><div class="x5-pop-fa" dir="rtl" lang="fa">'+esc(r.e[1])+'</div>'+(r.e[2]?'<div class="x5-pop-ex">'+esc(r.e[2])+'</div>':''); }
  else h+='<div class="x5-pop-fa" dir="rtl" lang="fa">این کلمه در دیکشنری محلی نیست. با دکمه‌ی «فا» ترجمه‌ی کل جمله را ببین.</div>';
  pop.innerHTML=h; pop.hidden=false;
  pop.querySelector('[data-a=say]').onclick=function(e){e.stopPropagation();speak(r?r.key:w);};
  pop.querySelector('[data-a=save]').onclick=function(e){e.stopPropagation(); if(S.vocab[key]) delete S.vocab[key]; else S.vocab[key]={added:Date.now(),c:null}; save(); this.textContent=S.vocab[key]?'★':'☆'; toast(S.vocab[key]?L('Saved to your word list','به فهرست لغت‌هایت اضافه شد'):L('Removed','حذف شد'));};
  var b=span.getBoundingClientRect(), pw=Math.min(320,window.innerWidth-16); pop.style.width=pw+'px';
  pop.style.left=Math.min(Math.max(8,b.left+b.width/2-pw/2),window.innerWidth-pw-8)+'px';
  var top=b.bottom+8; pop.style.top=(top+pop.offsetHeight>window.innerHeight-8?Math.max(8,b.top-pop.offsetHeight-8):top)+'px';
}
root.addEventListener('click',function(e){var s=e.target.closest&&e.target.closest('.fcw'); if(s){e.stopPropagation();e.preventDefault();showPop(s);}});
document.addEventListener('click',function(e){ if(!pop.hidden&&!pop.contains(e.target)&&!(e.target.closest&&e.target.closest('#fcx .fcw'))) closePop(); },true);
window.addEventListener('scroll',closePop,{passive:true});

/* ------------------------------------------------ info sheet (ⓘ) */
var sheet=el('div','x5-sheet'); sheet.hidden=true; document.body.appendChild(sheet);
function openInfo(c){
  closePop(); var i=c.info||{}, box=el('div','x5-sheet-in'); sheet.innerHTML=''; sheet.appendChild(box);
  var head=el('div','x5-sheet-h'); head.appendChild(el('b','',L('Explanation','توضیح کامل'))); head.appendChild(btn('x5-ib','✕',function(){sheet.hidden=true;},L('Close','بستن'))); box.appendChild(head);
  function sec(t,tf,body,isFa){ if(!body) return; var d=el('details','x5-sec'); d.open=true; d.appendChild(el('summary','',esc(L(t,tf)))); d.appendChild(block('x5-sec-b',body,isFa)); box.appendChild(d); }
  if(i.todo) box.appendChild(el('p','x5-note',L('A full step-by-step explanation for this card is planned for a later batch. For now you get the Persian explanation, the formula-sheet pages and the sources.','توضیح کامل مرحله‌به‌مرحله برای این کارت در مرحله‌های بعد اضافه می‌شود. فعلاً توضیح فارسی، صفحه‌های برگه‌ی فرمول و منابع را داری.')));
  sec('Formula sheet: given or memorise?','برگه‌ی فرمول: داده شده یا حفظی؟',i.found);
  sec('Persian explanation','توضیح فارسی',i.fa||c.af,true);
  sec('Physical meaning','معنی فیزیکی',i.phys);
  sec('Why each step','چرا این مراحل',i.reason);
  if(c.steps){ var d=el('details','x5-sec'); d.open=true; d.appendChild(el('summary','',esc(L('Step-by-step solution','حل مرحله‌به‌مرحله')))); var ol=el('ol','x5-steps');
    c.steps.forEach(function(s,k){ var li=el('li',''); li.appendChild(el('b','',esc((k)+'. '+s[0]))); li.appendChild(block('x5-st',s[1],false)); var t=btn('x5-tr','فا',function(){ff.hidden=!ff.hidden;},'ترجمه'); var ff=block('x5-st x5-st-fa',s[2],true); ff.hidden=true; li.appendChild(t); li.appendChild(ff); ol.appendChild(li); });
    d.appendChild(ol); box.appendChild(d); }
  sec('Memory aid','ترفند به خاطر سپردن',i.mem);
  sec('Exam shortcut','میان‌بر امتحانی',i.short);
  sec('Common mistakes','اشتباه‌های رایج',i.mist);
  sec('How the examiner could change it','تغییرهای ممکن سؤال',i.vary);
  if(c.pre&&c.pre.length){ var d2=el('div','x5-pre'); d2.appendChild(el('b','',L('Prerequisite cards: ','کارت‌های پیش‌نیاز: '))); c.pre.forEach(function(p){ if(BYID[p]) d2.appendChild(btn('x5-chip',esc(BYID[p].qe.slice(0,44))+'…',function(){sheet.hidden=true;startSession(c.pre,L('Prerequisites','پیش‌نیازها'));})); }); box.appendChild(d2); }
  if(c.app&&c.app.length){ var d3=el('div','x5-refs'); d3.appendChild(el('b','',L('Formula sheet 2026: ','برگه‌ی فرمول ۲۰۲۶: '))); c.app.forEach(function(a){ d3.appendChild(el('div','',rich('p. '+a[0]+(a[1]?' — '+a[1]:'')+(DATA.formulaSheet.pages[a[0]]?'  ('+DATA.formulaSheet.pages[a[0]]+')':''),false))); }); box.appendChild(d3); }
  if(c.src&&c.src.length){ var d4=el('div','x5-refs'); d4.appendChild(el('b','',L('Sources: ','منابع: '))); c.src.forEach(function(s){ d4.appendChild(el('div','',esc(s[0]+(s[1]?' — '+s[1]:'')))); }); box.appendChild(d4); }
  sheet.hidden=false; sheet.onclick=function(e){ if(e.target===sheet) sheet.hidden=true; };
}

/* ------------------------------------------------ card view */
var V={mode:'home',queue:[],qi:0,shown:false,title:'',filters:{},list:[],li:0,exam:null,timer:null,t0:0};
function cardView(c,opts){
  opts=opts||{}; var box=el('div','x5-card t-'+c.topic);
  var top=el('div','x5-ctop');
  top.innerHTML='<span class="x5-tag">'+esc(L(TOP[c.topic][0],TOP[c.topic][1]))+'</span><span class="x5-pri p'+c.pri.slice(1)+'">'+c.pri+'</span><span class="x5-meta">'+esc(L(TYPES[c.type][0],TYPES[c.type][1]))+' · '+'●●●'.slice(0,c.diff||1)+'<i>'+'●●●'.slice(c.diff||1)+'</i>'+(c.years&&c.years.length?' · '+c.years.join(', '):'')+'</span>';
  var bm=btn('x5-ib x5-bm'+(S.bm[c.id]?' on':''),S.bm[c.id]?'★':'☆',function(){ if(S.bm[c.id]) delete S.bm[c.id]; else S.bm[c.id]=1; save(); bm.textContent=S.bm[c.id]?'★':'☆'; bm.classList.toggle('on',!!S.bm[c.id]); },L('Bookmark','نشانه‌گذاری'));
  top.appendChild(bm); box.appendChild(top);
  if(c.origin&&c.origin!=='concept') box.appendChild(el('div','x5-orig o-'+c.origin,esc(L(ORIG[c.origin][0],ORIG[c.origin][1]))));
  // question
  var qrow=el('div','x5-row'); qrow.appendChild(block('x5-q',c.qe,false));
  var qtools=el('div','x5-tools'); var qfa=block('x5-q x5-tr-box',c.qf,true); qfa.hidden=true;
  qtools.appendChild(btn('x5-ib x5-fa',fa()?'فا':'FA',function(){qfa.hidden=!qfa.hidden;},L('Persian translation of the question','ترجمه‌ی فارسی سؤال')));
  qtools.appendChild(btn('x5-ib','🔊',function(){speak(c.qe);},L('Read the question aloud','خواندن سؤال')));
  qrow.appendChild(qtools); box.appendChild(qrow); box.appendChild(qfa);
  // practice
  if(c.practice&&!opts.noPractice) box.appendChild(practiceView(c));
  if(opts.shown){
    var arow=el('div','x5-row x5-arow'); arow.appendChild(block('x5-a',c.ae,false));
    var at=el('div','x5-tools'); var afa=block('x5-a x5-tr-box',c.af,true); afa.hidden=true;
    at.appendChild(btn('x5-ib x5-fa',fa()?'فا':'FA',function(){afa.hidden=!afa.hidden;},L('Persian translation of the answer','ترجمه‌ی فارسی جواب')));
    at.appendChild(btn('x5-ib','🔊',function(){speak(c.ae);},L('Read the answer aloud','خواندن جواب')));
    at.appendChild(btn('x5-ib x5-info','ⓘ',function(){openInfo(c);},L('Full explanation','توضیح کامل')));
    arow.appendChild(at); box.appendChild(arow); box.appendChild(afa);
    if(c.src&&c.src.length) box.appendChild(el('div','x5-src',esc(c.src.map(function(s){return s[0]+(s[1]?' '+s[1]:'');}).join(' · '))));
    var st=S.cards[c.id]; if(st&&st.lapses>=2&&c.pre&&c.pre.length) box.appendChild(btn('x5-warn',L('You missed this card several times. Review its prerequisite cards →','این کارت را چند بار اشتباه زده‌ای. اول پیش‌نیازهایش را مرور کن ←'),function(){startSession(c.pre,L('Prerequisites','پیش‌نیازها'));}));
  } else if(opts.onShow){ box.appendChild(btn('x5-show',L('Show answer','نمایش جواب'),opts.onShow)); }
  box.appendChild(el('div','x5-tip',L('Tap an English word for its meaning, IPA and pronunciation.','روی هر کلمه‌ی انگلیسی بزن تا معنی، تلفظ و IPA را ببینی.')));
  return box;
}
function practiceView(c){
  var p=c.practice, w=el('div','x5-prac'), hintN=0;
  w.appendChild(el('div','x5-prac-h',L('Try it: enter your answers','خودت حل کن و جواب را وارد کن')));
  p.ask.forEach(function(a){ var r=el('label','x5-in'); r.appendChild(el('span','',rich(a[0],false))); var inp=el('input'); inp.type='text'; inp.inputMode='decimal'; inp.autocomplete='off'; r.appendChild(inp); var m=el('i',''); r.appendChild(m);
    inp.addEventListener('keydown',function(e){e.stopPropagation(); if(e.key==='Enter') chk();});
    function chk(){ var v=parseFloat(String(inp.value).replace(',','.').replace(/[^0-9eE.+\-]/g,'')); if(isNaN(v)){m.textContent='';return;}
      var ok=(a[1]===0)?Math.abs(v)<=(a[2]<1?a[2]:0.01):Math.abs(v-a[1])<=Math.abs(a[1])*a[2]+1e-12; m.textContent=ok?'✓':'✗'; m.className=ok?'ok':'no'; }
    inp.addEventListener('change',chk); r._chk=chk; w.appendChild(r); });
  var bar=el('div','x5-prac-b'); bar.appendChild(btn('x5-sec2',L('Check','بررسی'),function(){ w.querySelectorAll('label.x5-in').forEach(function(r){r._chk();}); }));
  var hb=btn('x5-sec2',L('Hint','راهنمایی')+' 1',function(){ if(hintN<p.hints.length){ hs.appendChild(el('div','x5-hint',rich((hintN+1)+'. '+p.hints[hintN],false))); hintN++; hb.textContent=hintN<p.hints.length?L('Hint','راهنمایی')+' '+(hintN+1):L('No more hints','راهنمایی دیگری نیست'); } });
  bar.appendChild(hb); w.appendChild(bar); var hs=el('div',''); w.appendChild(hs);
  return w;
}

/* ------------------------------------------------ selection / modes */
function pool(f){ f=f||{}; var now=new Date(), q=(f.q||'').toLowerCase();
  return CARDS.filter(function(c){
    if(f.topic&&c.topic!==f.topic) return false; if(f.type&&f.type.indexOf(c.type)<0) return false; if(f.pri&&c.pri!==f.pri) return false;
    if(f.year&&(!c.years||c.years.indexOf(+f.year)<0)) return false; if(f.past&&!(c.years||[]).some(function(y){return y<2026;})) return false;
    if(f.diff&&c.diff!==+f.diff) return false; if(f.bm&&!S.bm[c.id]) return false; if(f.status&&status(c.id)!==f.status) return false;
    if(f.origin&&c.origin!==f.origin) return false;
    if(q&&(c.qe+' '+c.ae+' '+c.qf+' '+c.af+' '+(c.sub||'')).toLowerCase().indexOf(q)<0) return false; return true; }); }
function daily(){ var now=new Date(), due=[], fresh=[], rec=dayRec();
  CARDS.forEach(function(c){ var s=S.cards[c.id]; if(!s) fresh.push(c); else if(new Date(s.due)<=now) due.push(c); });
  due.sort(function(a,b){ return (new Date(S.cards[a.id].due)-new Date(S.cards[b.id].due)) || (PRI[a.pri]-PRI[b.pri]); });
  // weak topics first among due: order by topic weakness
  fresh.sort(function(a,b){ return PRI[a.pri]-PRI[b.pri] || (a.diff||1)-(b.diff||1); });
  var left=Math.max(0,(S.set.newPerDay||15)-rec.nw), nf=[], seenT={};
  // interleave topics within priority
  var byT={}; fresh.forEach(function(c){(byT[c.topic]=byT[c.topic]||[]).push(c);}); var ks=Object.keys(byT), i=0;
  while(left>0&&ks.some(function(k){return byT[k].length;})){ var k=ks[i%ks.length]; if(byT[k].length){ nf.push(byT[k].shift()); left--; } i++; }
  nf.sort(function(a,b){return PRI[a.pri]-PRI[b.pri];});
  var q=due.map(function(c){return c.id;}); nf.forEach(function(c,j){ q.splice(Math.min(q.length,2*j+1),0,c.id); }); return q; }
function weakTopics(){ var sc={}; Object.keys(TOP).forEach(function(k){sc[k]={n:0,bad:0};});
  S.log.slice(-400).forEach(function(l){ var c=BYID[l.id]; if(!c) return; sc[c.topic].n++; if(l.r<=2) sc[c.topic].bad++; });
  return Object.keys(sc).filter(function(k){return sc[k].n>=3;}).sort(function(a,b){return sc[b].bad/sc[b].n-sc[a].bad/sc[a].n;}); }
var MODES=[
 ['daily','Daily review','مرور روزانه',function(){return daily();}],
 ['new','Learn new cards','یادگیری کارت جدید',function(){return pool({status:'new'}).sort(function(a,b){return PRI[a.pri]-PRI[b.pri];}).slice(0,S.set.newPerDay||15).map(id);}],
 ['p1','High priority (P1)','اولویت بالا (P1)',function(){return pool({pri:'P1'}).map(id);}],
 ['weak','Weak topics','موضوع‌های ضعیف',function(){var w=weakTopics().slice(0,2); return CARDS.filter(function(c){return w.indexOf(c.topic)>=0||status(c.id)==='hard';}).map(id);}],
 ['theory','Theory','تئوری',function(){return pool({type:['th','co','re']}).map(id);}],
 ['formula','Formula memorisation','حفظ فرمول',function(){return pool({type:['fo','de']}).map(id);}],
 ['select','Formula selection','انتخاب فرمول',function(){return pool({type:['se']}).map(id);}],
 ['appx','Formula sheet practice','تمرین برگه‌ی فرمول',function(){return pool({type:['ap']}).map(id);}],
 ['calc','Calculation practice','تمرین محاسبه',function(){return pool({type:['ca','in']}).map(id);}],
 ['deriv','Derivations','اثبات‌ها',function(){return pool({type:['de']}).map(id);}],
 ['error','Error detection','پیدا کردن اشتباه',function(){return pool({type:['er']}).map(id);}],
 ['y2026','2026 exam focus','تمرکز روی امتحان ۲۰۲۶',function(){return pool({year:2026}).sort(function(a,b){return PRI[a.pri]-PRI[b.pri];}).map(id);}],
 ['past','2020–2025 exams','امتحان‌های ۲۰۲۰ تا ۲۰۲۵',function(){return pool({past:1}).map(id);}],
 ['mixed','Mixed exam practice','تمرین ترکیبی امتحان',function(){return shuffle(pool({}).filter(function(c){return c.years&&c.years.length;}).map(id)).slice(0,25);}],
 ['bm','Bookmarked','نشانه‌دار',function(){return pool({bm:1}).map(id);}],
 ['all','Full course review','مرور کل درس',function(){return CARDS.map(id);}]];
function id(c){return c.id;}

/* ------------------------------------------------ rendering */
function render(){ closePop(); root.innerHTML=''; root.classList.toggle('x5-rtl',fa()); root.style.setProperty('--x5-fs',(S.set.fs||100)/100);
  var bar=el('div','x5-bar'); bar.appendChild(el('div','x5-title',fa()?'<b>فلش‌کارت OFF585</b><span>FSRS · فرمول · امتحان</span>':'<b>OFF585 flashcards</b><span>FSRS · formulas · exams</span>'));
  bar.appendChild(btn('x5-ib x5-lang'+(fa()?' on':''),'فا',function(){S.set.ui_fa=!S.set.ui_fa;save();render();},L('Persian interface','رابط فارسی')));
  root.appendChild(bar);
  var nav=el('div','x5-nav'); [['home','Study','مطالعه'],['dash','Dashboard','داشبورد'],['browse','Search','جستجو'],['exam','Exam','امتحان'],['vocab','Words','لغت‌ها'],['set','Backup','پشتیبان']].forEach(function(n){ nav.appendChild(btn('x5-tab'+(V.mode===n[0]||(n[0]==='home'&&V.mode==='study')?' on':''),L(n[1],n[2]),function(){stopTimer();V.mode=n[0];render();})); });
  root.appendChild(nav);
  ({home:home,study:study,dash:dash,browse:browse,exam:exam,vocab:vocab,set:settings,done:done}[V.mode]||home)();
}
function home(){
  var now=new Date(), dq=daily(), due=0, nw=0; dq.forEach(function(i){ if(S.cards[i]) due++; else nw++; });
  var st=el('div','x5-stats'); st.innerHTML=stat(due,L('due','مرور')) + stat(nw,L('new today','جدید امروز')) + stat(streak(),L('day streak','روز پیاپی')) + stat(Math.round(dayRec().sec/60),L('min today','دقیقه امروز')); root.appendChild(st);
  root.appendChild(btn('x5-go',L('Start daily review','شروع مرور روزانه')+' ('+dq.length+')',function(){startSession(dq,L('Daily review','مرور روزانه'),true);}));
  var ed=S.set.examDate?new Date(S.set.examDate):null;
  if(ed&&ed>now){ var days=Math.ceil((ed-now)/86400000), unseen=CARDS.filter(function(c){return !S.cards[c.id];}).length; root.appendChild(el('p','x5-note',L('Exam in '+days+' days: '+unseen+' unseen cards → about '+Math.ceil(unseen/Math.max(1,days-3))+' new cards per day to finish 3 days early.','تا امتحان '+days+' روز مانده: '+unseen+' کارت دیده‌نشده ← حدود '+Math.ceil(unseen/Math.max(1,days-3))+' کارت جدید در روز تا ۳ روز قبل از امتحان تمام شود.'))); }
  root.appendChild(el('div','x5-h',L('Study modes','حالت‌های مطالعه')));
  var g=el('div','x5-modes'); MODES.slice(1).forEach(function(m){ var ids=m[3](); g.appendChild(btn('x5-mode','<b>'+esc(L(m[1],m[2]))+'</b><span>'+ids.length+'</span>',function(){ if(!ids.length){toast(L('No cards in this mode yet.','در این حالت کارتی نیست.'));return;} startSession(ids,L(m[1],m[2])); })); }); root.appendChild(g);
  root.appendChild(el('p','x5-note small',L(CARDS.length+' cards. Spaced repetition: FSRS. Progress is stored on this device only — export a backup regularly (Backup tab).',CARDS.length+' کارت. تکرار فاصله‌دار با FSRS. پیشرفت فقط روی همین دستگاه ذخیره می‌شود؛ مرتب از تب «پشتیبان» خروجی بگیر.')));
}
function stat(n,l){return '<div><b>'+n+'</b><span>'+esc(l)+'</span></div>';}
function startSession(ids,title,timed){ V.queue=ids.slice(); V.qi=0; V.shown=false; V.title=title; V.mode=V.queue.length?'study':'done'; if(timed!==false) startTimer(); render(); }
function study(){
  if(V.qi>=V.queue.length){ V.mode='done'; stopTimer(); render(); return; }
  var c=BYID[V.queue[V.qi]];
  root.appendChild(el('div','x5-prog','<span>'+esc(V.title)+' · '+(V.qi+1)+' / '+V.queue.length+'</span><span id="x5time">'+mm(dayRec().sec)+'</span>'));
  var cv=cardView(c,{shown:V.shown,onShow:function(){V.shown=true;render();}}); root.appendChild(cv);
  if(V.shown){ var p=preview(S.cards,c.id), r=el('div','x5-rate');
    [['again','Again','دوباره',0],['hard','Hard','سخت',1],['good','Good','خوب',2],['easy','Easy','آسان',3]].forEach(function(x){ r.appendChild(btn('x5-r r'+x[3],'<b>'+L(x[1],x[2])+'</b><span>'+ivl(p[x[0]])+'</span>',function(){
      var wasNew=!S.cards[c.id]; review(S.cards,c.id,R[x[0]]); S.log.push({id:c.id,r:x[3]+1,t:Date.now()}); if(S.log.length>5000) S.log=S.log.slice(-4000);
      var d=dayRec(); d.n++; if(wasNew) d.nw++; save();
      var nxt=new Date(S.cards[c.id].due); if(nxt-new Date()<20*60000) V.queue.splice(Math.min(V.queue.length,V.qi+4),0,c.id);
      V.qi++; V.shown=false; render(); })); }); root.appendChild(r); }
  root.appendChild(btn('x5-link',L('End session','پایان جلسه'),function(){stopTimer();V.mode='done';render();}));
}
function done(){ var d=dayRec(); root.appendChild(el('div','x5-done',L('<b>Well done!</b><span>'+d.n+' reviews today · '+Math.round(d.sec/60)+' min · '+streak()+'-day streak</span>','<b>آفرین!</b><span>امروز '+d.n+' مرور · '+Math.round(d.sec/60)+' دقیقه · '+streak()+' روز پیاپی</span>')));
  root.appendChild(btn('x5-sec',L('Back','بازگشت'),function(){V.mode='home';render();})); }
function mm(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+':'+('0'+s%60).slice(-2);}
function startTimer(){ stopTimer(); V.t0=Date.now(); V.timer=setInterval(tick,1000); }
function stopTimer(){ if(V.timer){ tick(); clearInterval(V.timer); V.timer=null; save(); } }
function tick(){ var n=Date.now(), dt=(n-V.t0)/1000; V.t0=n; if(document.hidden||dt>30) return; dayRec().sec+=dt; var t=document.getElementById('x5time'); if(t) t.textContent=mm(dayRec().sec); if(V.exam&&V.exam.left!=null){ V.exam.left-=dt; var et=document.getElementById('x5etime'); if(et) et.textContent=mm(V.exam.left); } }

/* dashboard */
function dash(){
  var now=new Date(), tot=CARDS.length, studied=0, due=0, over=0, mast=0, hard=0;
  CARDS.forEach(function(c){ var s=S.cards[c.id]; if(!s) return; studied++; var d=new Date(s.due); if(d<=now){ due++; if(now-d>86400000) over++; } var st=status(c.id); if(st==='mastered') mast++; if(st==='hard') hard++; });
  var g=el('div','x5-stats x5-stats4'); g.innerHTML=stat(tot,L('cards','کارت'))+stat(studied,L('studied','دیده‌شده'))+stat(tot-studied,L('remaining','مانده'))+stat(due,L('due now','مرور الان'))+stat(over,L('overdue','عقب‌افتاده'))+stat(mast,L('mastered','مسلط'))+stat(hard,L('difficult','سخت'))+stat(Object.keys(S.bm).length,L('bookmarked','نشانه‌دار')); root.appendChild(g);
  function bars(title,groups){ root.appendChild(el('div','x5-h',title)); var w=el('div','x5-bars');
    groups.forEach(function(gp){ var ids=gp[1], n=ids.length; if(!n) return; var m=ids.filter(function(i){return status(i)==='mastered';}).length, s=ids.filter(function(i){return S.cards[i];}).length;
      w.appendChild(el('div','x5-barrow','<span>'+esc(gp[0])+'</span><span class="x5-pb"><i style="width:'+(100*m/n)+'%"></i><i class="s" style="width:'+(100*(s-m)/n)+'%"></i></span><span>'+m+'/'+s+'/'+n+'</span>')); });
    root.appendChild(w); }
  bars(L('By topic (mastered / studied / total)','بر اساس موضوع (مسلط / دیده‌شده / کل)'),Object.keys(TOP).map(function(k){return [L(TOP[k][0],TOP[k][1]),CARDS.filter(function(c){return c.topic===k;}).map(id)];}));
  bars(L('By skill','بر اساس مهارت'),[[L('Theory','تئوری'),['th','co','re']],[L('Formulas','فرمول'),['fo','de']],[L('Formula selection','انتخاب فرمول'),['se']],[L('Formula sheet','برگه‌ی فرمول'),['ap']],[L('Calculation','محاسبه'),['ca','in','er']]].map(function(x){return [x[0],CARDS.filter(function(c){return x[1].indexOf(c.type)>=0;}).map(id)];}));
  bars(L('Exams','امتحان‌ها'),[2026,2025,2024,2023,2022,2021,2020].map(function(y){return [String(y),CARDS.filter(function(c){return (c.years||[]).indexOf(y)>=0;}).map(id)];}));
  root.appendChild(el('div','x5-h',L('Last 14 days (reviews)','۱۴ روز گذشته (تعداد مرور)'))); var h=el('div','x5-hist'), t=today(), mx=1, arr=[];
  for(var k=13;k>=0;k--){ var d=S.days[t-k]||{n:0}; arr.push(d.n); mx=Math.max(mx,d.n); }
  arr.forEach(function(n){ h.appendChild(el('i','','<b style="height:'+(100*n/mx)+'%"></b><span>'+(n||'')+'</span>')); }); root.appendChild(h);
  var vk=Object.keys(S.vocab); root.appendChild(el('p','x5-note',L('Saved words: '+vk.length+' · reviewed: '+vk.filter(function(k){return S.vocab[k].c;}).length,'لغت‌های ذخیره‌شده: '+vk.length+' · مرورشده: '+vk.filter(function(k){return S.vocab[k].c;}).length)));
  root.appendChild(el('p','x5-note small',L('"Mastered" = FSRS stability ≥ 21 days. These numbers describe your practice, not a predicted grade.','«مسلط» یعنی پایداری FSRS حداقل ۲۱ روز. این عددها پیشرفت تمرین تو را نشان می‌دهند، نه پیش‌بینی نمره.')));
}

/* browse & search */
function browse(){
  var f=V.filters, form=el('div','x5-filters');
  function sel(key,opts,lab){ var s=el('select'); s.setAttribute('aria-label',lab); opts.forEach(function(o){ var op=el('option','',esc(o[1])); op.value=o[0]; if(String(f[key]||'')===String(o[0])) op.selected=true; s.appendChild(op); }); s.onchange=function(){ f[key]=s.value||undefined; render(); }; form.appendChild(s); }
  var q=el('input'); q.type='search'; q.placeholder=L('Search…','جستجو…'); q.value=f.q||''; q.oninput=function(){ f.q=q.value; clearTimeout(q._t); q._t=setTimeout(function(){ var p=q.selectionStart; render(); var nq=root.querySelector('.x5-filters input'); if(nq){nq.focus(); try{nq.setSelectionRange(p,p);}catch(e){}} },350); }; q.addEventListener('keydown',function(e){e.stopPropagation();}); form.appendChild(q);
  sel('topic',[['',L('All topics','همه‌ی موضوع‌ها')]].concat(Object.keys(TOP).map(function(k){return [k,L(TOP[k][0],TOP[k][1])];})),'topic');
  sel('typeS',[['',L('All types','همه‌ی نوع‌ها')]].concat(Object.keys(TYPES).map(function(k){return [k,L(TYPES[k][0],TYPES[k][1])];})),'type');
  sel('pri',[['',L('All priorities','همه‌ی اولویت‌ها')],['P1','P1'],['P2','P2'],['P3','P3'],['P4','P4']],'priority');
  sel('year',[['',L('All years','همه‌ی سال‌ها')]].concat([2026,2025,2024,2023,2022,2021,2020].map(function(y){return [y,String(y)];})),'year');
  sel('diff',[['',L('Any difficulty','هر سختی')],[1,'●'],[2,'●●'],[3,'●●●']],'difficulty');
  sel('status',[['',L('Any status','هر وضعیت')],['new',L('New','جدید')],['learning',L('Learning','در حال یادگیری')],['hard',L('Difficult','سخت')],['mastered',L('Mastered','مسلط')]],'status');
  sel('origin',[['',L('Any origin','هر منبع')],['exam',L('Original exam','امتحان اصلی')],['adapted',L('Adapted','با تغییر')],['generated',L('New practice','تمرین جدید')]],'origin');
  root.appendChild(form);
  var list=pool({q:f.q,topic:f.topic,type:f.typeS?[f.typeS]:null,pri:f.pri,year:f.year,diff:f.diff,status:f.status,origin:f.origin});
  var bar=el('div','x5-prog','<span>'+list.length+' '+L('cards','کارت')+'</span>'); bar.appendChild(btn('x5-sec2',L('Study these','مطالعه‌ی همین‌ها'),function(){ if(list.length) startSession(list.map(id),L('Custom session','جلسه‌ی دلخواه')); })); root.appendChild(bar);
  var ul=el('div','x5-list'); list.slice(0,200).forEach(function(c){ var it=btn('x5-li t-'+c.topic,'<span class="x5-pri p'+c.pri.slice(1)+'">'+c.pri+'</span><span>'+rich(c.qe.length>140?c.qe.slice(0,140)+'…':c.qe,false)+'</span><i class="st-'+status(c.id)+'"></i>',function(){ startSession([c.id],L('Card','کارت'),false); }); ul.appendChild(it); }); root.appendChild(ul);
}

/* exam simulation */
function exam(){
  if(!V.exam){ root.appendChild(el('p','x5-note',L('Answer on paper or in the boxes, then reveal the model answers and mark yourself. Marking guidance is estimated, not official.','روی کاغذ یا در کادرها جواب بده، بعد جواب‌های نمونه را ببین و به خودت نمره بده. راهنمای نمره‌دهی تخمینی است، نه رسمی.')));
    DATA.papers.forEach(function(p){ var b=el('div','x5-paper'); b.appendChild(el('b','',esc(L(p.title[0],p.title[1])))); b.appendChild(el('p','',esc(L(p.note[0],p.note[1]))));
      var tot=p.parts.reduce(function(a,x){return a+x[1];},0); b.appendChild(el('p','x5-note small',p.parts.length+' '+L('parts','بخش')+' · '+tot+' '+L('marks','نمره')+' · '+p.minutes+' min'));
      var row=el('div','x5-prac-b'); row.appendChild(btn('x5-go',L('Start with timer','شروع با زمان‌سنج'),function(){V.exam={p:p,ans:{},score:{},left:p.minutes*60,rev:false};startTimer();render();}));
      row.appendChild(btn('x5-sec2',L('Start without timer','شروع بدون زمان'),function(){V.exam={p:p,ans:{},score:{},left:null,rev:false};render();})); b.appendChild(row); root.appendChild(b); });
    var hist=S.exams||[]; if(hist.length){ root.appendChild(el('div','x5-h',L('Your past attempts','تلاش‌های قبلی'))); hist.slice(-8).reverse().forEach(function(h){ root.appendChild(el('div','x5-barrow','<span>'+new Date(h.t).toLocaleDateString()+'</span><span>'+esc(h.title)+'</span><span>'+h.got+'/'+h.tot+'</span>')); }); }
    return; }
  var E=V.exam, p=E.p;
  var hd=el('div','x5-prog','<span>'+esc(L(p.title[0],p.title[1]))+'</span>'+(E.left!=null?'<span id="x5etime">'+mm(E.left)+'</span>':'')); root.appendChild(hd);
  p.parts.forEach(function(pt){ var c=BYID[pt[2]]; if(!c) return; var w=el('div','x5-epart'); w.appendChild(el('div','x5-eh','<b>'+esc(pt[0])+'</b><span>'+pt[1]+' '+L('marks','نمره')+'</span>'));
    w.appendChild(cardView(c,{shown:E.rev,noPractice:true}));
    var ta=el('textarea'); ta.rows=3; ta.placeholder=L('Your answer (optional)','جواب تو (اختیاری)'); ta.value=E.ans[pt[0]]||''; ta.oninput=function(){E.ans[pt[0]]=ta.value;}; ta.addEventListener('keydown',function(e){e.stopPropagation();}); w.appendChild(ta);
    if(E.rev){ var sc=el('label','x5-in'); sc.appendChild(el('span','',L('Your mark (0–'+pt[1]+')','نمره‌ی تو (۰ تا '+pt[1]+')'))); var inp=el('input'); inp.type='number'; inp.min=0; inp.max=pt[1]; inp.step=0.5; inp.value=E.score[pt[0]]!=null?E.score[pt[0]]:''; inp.oninput=function(){E.score[pt[0]]=Math.min(pt[1],Math.max(0,parseFloat(inp.value)||0));}; sc.appendChild(inp); w.appendChild(sc); }
    root.appendChild(w); });
  if(!E.rev) root.appendChild(btn('x5-go',L('Finish and show model answers','پایان و نمایش جواب‌های نمونه'),function(){E.rev=true;stopTimer();render();window.scrollTo(0,0);}));
  else root.appendChild(btn('x5-go',L('Save result','ذخیره‌ی نتیجه'),function(){ var tot=0,got=0,byT={}; p.parts.forEach(function(pt){ var c=BYID[pt[2]]; tot+=pt[1]; var g=E.score[pt[0]]||0; got+=g; if(c){ byT[c.topic]=byT[c.topic]||[0,0]; byT[c.topic][0]+=g; byT[c.topic][1]+=pt[1]; } });
    S.exams=S.exams||[]; S.exams.push({t:Date.now(),title:L(p.title[0],p.title[1]),got:got,tot:tot,byT:byT}); save();
    var weak=Object.keys(byT).filter(function(k){return byT[k][0]/byT[k][1]<0.6;}).map(function(k){return L(TOP[k][0],TOP[k][1]);});
    V.exam=null; render(); toast(L('Saved: '+got+'/'+tot+(weak.length?'. Weak: '+weak.join(', '):''),'ذخیره شد: '+got+' از '+tot+(weak.length?'. ضعیف: '+weak.join('، '):''))); }));
  root.appendChild(btn('x5-link',L('Leave exam','خروج از امتحان'),function(){V.exam=null;stopTimer();render();}));
}

/* vocabulary review (own FSRS schedule) */
function vocab(){
  var keys=Object.keys(S.vocab), now=new Date(), due=keys.filter(function(k){var c=S.vocab[k].c; return !c||new Date(c.due)<=now;});
  root.appendChild(el('p','x5-note',L(keys.length+' saved words, '+due.length+' to review now. Save words with ☆ in the word popup.',keys.length+' لغت ذخیره‌شده، '+due.length+' لغت برای مرور. لغت‌ها را با ☆ در پنجره‌ی معنی ذخیره کن.')));
  if(!due.length){ if(keys.length) root.appendChild(el('div','x5-list',keys.map(function(k){return '<div class="x5-li">'+esc(k)+'</div>';}).join(''))); return; }
  var k=due[0], ip=DIC.IPA[k], r=lookup(k), card=el('div','x5-card x5-vcard');
  card.appendChild(el('div','x5-vw','<b>'+esc(k)+'</b>'+(ip?'<span>/'+esc(ip[0])+'/</span>':'')));
  card.appendChild(btn('x5-ib','🔊',function(){speak(k);},'Pronounce'));
  if(V.vshow){ var fa1=r?(r.term?r.term[0]:r.e[1]):'—', ex=r?(r.term?r.term[3]:r.e[2]):''; card.appendChild(el('div','x5-pop-fa','<span dir="rtl" lang="fa">'+esc(fa1)+'</span>')); if(ip) card.appendChild(el('div','x5-note','<span dir="rtl" lang="fa">'+esc(ip[1])+'</span>')); if(ex) card.appendChild(el('div','x5-pop-ex',esc(ex)));
    var rr=el('div','x5-rate'); var vm={}; Object.keys(S.vocab).forEach(function(w){ if(S.vocab[w].c) vm[w]=S.vocab[w].c; }); var pv=preview(vm,k);
    [['again','Again','دوباره',0],['hard','Hard','سخت',1],['good','Good','خوب',2],['easy','Easy','آسان',3]].forEach(function(x){ rr.appendChild(btn('x5-r r'+x[3],'<b>'+L(x[1],x[2])+'</b><span>'+ivl(pv[x[0]])+'</span>',function(){ review(vm,k,R[x[0]]); S.vocab[k].c=vm[k]; save(); V.vshow=false; render(); })); }); card.appendChild(rr); }
  else card.appendChild(btn('x5-show',L('Show meaning','نمایش معنی'),function(){V.vshow=true;render();}));
  root.appendChild(card);
}

/* settings, backup */
function settings(){
  var w=el('div','x5-set');
  function num(lab,key,min,max,step){ var r=el('label','x5-in'); r.appendChild(el('span','',esc(lab))); var i=el('input'); i.type='number'; i.min=min; i.max=max; i.step=step; i.value=S.set[key]; i.onchange=function(){ S.set[key]=parseFloat(i.value); save(); if(key==='fs') render(); }; r.appendChild(i); w.appendChild(r); }
  num(L('New cards per day','کارت جدید در روز'),'newPerDay',0,100,1); num(L('Text size (%)','اندازه‌ی متن (درصد)'),'fs',80,150,5); num(L('Speech rate','سرعت تلفظ'),'rate',0.5,1.3,0.1);
  var dr=el('label','x5-in'); dr.appendChild(el('span','',L('Exam date','تاریخ امتحان'))); var di=el('input'); di.type='date'; di.value=S.set.examDate||''; di.onchange=function(){S.set.examDate=di.value;save();}; dr.appendChild(di); w.appendChild(dr);
  root.appendChild(w);
  root.appendChild(el('div','x5-h',L('Backup and restore','پشتیبان‌گیری و بازگردانی')));
  root.appendChild(el('p','x5-note',L('Your progress, bookmarks, saved words and schedules live only in this browser. The phone or browser can delete them, so export a backup regularly. Website and iPhone app do not sync automatically: export on one, import on the other.','پیشرفت، نشانه‌ها، لغت‌ها و زمان‌بندی فقط در همین مرورگر ذخیره می‌شوند و گوشی یا مرورگر ممکن است پاکشان کند؛ پس مرتب پشتیبان بگیر. سایت و اپ آیفون خودکار هماهنگ نمی‌شوند: از یکی خروجی بگیر و در دیگری وارد کن.')));
  var row=el('div','x5-prac-b');
  row.appendChild(btn('x5-go',L('Export backup','گرفتن خروجی'),exportBackup));
  var fi=el('input'); fi.type='file'; fi.accept='.json,application/json'; fi.hidden=true; fi.onchange=function(){ var f=fi.files[0]; if(!f) return; var rd=new FileReader(); rd.onload=function(){ importBackup(rd.result); }; rd.readAsText(f); };
  row.appendChild(fi); row.appendChild(btn('x5-sec2',L('Import backup file','وارد کردن فایل پشتیبان'),function(){fi.click();})); root.appendChild(row);
  var ta=el('textarea'); ta.rows=3; ta.placeholder=L('…or paste backup text here and press Import text','…یا متن پشتیبان را اینجا بچسبان و «وارد کردن متن» را بزن'); ta.addEventListener('keydown',function(e){e.stopPropagation();}); root.appendChild(ta);
  root.appendChild(btn('x5-sec2',L('Import text','وارد کردن متن'),function(){ importBackup(ta.value); }));
  root.appendChild(el('p','x5-note small',L('Content version '+DATA.version+'. Card IDs are stable, so updated content keeps your review history.','نسخه‌ی محتوا '+DATA.version+'. شناسه‌ی کارت‌ها ثابت است، پس با به‌روزرسانی محتوا تاریخچه‌ی مرور حفظ می‌شود.')));
  var rs=btn('x5-link',L('Reset all progress','پاک کردن همه‌ی پیشرفت'),function(){ if(rs.dataset.s){ S=blank(); saveNow(); render(); } else { rs.dataset.s=1; rs.textContent=L('Sure? Tap again','مطمئنی؟ دوباره بزن'); } }); root.appendChild(rs);
}
function exportBackup(){ var data=JSON.stringify({app:'OFF585-flashcards',exported:new Date().toISOString(),contentVersion:DATA.version,state:S}); var name='OFF585-backup-'+new Date().toISOString().slice(0,10)+'.json';
  var go=function(){ try{ var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([data],{type:'application/json'})); a.download=name; document.body.appendChild(a); a.click(); setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},2000); toast(L('Backup file created','فایل پشتیبان ساخته شد')); }catch(e){ copy(); } };
  function copy(){ try{ navigator.clipboard.writeText(data).then(function(){toast(L('Backup copied to clipboard','پشتیبان در کلیپ‌بورد کپی شد'));},function(){showText();}); }catch(e){ showText(); } }
  function showText(){ var t=root.querySelector('.x5-set ~ textarea')||root.querySelector('textarea'); if(t){ t.value=data; t.select(); toast(L('Copy the text in the box and keep it safe','متن داخل کادر را کپی و نگه دار')); } }
  if(window.claude&&window.claude.use){ window.claude.use('downloads').then(function(d){ if(d) d.save({filename:name,data:data}).then(function(){toast(L('Backup saved','پشتیبان ذخیره شد'));},function(){copy();}); else go(); },go); } else go(); }
function importBackup(txt){ try{ var o=JSON.parse(txt); var st=o.state||o; if(!st||!st.cards) throw 0; S=Object.assign(blank(),st); S.set=Object.assign(blank().set,st.set||{}); saveNow(); toast(L('Backup restored','پشتیبان بازگردانده شد')); V.mode='home'; render(); }catch(e){ toast(L('This is not a valid backup file.','این فایل پشتیبان معتبر نیست.')); } }

/* swipe in browse-like single sessions */
var sx=null; root.addEventListener('touchstart',function(e){ if(e.touches.length===1&&!e.target.closest('input,textarea,.x5-mathd,.x5-rate,button')) sx=[e.touches[0].clientX,e.touches[0].clientY]; else sx=null; },{passive:true});
root.addEventListener('touchend',function(e){ if(!sx||V.mode!=='study'||V.shown) return; var t=e.changedTouches[0], dx=t.clientX-sx[0], dy=t.clientY-sx[1]; if(Math.abs(dx)>80&&Math.abs(dy)<40&&dx<0){ V.shown=true; render(); } sx=null; },{passive:true});
document.addEventListener('visibilitychange',function(){ if(document.hidden) saveNow(); });

/* ------------------------------------------------ boot: load state, migrate old progress */
function migrate(st){ try{ var old=JSON.parse(localStorage.getItem(OLDKEY)||'null'); if(!old||!old.c||st.migrated) return; var now=new Date();
  Object.keys(old.c).forEach(function(k){ if(!BYID[k]||st.cards[k]) return; var o=old.c[k], c=F.createEmptyCard(now); var days=Math.max(0,(o.d||0)-today());
    var stab=[0.5,1,2,4,8,16,32,64][o.b||0]||1; c.stability=stab; c.difficulty=5; c.reps=o.n||1; c.state=o.b>0?F.State.Review:F.State.Learning; c.due=new Date(now.getTime()+days*86400000); c.last_review=now;
    st.cards[k]=Object.assign({},c,{due:c.due.toISOString(),last_review:now.toISOString()}); });
  Object.keys(old.days||{}).forEach(function(d){ if(!st.days[d]) st.days[d]={n:old.days[d].n||0,sec:old.days[d].sec||0,nw:old.days[d].new||0}; });
  st.migrated=1; }catch(e){} }
function boot(st){ S=Object.assign(blank(),st||{}); S.set=Object.assign(blank().set,(st&&st.set)||{}); if(!st){ try{ var l=localStorage.getItem(KEY); if(l) S=Object.assign(blank(),JSON.parse(l)); }catch(e){} }
  if(S.set.ui_fa===undefined) S.set.ui_fa=document.body.classList.contains('lang-fa'); migrate(S); save(); render(); }
idbGet().then(function(s){ boot(s?JSON.parse(s):null); },function(){boot(null);});
})();

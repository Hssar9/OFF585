# Batch 1 new cards: 2026 exam decomposition, appendix navigation, formula selection, error detection,
# integrated problems with full step-by-step info panels and practice inputs.
# Math uses $...$ (inline) and $$...$$ (display), rendered by KaTeX.
N = []
def card(**k): N.append(k)

FS = 'formula sheet 2026 (1).pdf'
E26 = '2026 exam (your photos, pages 2–9)'

# ---------------------------------------------------------------- Q2 decomposition
card(id='e26-q2-01', topic='fem', sub='Truss elements', type='re', pri='P1', diff=1, years=[2026,2025,2024],
 qe='A plane truss problem says: "nodes 1–3 can only move vertically and are supported by springs; node 4 is free". How many unknown displacements are there, and which?',
 qf='در یک مسئله‌ی خرپای صفحه‌ای آمده: «گره‌های ۱ تا ۳ فقط عمودی حرکت می‌کنند و روی فنر هستند؛ گره ۴ آزاد است». چند جابه‌جایی مجهول داریم و کدام‌ها؟',
 ae='Five unknowns: $V_1, V_2, V_3$ (vertical, nodes 1–3) and $U_4, V_4$ (node 4). The horizontal displacements of nodes 1–3 are zero (support condition), so they are removed.',
 af='پنج مجهول: $V_1, V_2, V_3$ (عمودی گره‌های ۱ تا ۳) و $U_4, V_4$ (گره ۴). جابه‌جایی افقی گره‌های ۱ تا ۳ صفر است (شرط تکیه‌گاه) و حذف می‌شود.',
 src=[[E26,'Q2'],['N4 FEM procedure.pdf','boundary conditions']], app=[], pre=[],
 info=dict(
  fa='هر گره در خرپای دوبعدی دو جابه‌جایی دارد (u افقی و v عمودی). تکیه‌گاه یعنی بعضی از این‌ها صفر یا محدود است. فنر جابه‌جایی را صفر نمی‌کند؛ فقط یک سختی اضافه روی همان DOF می‌گذارد. پس DOF عمودی گره‌های ۱ تا ۳ هنوز مجهول است.',
  phys='A spring support lets the node move, but it pushes back with force $k\\,v$. A rigid support (pin) makes the displacement zero.',
  mem='Count: (nodes × 2) − (fixed directions). Springs do NOT reduce the count.',
  mist='Treating a spring support as fixed ($V=0$). Then you lose the spring stiffness and get a wrong answer.',
  short='Draw small arrows at each node for every free direction; count the arrows.'))

card(id='e26-q2-02', topic='fem', sub='Truss elements', type='ca', pri='P1', diff=1, years=[2026],
 qe='Bar from node 1 $(-3,0)$ to node 4 $(0,-4)$, $E=200$ GPa, $A=1250$ mm². Find $L$, the direction cosines $l, m$ and $EA/L$ in kN/m.',
 qf='میله از گره ۱ در $(-3,0)$ تا گره ۴ در $(0,-4)$، $E=200$ GPa و $A=1250$ mm². طول $L$، کسینوس‌های هادی $l, m$ و $EA/L$ را بر حسب kN/m پیدا کن.',
 ae='$L=\\sqrt{3^2+4^2}=5$ m, $l=(0-(-3))/5=0.6$, $m=(-4-0)/5=-0.8$. $EA/L=200\\cdot10^6\\,\\text{kPa}\\times1.25\\cdot10^{-3}\\,\\text{m}^2/5\\,\\text{m}=50\\,000$ kN/m.',
 af='$L=5$ m، $l=0.6$، $m=-0.8$. $EA/L=200\\cdot10^6\\times1.25\\cdot10^{-3}/5=50\\,000$ kN/m.',
 src=[[E26,'Q2'],[FS,'p. 11 (coordinate transformation)']], app=[[11,'Coordinate transformation: $l_{ij}=(X_j-X_i)/l_e$']],
 practice=dict(ask=[['L (m)',5,0.01],['l',0.6,0.01],['m',-0.8,0.01],['EA/L (kN/m)',50000,0.01]],
   hints=['Topic: geometry of a 2D truss element.','Method: length from Pythagoras, cosines = (end − start)/L.','Formula sheet p. 11: $l_{ij}=(X_j-X_i)/l_e$, $m_{ij}=(Y_j-Y_i)/l_e$.','$L=\\sqrt{(0+3)^2+(-4-0)^2}$','Units: 200 GPa = $200\\cdot10^6$ kPa = kN/m², 1250 mm² = $1.25\\cdot10^{-3}$ m².']),
 info=dict(
  fa='کسینوس هادی یعنی تصویر بردار یکه‌ی میله روی محور x و y. همیشه «انتها منهای ابتدا» تقسیم بر طول. جهت را از گره اول به گره دوم المان بگیر و تا آخر همان را نگه دار. برای واحد، E را به kPa (همان kN/m²) و A را به m² ببر تا EA/L بر حسب kN/m شود.',
  reason='We need $l$ and $m$ because the element stiffness is written along the bar, but nodes move in global x and y. $l,m$ rotate between the two.',
  mem='3-4-5 triangle: cos = 3/5 = 0.6, sin = 4/5 = 0.8 (sign from the direction).',
  mist='Mixing units (GPa with mm²) — gives 1000× errors. Using $m=+0.8$ when the bar goes down.',
  short='If the geometry is a 3-4-5 triangle you can write $l, m$ at once.'))

card(id='e26-q2-03', topic='fem', sub='Global stiffness matrix', type='fo', pri='P1', diff=2, years=[2026,2025,2024,2023],
 qe='Write the 4×4 global stiffness matrix of a 2D truss element in terms of $EA/L$, $l$ and $m$ (order $u_1,v_1,u_2,v_2$). Where does it come from?',
 qf='ماتریس سختی سراسری ۴×۴ المان خرپای دوبعدی را بر حسب $EA/L$، $l$ و $m$ بنویس (ترتیب $u_1,v_1,u_2,v_2$). از کجا می‌آید؟',
 ae='$$\\mathbf K_e=\\frac{EA}{L}\\begin{bmatrix}l^2&lm&-l^2&-lm\\\\lm&m^2&-lm&-m^2\\\\-l^2&-lm&l^2&lm\\\\-lm&-m^2&lm&m^2\\end{bmatrix}$$ It is $\\mathbf K_e=\\mathbf T^T\\mathbf k_e\\mathbf T$ with the local $\\mathbf k_e=\\frac{EA}{L}\\begin{bmatrix}1&-1\\\\-1&1\\end{bmatrix}$ and $\\mathbf T=\\begin{bmatrix}l&m&0&0\\\\0&0&l&m\\end{bmatrix}$.',
 af='$\\mathbf K_e=\\mathbf T^T\\mathbf k_e\\mathbf T$؛ ماتریس محلی $\\frac{EA}{L}[[1,-1],[-1,1]]$ با ماتریس تبدیل $\\mathbf T$ به مختصات سراسری برده می‌شود و الگوی $[[T,-T],[-T,T]]$ با $T=[[l^2,lm],[lm,m^2]]$ به دست می‌آید.',
 src=[[FS,'p. 11 (T matrix, truss $k_e$)'],['N4 FEM procedure.pdf','coordinate transformation']], app=[[11,'Truss $\\mathbf k_e$ (local) and $\\mathbf T$'],[11,'$\\mathbf d_e=\\mathbf T\\mathbf D_e$']],
 info=dict(
  found='The formula sheet (p. 11) gives only the LOCAL truss matrix and the 3D transformation $\\mathbf T$ (2×6). The global 2D matrix is NOT printed: you must build it as $\\mathbf T^T\\mathbf k_e\\mathbf T$ (drop the $n$ terms in 2D) or remember the pattern.',
  fa='ماتریس محلی فقط در امتداد میله است (۲×۲). برای اینکه با جابه‌جایی‌های x و y کار کنیم، با T تبدیل می‌کنیم. نتیجه یک الگوی ساده است: بلوک T = [[l², lm],[lm, m²]] با علامت مثبت روی قطر بلوک‌ها و منفی روی بلوک‌های غیرقطری. این ماتریس در برگه‌ی فرمول نیست و باید ساختش را بلد باشی.',
  mem='"Plus–minus–minus–plus" blocks: [[+T, −T], [−T, +T]]. Every row sums to zero (rigid-body motion gives no force).',
  mist='Forgetting the minus signs in the off-diagonal blocks; using $\\sin$ for $l$; mixing the DOF order.',
  short='Check: each row sums to 0 and the matrix is symmetric.'))

card(id='e26-q2-04', topic='fem', sub='Assembly', type='ca', pri='P1', diff=2, years=[2026],
 qe='Three bars meet at node 4: bar 1 ($l=0.6,m=-0.8$), bar 2 ($l=0,m=-1$), bar 3 ($l=-0.6,m=-0.8$), each with $EA/L=50\\,000$ kN/m. Find the 2×2 stiffness block of node 4 ($U_4,V_4$).',
 qf='سه میله در گره ۴ به هم می‌رسند: میله‌ی ۱ ($l=0.6,m=-0.8$)، میله‌ی ۲ ($l=0,m=-1$)، میله‌ی ۳ ($l=-0.6,m=-0.8$)، هر کدام با $EA/L=50\\,000$ kN/m. بلوک ۲×۲ سختی گره ۴ ($U_4,V_4$) را پیدا کن.',
 ae='Add $\\frac{EA}{L}\\begin{bmatrix}l^2&lm\\\\lm&m^2\\end{bmatrix}$ of every bar: $K_{UU}=50\\,000(0.36+0+0.36)=36\\,000$, $K_{UV}=50\\,000(-0.48+0+0.48)=0$, $K_{VV}=50\\,000(0.64+1+0.64)=114\\,000$ kN/m. So $\\begin{bmatrix}36\\,000&0\\\\0&114\\,000\\end{bmatrix}$.',
 af='سهم همه‌ی میله‌ها را جمع کن: $K_{UU}=36\\,000$، $K_{UV}=0$ (سهم میله‌های ۱ و ۳ هم را خنثی می‌کنند)، $K_{VV}=114\\,000$ kN/m.',
 src=[[E26,'Q2']], app=[],
 practice=dict(ask=[['K_UU (kN/m)',36000,0.01],['K_UV (kN/m)',0,0.5],['K_VV (kN/m)',114000,0.01]],
   hints=['Topic: assembly (direct stiffness method).','Method: every bar connected to node 4 adds its $T$ block to the node-4 diagonal.','$T=\\begin{bmatrix}l^2&lm\\\\lm&m^2\\end{bmatrix}$','Bar 1: $l^2=0.36$, $lm=-0.48$, $m^2=0.64$.','The $lm$ terms of bars 1 and 3 have opposite signs and cancel.']),
 info=dict(
  fa='در روش سختی مستقیم، هر عضوی که به یک گره وصل است، بلوک T خودش را روی قطر آن گره اضافه می‌کند. برای گره ۴ سه میله داریم؛ جمع می‌کنیم. چون سازه متقارن است، جمله‌ی lm حذف می‌شود و حرکت افقی و عمودی گره ۴ از هم جدا می‌شوند.',
  phys='$K_{VV}$ is large because all three bars resist vertical motion; only the two inclined bars resist horizontal motion.',
  mist='Adding only one bar. Forgetting $m^2=1$ for the vertical bar.'))

card(id='e26-q2-05', topic='fem', sub='Spring supports', type='se', pri='P1', diff=1, years=[2026],
 qe='Node 2 can move only vertically and rests on a spring $k_c=200\\,000$ kN/m. The vertical bar above node 4 adds $50\\,000$ to $K_{V_2V_2}$. What is the final diagonal term $K_{V_2V_2}$ and why?',
 qf='گره ۲ فقط عمودی حرکت می‌کند و روی فنری با $k_c=200\\,000$ kN/m است. میله‌ی عمودی ۵۰٬۰۰۰ به $K_{V_2V_2}$ اضافه می‌کند. جمله‌ی قطری نهایی $K_{V_2V_2}$ چقدر است و چرا؟',
 ae='$K_{V_2V_2}=50\\,000+200\\,000=250\\,000$ kN/m. A spring to the ground acts like an element with one free end: it adds its stiffness only to the diagonal term of the DOF it is attached to.',
 af='$K_{V_2V_2}=250\\,000$ kN/m. فنری که به زمین وصل است فقط روی جمله‌ی قطری همان DOF اضافه می‌شود.',
 src=[[E26,'Q2 (hint in the question)']], app=[],
 info=dict(
  fa='فنر را مثل یک المان میله‌ای در نظر بگیر که یک سرش ثابت (زمین) است. ماتریسش $k[[1,-1],[-1,1]]$ است، ولی ردیف و ستون سر ثابت حذف می‌شود و فقط $k$ روی قطر DOF آزاد می‌ماند.',
  mist='Adding the spring to the off-diagonal terms, or to node 4 instead of node 2.',
  mem='Ground spring = "+k on the diagonal". Spring between two nodes = full $k[[1,-1],[-1,1]]$.'))

card(id='e26-q2-06', topic='fem', sub='Solving K D = R', type='ca', pri='P1', diff=2, years=[2026],
 qe='Unknowns $[V_1,V_2,V_3,U_4,V_4]$, $\\mathbf R=[0,0,0,0,-144]^T$ kN, and (kN/m) $$\\mathbf K=\\begin{bmatrix}64\\,000&0&0&24\\,000&-32\\,000\\\\0&250\\,000&0&0&-50\\,000\\\\0&0&64\\,000&-24\\,000&-32\\,000\\\\24\\,000&0&-24\\,000&36\\,000&0\\\\-32\\,000&-50\\,000&-32\\,000&0&114\\,000\\end{bmatrix}$$ Solve for $U_4$ and $V_4$ by hand.',
 qf='مجهول‌ها $[V_1,V_2,V_3,U_4,V_4]$ و $\\mathbf R=[0,0,0,0,-144]^T$ kN با ماتریس K داده‌شده. $U_4$ و $V_4$ را دستی حل کن.',
 ae='Symmetry: $U_4=0$, $V_3=V_1$. Row 1: $64\\,000V_1=32\\,000V_4\\Rightarrow V_1=V_4/2$. Row 2: $V_2=V_4/5$. Row 5: $-64\\,000\\,\\tfrac{V_4}{2}-50\\,000\\,\\tfrac{V_4}{5}+114\\,000V_4=72\\,000\\,V_4=-144$ → $V_4=-0.002$ m $=-2.0$ mm. Also $V_1=V_3=-1.0$ mm, $V_2=-0.4$ mm.',
 af='با تقارن $U_4=0$ و $V_3=V_1$. از سطر ۱: $V_1=V_4/2$؛ از سطر ۲: $V_2=V_4/5$؛ در سطر ۵ جای‌گذاری کن: $72\\,000V_4=-144$ ← $V_4=-2$ mm.',
 src=[[E26,'Q2']], app=[[14,'Inverse of a 2×2 matrix (useful for small systems)']],
 practice=dict(ask=[['U4 (mm)',0,0.01],['V4 (mm)',-2.0,0.01],['V1 (mm)',-1.0,0.01],['V2 (mm)',-0.4,0.01]],
   hints=['Topic: solving a linear system.','Use symmetry first: which displacements are equal or zero?','Rows 1 and 2 have only two non-zero terms: express $V_1$, $V_2$ in $V_4$.','$V_1=V_4/2$, $V_2=V_4/5$','Put them in row 5: $(-32\\,000-10\\,000+114\\,000)V_4=-144$.']),
 info=dict(
  fa='به جای وارون کردن ماتریس ۵×۵، از ساختار استفاده کن: تقارن دو مجهول را حذف می‌کند و سطرهای ۱ و ۲ فقط دو جمله دارند. هر مجهول را بر حسب $V_4$ بنویس و در سطر آخر بگذار. جواب منفی یعنی رو به پایین (همان جهت بار).',
  phys='Node 4 moves down 2 mm; the springs carry the load, so the top nodes move down too (1 mm and 0.4 mm). The stiff centre spring moves least.',
  short='Express everything in the one unknown that carries the load, then use the last row.',
  mist='Sign of the load ($-144$, downwards). Forgetting kN and kN/m give m, not mm.'))

card(id='e26-q2-07', topic='fem', sub='Element forces', type='ca', pri='P1', diff=2, years=[2026,2025],
 qe='With $V_1=-1.0$ mm, $V_4=-2.0$ mm, $U_4=0$ (bar 1: $E=200$ GPa, $L=5$ m, $l=0.6$, $m=-0.8$, $A=1250$ mm²), find the stress and axial force in bar 1. Tension or compression?',
 qf='با $V_1=-1.0$ mm، $V_4=-2.0$ mm و $U_4=0$، تنش و نیروی محوری میله‌ی ۱ را پیدا کن. کششی یا فشاری؟',
 ae='$\\sigma=\\frac{E}{L}[l(U_4-U_1)+m(V_4-V_1)]=\\frac{200\\,000\\ \\text{MPa}}{5000\\ \\text{mm}}\\cdot(-0.8)(-2+1)\\ \\text{mm}=32$ MPa (positive → tension). $N=\\sigma A=32\\times1250=40\\,000$ N $=40$ kN.',
 af='$\\sigma=\\frac{E}{L}(l\\Delta u+m\\Delta v)=32$ MPa، مثبت یعنی کشش. $N=\\sigma A=40$ kN.',
 src=[[E26,'Q2 check']], app=[[9,'$\\sigma=E\\varepsilon$, $\\varepsilon=\\partial u/\\partial x$'],[11,'$\\mathbf B=[-1/l_e\\ \\ 1/l_e]$, $\\mathbf d_e=\\mathbf T\\mathbf D_e$']],
 practice=dict(ask=[['σ (MPa)',32,0.01],['N (kN)',40,0.01]],
   hints=['Topic: stress recovery in a truss bar.','Find the change of length along the bar: $\\delta=l\\,\\Delta U+m\\,\\Delta V$.','$\\delta=0.6(0-0)+(-0.8)(-2-(-1))=0.8$ mm','$\\varepsilon=\\delta/L=0.8/5000$','$\\sigma=E\\varepsilon$ with $E=200\\,000$ MPa.']),
 info=dict(
  fa='اول تغییر طول میله را حساب کن: تصویر جابه‌جایی نسبی دو سر روی امتداد میله. بعد کرنش = تغییر طول/طول و تنش = E × کرنش. اگر مثبت شد میله کشیده شده است (کشش).',
  phys='Node 4 moves down more than node 1, so the bar gets longer → tension. This makes sense: the load hangs below.',
  mem='Stretch = direction · (end displacement − start displacement).',
  mist='Using only $V_4$ and forgetting that node 1 also moves. Mixing MPa and kN: 1 MPa × 1 mm² = 1 N.'))

card(id='e26-q2-08', topic='fem', sub='Verification', type='th', pri='P2', diff=1, years=[2026],
 qe='How can you check the truss answer ($V_4=-2$ mm; spring forces; bar forces 40, 80, 40 kN) in under a minute?',
 qf='چطور جواب خرپا را (با $V_4=-2$ mm، نیروی فنرها و نیروی میله‌ها ۴۰، ۸۰ و ۴۰ kN) در کمتر از یک دقیقه چک می‌کنی؟',
 ae='Two equilibrium checks: (1) node 4 vertical: $2(40)(0.8)+80=144$ kN $=P$ ✓. (2) Springs: $2(32\\,000)(0.001)+200\\,000(0.0004)=64+80=144$ kN ✓. Total support force must equal the applied load.',
 af='دو چک تعادل: در گره ۴ جمع مؤلفه‌های عمودی نیروی میله‌ها = ۱۴۴ kN، و جمع نیروی فنرها = ۱۴۴ kN.',
 src=[[E26,'Q2']], app=[],
 info=dict(fa='چک تعادل سریع‌ترین راه پیدا کردن اشتباه علامت یا جمع است. اگر جمع نیروی تکیه‌گاه‌ها با بار برابر نشد، جایی در ماتریس اشتباه شده.',
  short='Always end an FEM answer with "Check: ΣF = 0 ✓" — examiners give marks for it.'))

card(id='e26-q2-09', topic='fem', sub='Data inconsistencies', type='er', pri='P2', diff=2, years=[2026],
 qe='In the 2026 truss question the figure gives side bars $A=1250$ mm² and centre bar $A=1000$ mm², but the table gives $A_s=1000$ and $A_c=1250$ mm². What should you do in the exam, and how much does it change $V_4$?',
 qf='در سؤال خرپای ۲۰۲۶ شکل مساحت میله‌های کناری را ۱۲۵۰ و میله‌ی وسط را ۱۰۰۰ mm² داده و جدول برعکس. سر امتحان چه کار کنی و $V_4$ چقدر عوض می‌شود؟',
 ae='Write one sentence stating which values you use and why, then solve consistently. Figure values: $V_4=-2.000$ mm (clean numbers, likely intended). Table values: $V_4=-1.893$ mm, $V_1=V_3=-0.841$ mm, $V_2=-0.451$ mm. The method is the same; only $EA/L$ changes (side 40 000, centre 62 500 kN/m).',
 af='در یک جمله بنویس از کدام عدد استفاده می‌کنی و چرا، بعد یکدست حل کن. با عدد شکل $V_4=-2.000$ mm و با عدد جدول $V_4=-1.893$ mm. روش یکی است؛ فقط $EA/L$ عوض می‌شود.',
 src=[[E26,'Q2 figure vs table']], app=[],
 practice=dict(ask=[['V4 with table areas (mm)',-1.893,0.005]],hints=['Side bars: $EA/L=200\\cdot10^6\\cdot10^{-3}/5=40\\,000$; centre: $200\\cdot10^6\\cdot1.25\\cdot10^{-3}/4=62\\,500$.','Diagonal terms change: $K_{V_1V_1}=32\\,000+25\\,600$, $K_{V_2V_2}=200\\,000+62\\,500$.','Same elimination: express $V_1,V_2$ in $V_4$ and use row 5.']),
 info=dict(fa='وقتی داده‌ها با هم تناقض دارند، ساکت یکی را انتخاب نکن. فرض را بنویس؛ مصحح روش درست را نمره می‌دهد. عددهای شکل جواب گرد می‌دهند، که معمولاً نشانه‌ی منظور طراح است.',
  mist='Mixing: using the figure area for one bar and the table area for another.'))

card(id='e26-q2-int', topic='fem', sub='Truss elements', type='in', pri='P1', diff=3, years=[2026], origin='exam',
 qe='(2026 Q2, 20 marks) Plane truss: nodes 1 $(-3,0)$, 2 $(0,0)$, 3 $(3,0)$ are fixed horizontally and sit on vertical springs ($k_s=32\\,000$ kN/m at nodes 1 and 3, $k_c=200\\,000$ kN/m at node 2). Bars 1–4, 2–4, 3–4 meet at node 4 $(0,-4)$. $E=200$ GPa; side bars $A=1250$ mm², centre bar $A=1000$ mm² (figure values). Load $P=144$ kN downwards and $H=0$ at node 4. Find the displacement of node 4.',
 qf='(سؤال ۲ امتحان ۲۰۲۶، ۲۰ نمره) خرپای صفحه‌ای: گره‌های ۱ $(-3,0)$، ۲ $(0,0)$ و ۳ $(3,0)$ افقی ثابت‌اند و روی فنرهای عمودی قرار دارند ($k_s=32\\,000$ در گره‌های ۱ و ۳ و $k_c=200\\,000$ kN/m در گره ۲). میله‌های ۱–۴، ۲–۴ و ۳–۴ در گره ۴ $(0,-4)$ به هم می‌رسند. $E=200$ GPa؛ مساحت میله‌های کناری ۱۲۵۰ و میله‌ی وسط ۱۰۰۰ mm² (عدد شکل). بار ۱۴۴ kN رو به پایین و $H=0$ در گره ۴. جابه‌جایی گره ۴ را پیدا کن.',
 ae='$U_4=0$, $V_4=-2.0$ mm (down). (Also $V_1=V_3=-1.0$ mm, $V_2=-0.4$ mm; bar forces 40, 80, 40 kN tension.)',
 af='$U_4=0$ و $V_4=-2.0$ mm (رو به پایین).',
 src=[[E26,'Q2']], app=[[11,'Truss $\\mathbf k_e$, $\\mathbf T$'],[9,'$\\sigma=E\\varepsilon$']], pre=['e26-q2-01','e26-q2-02','e26-q2-03','e26-q2-04','e26-q2-05','e26-q2-06','e26-q2-07','e26-q2-08'],
 practice=dict(ask=[['U4 (mm)',0,0.01],['V4 (mm)',-2.0,0.01]],hints=['Topic: plane truss with spring supports (FEM).','Method: direct stiffness method; use symmetry.','Element: $\\frac{EA}{L}[[T,-T],[-T,T]]$; springs on the diagonal.','All three bars have $EA/L=50\\,000$ kN/m.','Rows 1, 2 give $V_1=V_4/2$, $V_2=V_4/5$.']),
 steps=[
  ['Persian translation','$\\text{(see the FA button on the question)}$','ترجمه‌ی کامل سؤال را با دکمه‌ی «فا» ببین.'],
  ['Understand the problem','A statically supported plane truss on elastic springs. We need the nodal displacement of node 4 under a vertical load: a linear FEM (direct stiffness) problem.','یک خرپای صفحه‌ای روی فنرهای الاستیک داریم و باید جابه‌جایی گره ۴ زیر بار عمودی را با روش سختی مستقیم پیدا کنیم.'],
  ['Prerequisites','Direction cosines; 2D truss element matrix $\\mathbf T^T\\mathbf k_e\\mathbf T$; assembly; springs on the diagonal; solving a linear system.','کسینوس هادی، ماتریس المان خرپا، سرهم‌بندی، فنر روی قطر و حل دستگاه خطی.'],
  ['Given','Coordinates; $E=200$ GPa; $A_{side}=1250$, $A_c=1000$ mm²; $k_s=32\\,000$, $k_c=200\\,000$ kN/m; $P=144$ kN down; $H=0$.','داده‌ها: مختصات، E، مساحت‌ها، سختی فنرها و بار.'],
  ['Unknowns','$V_1,V_2,V_3,U_4,V_4$; asked: $U_4,V_4$.','مجهول‌ها: $V_1,V_2,V_3,U_4,V_4$؛ خواسته: $U_4$ و $V_4$.'],
  ['Formula selection','Element: $\\mathbf K_e=\\frac{EA}{L}\\begin{bmatrix}\\mathbf T&-\\mathbf T\\\\-\\mathbf T&\\mathbf T\\end{bmatrix}$ (from p. 11: local $k_e$ and $\\mathbf T$). Springs: $+k$ on the diagonal. Equilibrium: $\\mathbf{KD}=\\mathbf R$.','فرمول‌ها: ماتریس المان از صفحه‌ی ۱۱ برگه، فنر روی قطر، و $\\mathbf{KD}=\\mathbf R$.'],
  ['Strategy','1) element data, 2) element matrices, 3) assemble 5×5 with springs, 4) use symmetry, 5) solve, 6) check equilibrium.','نقشه: داده‌ی المان‌ها، ماتریس المان، سرهم‌بندی ۵×۵ با فنر، تقارن، حل، چک تعادل.'],
  ['Detailed solution','$EA/L$: side $200\\cdot10^6\\cdot1.25\\cdot10^{-3}/5=50\\,000$; centre $200\\cdot10^6\\cdot10^{-3}/4=50\\,000$ kN/m. Bar 1 ($l=0.6,m=-0.8$): $m^2$-term $32\\,000$, $lm$-term $-24\\,000$, $l^2$-term $18\\,000$. Assemble: $$\\mathbf K=\\begin{bmatrix}64\\,000&0&0&24\\,000&-32\\,000\\\\0&250\\,000&0&0&-50\\,000\\\\0&0&64\\,000&-24\\,000&-32\\,000\\\\24\\,000&0&-24\\,000&36\\,000&0\\\\-32\\,000&-50\\,000&-32\\,000&0&114\\,000\\end{bmatrix}$$ Symmetry $U_4=0$, $V_3=V_1$. Row 1 → $V_1=V_4/2$; row 2 → $V_2=V_4/5$; row 5 → $72\\,000\\,V_4=-144$.','همه‌ی میله‌ها $EA/L=50\\,000$ دارند. ماتریس را سرهم کن، فنرها را روی قطر اضافه کن، با تقارن مجهول‌ها را کم کن و از سطر ۵ مقدار $V_4$ را به دست بیاور.'],
  ['Final answer','$U_4=0$, $V_4=-0.002$ m $=-2.0$ mm.','$U_4=0$ و $V_4=-2.0$ mm.'],
  ['Verification','Bar forces 40, 80, 40 kN (tension); node 4: $2(40)(0.8)+80=144$ ✓; springs $64+80=144$ kN ✓. Units: kN ÷ kN/m = m ✓.','تعادل گره ۴ و جمع نیروی فنرها هر دو ۱۴۴ kN است.'],
  ['Interpretation','The load goes through the bars (all in tension) into the springs. The stiff centre spring takes 80 kN, each side spring 32 kN.','بار از میله‌ها (همه کششی) به فنرها می‌رود؛ فنر سخت وسط ۸۰ و هر فنر کناری ۳۲ کیلونیوتن می‌گیرد.'],
  ['Exam-ready solution','DOFs $V_1,V_2,V_3,U_4,V_4$. All bars $EA/L=50\\,000$ kN/m; $T$-blocks give $\\mathbf K$ above (springs added on the diagonal). Symmetry $U_4=0$, $V_1=V_3$. $V_1=V_4/2$, $V_2=V_4/5$, $72\\,000V_4=-144$ ⇒ $V_4=-2.0$ mm, $U_4=0$. Check ΣF = 144 kN ✓.','نسخه‌ی کوتاه امتحانی همین چند خط است.'],
  ['Shortcut','With symmetry you only need rows 1, 2 and 5 — no 5×5 inverse.','با تقارن فقط سطرهای ۱، ۲ و ۵ لازم است.'],
  ['Common mistakes','Treating springs as fixed supports; wrong signs of $lm$; unit errors (GPa·mm²); forgetting the springs in the reactions check.','اشتباه‌های رایج: فنر را تکیه‌گاه ثابت گرفتن، علامت lm، واحدها.'],
  ['Variations','Non-zero $H$ (then $U_4\\neq0$ and symmetry breaks); a fixed support instead of a spring (remove that DOF); different areas (see the table values); asking for reactions or bar stresses.','تغییرهای ممکن: بار افقی، تکیه‌گاه ثابت به جای فنر، مساحت‌های دیگر، یا خواستن تنش و واکنش.'],
  ['References','2026 exam Q2; formula sheet 2026 p. 11 (truss $k_e$, $\\mathbf T$), p. 9 ($\\sigma=E\\varepsilon$); N4 FEM procedure.','مرجع: سؤال ۲ امتحان ۲۰۲۶؛ برگه‌ی فرمول صفحه‌های ۹ و ۱۱؛ جزوه‌ی N4.']],
 info=dict(fa='این مسئله‌ی کامل از کنار هم گذاشتن کارت‌های پیش‌نیاز ساخته شده. اگر گیر کردی، اول کارت‌های پیش‌نیاز را مرور کن.'))

# ---------------------------------------------------------------- Q1 theory
card(id='e26-q1-d', topic='la', sub='Solvability of linear systems', type='ca', pri='P1', diff=2, years=[2026], origin='exam',
 qe='The last two rows of an upper-triangular augmented matrix $[\\mathbf K|\\mathbf R]$ (10 unknowns) are $[0\\cdots0\\ \\ 3\\ \\ -1\\ |\\ 4]$ and $[0\\cdots0\\ \\ 6\\ \\ -2\\ |\\ 8]$; rows 1–8 have non-zero pivots. Does a solution exist? Is it unique?',
 qf='دو سطر آخر ماتریس افزوده‌ی $[\\mathbf K|\\mathbf R]$ (۱۰ مجهول) این‌ها هستند: $[0\\cdots0\\ 3\\ -1\\ |\\ 4]$ و $[0\\cdots0\\ 6\\ -2\\ |\\ 8]$؛ سطرهای ۱ تا ۸ محور غیرصفر دارند. جواب هست؟ یکتاست؟',
 ae='$R_{10}-2R_9=[0\\cdots0\\ 0\\ 0\\ |\\ 0]$, i.e. $0=0$. rank $\\mathbf K$ = rank $[\\mathbf K|\\mathbf R]$ = 9 < 10. Consistent → a solution exists; one free unknown → infinitely many solutions (not unique). $\\mathbf K$ is singular, like a structure with a missing support.',
 af='$R_{10}-2R_9$ سطر صفر می‌دهد. رتبه‌ی هر دو ۹ و کمتر از ۱۰ است: جواب وجود دارد ولی یکتا نیست (بی‌نهایت جواب)؛ K منفرد است.',
 src=[[E26,'Q1d']], app=[],
 info=dict(
  fa='قضیه‌ی رتبه (روشه–کاپلی): اگر رتبه‌ی K با رتبه‌ی ماتریس افزوده برابر باشد جواب هست؛ اگر این رتبه برابر تعداد مجهول‌ها باشد یکتاست. اینجا سطر ۱۰ مضرب سطر ۹ است (حتی سمت راست: ۸ = ۲×۴)، پس اطلاعات جدیدی نمی‌دهد و یک مجهول آزاد می‌ماند. در سازه یعنی K منفرد است: سازه مکانیزم دارد یا تکیه‌گاه کم است.',
  phys='A singular K means the structure can move without strain (rigid-body mode). In practice: add supports.',
  mem='Compare the last row: [0…0 | 0] → infinite; [0…0 | c≠0] → none; pivot ≠ 0 → unique.',
  mist='Saying "no solution" just because a row becomes zero. A zero row with zero on the right side is fine (0 = 0).',
  short='Look only at the last two rows: is one a multiple of the other, including R?',
  vary='If row 10 were $[\\ldots6\\ -2\\ |\\ 9]$: $R_{10}-2R_9$ gives $0=1$ → no solution (inconsistent).'))

card(id='e26-q1-d2', topic='la', sub='Solvability of linear systems', type='er', pri='P2', diff=2, years=[2026], origin='generated',
 qe='Find the mistake: "After elimination the last row of $[\\mathbf K|\\mathbf R]$ is $[0\\ 0\\ 0\\ |\\ 5]$. Since the last pivot is zero, there are infinitely many solutions."',
 qf='اشتباه را پیدا کن: «بعد از حذف، سطر آخر $[\\mathbf K|\\mathbf R]$ برابر $[0\\ 0\\ 0\\ |\\ 5]$ است. چون محور آخر صفر است، بی‌نهایت جواب داریم.»',
 ae='Wrong. The row says $0=5$, which is impossible: rank $\\mathbf K$ < rank $[\\mathbf K|\\mathbf R]$ → NO solution (inconsistent system). Infinitely many solutions need the right side to be zero too ($0=0$).',
 af='اشتباه است. سطر می‌گوید $0=5$ که غیرممکن است؛ پس دستگاه جواب ندارد. بی‌نهایت جواب فقط وقتی است که سمت راست هم صفر باشد.',
 src=[[E26,'Q1d (variation)']], app=[], info=dict(fa='همیشه به سمت راست سطر صفر نگاه کن، نه فقط سمت چپ.'))

card(id='e26-q1-a-se', topic='fem', sub='Element types', type='se', pri='P2', diff=1, years=[2026], origin='adapted',
 qe='A horizontal member is pinned at one end and you must carry a vertical tip load. Which element type do you need, a truss (bar) or a beam element, and why?',
 qf='یک عضو افقی یک سرش مفصلی است و باید بار عمودی سر آزاد را تحمل کند. المان خرپا (میله) لازم است یا المان تیر؟ چرا؟',
 ae='A beam element. A truss element has only axial stiffness (1 DOF per node along the bar), so it gives zero stiffness perpendicular to the bar (mechanism). A beam element has transverse displacement and rotation DOFs with bending stiffness $EI$ — but the beam must also be clamped (not pinned) at the support, otherwise it still rotates freely.',
 af='المان تیر. المان خرپا فقط سختی محوری دارد و در جهت عمود سختی صفر است. تیر جابه‌جایی عرضی و دوران با سختی خمشی $EI$ دارد، ولی تکیه‌گاه هم باید گیردار باشد، وگرنه باز آزادانه می‌چرخد.',
 src=[[E26,'Q1a'],[FS,'p. 9–13 (truss vs Euler–Bernoulli beam)']], app=[[12,'Beam shape functions'],[13,'Beam stiffness matrix']],
 info=dict(fa='نکته‌ی ظریف: حتی با المان تیر، اگر تکیه‌گاه مفصلی باشد دوران آزاد است و سازه مکانیزم می‌ماند. برای بار عرضی کنسول، تکیه‌گاه گیردار لازم است.'))

# ---------------------------------------------------------------- Q3
card(id='e26-q3-b', topic='prob', sub='Rayleigh distribution', type='ca', pri='P1', diff=1, years=[2026,2025,2023], origin='exam',
 qe='$H_s=12$ m, narrow-band Gaussian sea, zero mean. (i) Probability that one crest exceeds 25 m. (ii) The crest height exceeded by 1 % of crests.',
 qf='$H_s=12$ m، دریای گاوسی باند باریک با میانگین صفر. (۱) احتمال اینکه یک قله از ۲۵ متر بیشتر شود. (۲) ارتفاع قله‌ای که ۱٪ قله‌ها از آن بیشترند.',
 ae='$\\sigma=H_s/4=3$ m. Crests are Rayleigh: $P(C>c)=e^{-c^2/(2\\sigma^2)}$. (i) $e^{-625/18}=e^{-34.7}\\approx8.3\\times10^{-16}$. (ii) $c=\\sigma\\sqrt{-2\\ln0.01}=3\\times3.035=9.10$ m.',
 af='$\\sigma=3$ m و قله‌ها رایلی‌اند. (۱) حدود $8.3\\times10^{-16}$، عملاً صفر. (۲) $c=3\\sqrt{-2\\ln0.01}=9.10$ m.',
 src=[[E26,'Q3b'],['TA Note Oct 21.pdf',''],[FS,'p. 2 (Rayleigh)']], app=[[2,'Rayleigh: $F_X(x)=1-\\exp[-\\frac12(x/\\sigma)^2]$']],
 practice=dict(ask=[['σ (m)',3,0.01],['1 % crest c (m)',9.10,0.01]],hints=['Topic: distribution of crests of a narrow-band process.','$\\sigma$ from $H_s$: $H_s=4\\sigma$.','Formula sheet p. 2: Rayleigh CDF.','Set $\\exp(-c^2/18)=0.01$.','$c=\\sqrt{-18\\ln0.01}$']),
 info=dict(
  found='$H_s=4\\sqrt{m_0}=4\\sigma$ is NOT on the formula sheet — memorise it. The Rayleigh CDF is on p. 2.',
  fa='در فرایند گاوسی باند باریک، هر سیکل یک قله دارد و توزیع قله‌ها رایلی است با همان σ فرایند. احتمال تجاوز $e^{-c^2/2\\sigma^2}$ است. برای «ارتفاع با احتمال تجاوز p» معادله را برعکس حل کن.',
  phys='25 m is more than 8σ: practically impossible in one crest. But in a long storm with many crests the chance of a large maximum grows (that is the [F]^N idea).',
  mem='$H_s=4\\sigma$; Rayleigh exceedance = $e^{-\\frac12(c/\\sigma)^2}$.',
  mist='Using $\\sigma=H_s/2$; using the Gaussian instead of Rayleigh for crests; forgetting the ½ in the exponent.',
  vary='Ask for the crest exceeded by 1 in 1000 waves: $c=3\\sqrt{2\\ln1000}=11.15$ m.'))

card(id='e26-q3-b-v', topic='prob', sub='Rayleigh distribution', type='ca', pri='P2', diff=1, years=[2026], origin='generated',
 qe='Practice variation: $H_s=8$ m, narrow-band Gaussian. Find the crest height exceeded with probability 0.1 % (one crest).',
 qf='تمرین مشابه: $H_s=8$ m و فرایند باند باریک. ارتفاع قله‌ای که با احتمال ۰٫۱٪ از آن بیشتر می‌شود را پیدا کن.',
 ae='$\\sigma=2$ m; $c=2\\sqrt{-2\\ln0.001}=2\\times3.717=7.43$ m.',
 af='$\\sigma=2$ m و $c=2\\sqrt{-2\\ln0.001}=7.43$ m.',
 src=[[E26,'Q3b (adapted)']], app=[[2,'Rayleigh']],
 practice=dict(ask=[['c (m)',7.43,0.01]],hints=['$\\sigma=H_s/4$','$c=\\sigma\\sqrt{-2\\ln p}$ with $p=0.001$.']), info=dict(fa='همان روش سؤال 3b با عدد دیگر.'))

card(id='e26-q3-d', topic='proc', sub='Autocorrelation and memory', type='co', pri='P1', diff=2, years=[2026], origin='exam',
 qe='A NARX model predicts $x_n$ from $x_{n-1},\\dots,x_{n-k}$. For which process can you use a smaller history $k$: (A) a narrow-band or (B) a broad-band process? Explain with the autocorrelation function.',
 qf='مدل NARX مقدار $x_n$ را از $x_{n-1},\\dots,x_{n-k}$ پیش‌بینی می‌کند. برای کدام فرایند تاریخچه‌ی کوتاه‌تر $k$ کافی است: (A) باند باریک یا (B) باند پهن؟ با تابع خودهمبستگی توضیح بده.',
 ae='(B) broad-band. $R(\\tau)$ and $S(\\omega)$ are a Fourier pair: a wide spectrum gives a narrow $R(\\tau)$ that decays quickly → values far apart are uncorrelated → short memory, small $k$. A narrow-band spectrum gives a slowly decaying oscillating $R(\\tau)$ → long memory → large $k$.',
 af='(B) باند پهن. طیف پهن ← R باریک و سریع‌میرا ← حافظه‌ی کوتاه ← k کوچک. طیف باریک ← R نوسانی و آهسته‌میرا ← حافظه‌ی بلند.',
 src=[[E26,'Q3d'],[FS,'p. 4 (Wiener–Khinchin pair)']], app=[[4,'$S_{XX}(\\omega)=\\frac1{2\\pi}\\int R_{XX}(\\tau)e^{-i\\omega\\tau}d\\tau$']],
 info=dict(fa='اصل «عدم قطعیت فوریه»: هر چه چیزی در یک حوزه باریک‌تر باشد، در حوزه‌ی دیگر پهن‌تر است. طیف پهن یعنی سیگنال شبیه نویز است و زود «فراموش می‌کند». طیف باریک یعنی سیگنال شبیه یک سینوسی منظم است و مدت طولانی به گذشته‌اش شبیه است.',
  mem='Wide in frequency ⇔ narrow in time (short memory).',
  mist='Confusing "narrow-band" with "short memory" because both sound "small".'))

# ---------------------------------------------------------------- Q4
card(id='e26-q4-c', topic='dyn', sub='Quasi-static vs dynamic', type='se', pri='P1', diff=2, years=[2026,2025], origin='exam',
 qe='Load bands: LF 0.02–0.10 rad/s, WF 0.60–1.00 rad/s. DOFs: $\\omega_n=5$ ($\\zeta=0.05$), $0.9$ ($\\zeta=0.4$), $0.3$ ($\\zeta=0.03$), $0.8$ ($\\zeta=0.05$) rad/s. Which DOF can be analysed quasi-statically, and which is genuinely dynamic? Give the condition.',
 qf='باندهای بار: LF بین ۰٫۰۲ و ۰٫۱۰ و WF بین ۰٫۶ و ۱٫۰ rad/s. چهار DOF با $\\omega_n$ برابر ۵، ۰٫۹، ۰٫۳ و ۰٫۸. کدام را می‌توان شبه‌استاتیک تحلیل کرد و کدام واقعاً دینامیکی است؟ شرط را بنویس.',
 ae='Quasi-static if all load frequencies satisfy $\\beta=\\omega/\\omega_n\\ll1$ (DAF ≈ 1). DOF 1 ($\\omega_n=5$): $\\beta\\le0.2$ in both bands → quasi-static. DOF 4 ($\\omega_n=0.8$, inside the WF band, $\\zeta=0.05$) → resonant, DAF up to 10 → genuinely dynamic.',
 af='شرط: $\\beta\\ll1$ برای همه‌ی فرکانس‌های بار. DOF 1 شبه‌استاتیک است. DOF 4 فرکانس طبیعی‌اش وسط باند موج است و تشدید دارد (DAF تا ۱۰).',
 src=[[E26,'Q4c'],[FS,'p. 8 (DAF)']], app=[[8,'DAF $=1/\\sqrt{(1-(\\omega/\\omega_n)^2)^2+(2\\xi\\omega/\\omega_n)^2}$']],
 info=dict(fa='برای هر DOF، β را در دو سر هر باند حساب کن و DAF را ببین. اگر $\\omega_n$ داخل باند بار باشد، تشدید رخ می‌دهد. DOF 2 هم نزدیک تشدید است ولی میرایی زیاد (۰٫۴) بزرگ‌نمایی را به حدود ۱٫۳ محدود می‌کند. DOF 3 برای موج در ناحیه‌ی اینرسی است (پاسخ کوچک‌تر از استاتیک).',
  short='Ask one question per DOF: is $\\omega_n$ far above every load frequency? If yes → quasi-static.',
  mist='Calling DOF 3 quasi-static for WF: there $\\beta>1$ (inertia-controlled), not $\\beta\\ll1$.'))

card(id='e26-q4-d', topic='proc', sub='Response of linear systems', type='ca', pri='P1', diff=2, years=[2026,2025,2023], origin='exam',
 qe='DOF 1: $m=100$ t, $c=50$ kN·s/m, $k=2500$ kN/m. Load $\\bar F+F_{LF}$ with $\\bar F=200$ kN and $S_{LF}=31\\,250$ kN²·s/rad (flat on 0.02–0.10 rad/s). Find $\\sigma_{F_{LF}}$, the distribution of $q_1$ and its 99 % quantile.',
 qf='DOF 1 با $m=100$ t، $c=50$ و $k=2500$ kN/m. بار $\\bar F+F_{LF}$ با $\\bar F=200$ kN و $S_{LF}=31\\,250$ (تخت بین ۰٫۰۲ و ۰٫۱۰ rad/s). انحراف معیار بار، توزیع $q_1$ و چندک ۹۹٪ آن را پیدا کن.',
 ae='$\\sigma_{LF}^2=31\\,250\\times0.08=2500$ kN² → $\\sigma_{LF}=50$ kN. Quasi-static ($\\omega_n=5\\gg0.1$): $q_1=F/k\\sim N(0.08,\\ 0.02^2)$ m. 99 %: $0.08+2.326\\times0.02=0.127$ m.',
 af='$\\sigma_{LF}=50$ kN. چون شبه‌استاتیک است، $q_1=F/k$ گاوسی با میانگین ۰٫۰۸ و σ=۰٫۰۲ متر است. چندک ۹۹٪ برابر ۰٫۱۲۷ متر.',
 src=[[E26,'Q4d'],[FS,'p. 4 (spectral moments), p. 6 (Gaussian table)']], app=[[4,'$m_0=\\int S\\,d\\omega$'],[6,'Standard Gaussian table ($z_{0.99}=2.326$)']],
 practice=dict(ask=[['σ_LF (kN)',50,0.01],['mean q1 (m)',0.08,0.01],['σ_q1 (m)',0.02,0.01],['q1 99% (m)',0.1265,0.01]],hints=['Topic: linear transfer of a Gaussian load.','Variance = area under the spectrum.','$\\sigma^2=S_0(\\omega_2-\\omega_1)$','Quasi-static: $q=F/k$ (divide mean and σ by k).','99 %: $z=2.326$ from the Gaussian table (p. 6).']),
 info=dict(
  found='The formula sheet defines $m_n=\\int_0^\\infty\\omega^nS\\,d\\omega$ (p. 4) and has the Gaussian table (p. 6). That a linear function of a Gaussian is Gaussian is NOT printed — memorise it.',
  fa='سه قدم: (۱) واریانس بار = مساحت زیر طیف (اینجا مستطیل). (۲) چون DOF 1 شبه‌استاتیک است، پاسخ = بار/سختی؛ میانگین و σ هر دو بر k تقسیم می‌شوند. (۳) چون بار گاوسی است و رابطه خطی، پاسخ هم گاوسی است؛ چندک را از جدول z بگیر.',
  mist='Taking the square root too early ($\\sigma=31\\,250\\times0.08$); forgetting the mean; using z = 2.33 vs 2.326 is fine, but not 1.645 (that is 95 %).',
  vary='Ask for the probability that $q_1>0.15$ m: $z=(0.15-0.08)/0.02=3.5$ → $P\\approx2.3\\times10^{-4}$.'))

card(id='e26-q4-e', topic='ext', sub='Short-term extremes', type='ca', pri='P1', diff=3, years=[2026,2025], origin='exam',
 qe='DOF 4: $m=2000$ t, $c=160$ kN·s/m, $k=1280$ kN/m, wave load $S_{WF}=4000$ kN²·s/rad (flat, 0.6–1.0 rad/s), $\\bar F=200$ kN. Using $\\sigma^2\\approx\\pi S_0/(2kc)$, find $\\sigma_{q4}$, $N$ in 3 h and the 90 % value of the 3-hour maximum.',
 qf='DOF 4 با $m=2000$، $c=160$ و $k=1280$؛ طیف بار موج $4000$ (تخت بین ۰٫۶ و ۱٫۰) و $\\bar F=200$ kN. با $\\sigma^2\\approx\\pi S_0/(2kc)$ مقدار $\\sigma_{q4}$، تعداد قله‌ها در ۳ ساعت و مقدار ۹۰٪ بیشینه‌ی ۳ ساعته را پیدا کن.',
 ae='$\\sigma^2=4000\\pi/(2\\cdot1280\\cdot160)=0.0307$ m² → $\\sigma=0.175$ m. $T_z\\approx T_n=2\\pi/0.8=7.85$ s → $N=10\\,800/7.85\\approx1375$. $y_{0.9}=\\sigma\\sqrt{-2\\ln(1-0.9^{1/N})}=0.763$ m above the mean; with $\\bar F/k=0.156$ m → ≈ 0.92 m.',
 af='$\\sigma=0.175$ m، $N\\approx1375$، مقدار ۹۰٪ بیشینه حدود ۰٫۷۶ متر بالای میانگین؛ با میانگین ۰٫۱۵۶ جمعاً حدود ۰٫۹۲ متر.',
 src=[[E26,'Q4e'],[FS,'p. 5 ($T_z$), p. 2 (Rayleigh)']], app=[[5,'$T_z=2\\pi\\sqrt{m_0/m_2}$'],[2,'Rayleigh CDF']],
 practice=dict(ask=[['σ_q4 (m)',0.175,0.02],['N',1375,0.02],['y90 above mean (m)',0.763,0.02]],hints=['Topic: short-term extreme of a narrow-band response.','Response variance from the given approximation.','$\\sigma^2=\\pi S_0/(2kc)$','Narrow-band → $T_z\\approx T_n=2\\pi/\\omega_n$, $N=10\\,800/T_z$.','$F_{max}=[1-e^{-y^2/2\\sigma^2}]^N$; solve $=0.9$.']),
 info=dict(
  found='$T_z$ is on p. 5 and the Rayleigh CDF on p. 2. The white-noise approximation $\\sigma^2=\\pi S_0/(2kc)$ is given in the 2026 question as a hint; it is not on the formula sheet.',
  fa='پاسخ DOF 4 باند باریک است (حول $\\omega_n$ متمرکز). پس قله‌ها رایلی‌اند و تعدادشان در ۳ ساعت تقریباً $10800/T_n$. توزیع بیشینه $[F_{Rayleigh}]^N$ است. معادله را برای احتمال ۰٫۹ برعکس حل کن. در آخر میانگین استاتیکی را اضافه کن.',
  mist='Forgetting the mean $\\bar F/k$; using $N=10\\,800/T_p$ of the waves instead of the response; using $\\sigma$ of the load instead of the response.',
  short='$y_p\\approx\\sigma\\sqrt{2\\ln(N/-\\ln p)}$ is an easy approximation: here $0.175\\sqrt{2\\ln(1375/0.105)}=0.763$.'))

card(id='e26-q4-ab', topic='dyn', sub='SDOF parameters', type='ca', pri='P1', diff=1, years=[2026,2025,2024], origin='exam',
 qe='DOF 3: $m=1000$ t, $c=18$ kN·s/m, $k=90$ kN/m. Find $\\omega_n$, $T_n$, $\\zeta$, $\\omega_d$ and the DAF at resonance.',
 qf='DOF 3 با $m=1000$ t، $c=18$ و $k=90$ kN/m. مقدار $\\omega_n$، $T_n$، $\\zeta$، $\\omega_d$ و DAF در تشدید را پیدا کن.',
 ae='$\\omega_n=\\sqrt{90/1000}=0.3$ rad/s; $T_n=2\\pi/0.3=20.9$ s; $\\zeta=18/(2\\sqrt{90\\cdot1000})=18/600=0.03$; $\\omega_d=0.3\\sqrt{1-0.0009}=0.300$ rad/s; DAF$(\\omega_n)=1/(2\\zeta)=16.7$.',
 af='$\\omega_n=0.3$، $T_n=20.9$ s، $\\zeta=0.03$، $\\omega_d\\approx0.300$ و DAF در تشدید ۱۶٫۷.',
 src=[[E26,'Q4a–b'],[FS,'p. 7–8']], app=[[7,'$\\omega_n=\\sqrt{k/m}$, $\\xi=c/(2\\sqrt{mk})$, $T=2\\pi/\\omega$'],[8,'DAF']],
 practice=dict(ask=[['ωn (rad/s)',0.3,0.01],['Tn (s)',20.94,0.01],['ζ',0.03,0.01],['DAF at resonance',16.67,0.01]],hints=['Formula sheet p. 7.','$\\omega_n=\\sqrt{k/m}$ (t and kN/m give rad/s).','$\\xi=c/(2\\sqrt{mk})$','At $\\omega=\\omega_n$ the DAF formula gives $1/(2\\xi)$.']),
 info=dict(found='All four formulas are on p. 7–8 of the formula sheet; $\\omega_d=\\omega_n\\sqrt{1-\\zeta^2}$ is NOT printed.',
  fa='فرمول‌ها همه در صفحه‌ی ۷ و ۸ برگه هستند، جز فرکانس طبیعی میرا که باید حفظ باشی. DAF در $\\omega=\\omega_n$ به $1/(2\\zeta)$ ساده می‌شود.',
  mist='Using $c/(2km)$; forgetting the square root in $\\omega_n$.'))

# ---------------------------------------------------------------- Q5
card(id='e26-q5-c', topic='ext', sub='Long-term analysis', type='ca', pri='P1', diff=2, years=[2026,2025,2024], origin='exam',
 qe='Long-term analysis with $H_s$ in 9 bins, $T_p$ in 24 bins, $U_w$ in 10 bins, and 50 random seeds of 3-hour simulations per sea state. (i) Which term of $F_{Z}(z)=\\iiint F_{Z|H_s,T_p,U_w}\\,f_{H_s,T_p,U_w}\\,dh\\,dt\\,du$ is replaced by a fitted Gumbel? (ii) How many simulations?',
 qf='تحلیل بلندمدت با ۹ دسته‌ی $H_s$، ۲۴ دسته‌ی $T_p$ و ۱۰ دسته‌ی $U_w$، و ۵۰ seed شبیه‌سازی ۳ ساعته برای هر حالت دریا. (۱) کدام جمله‌ی انتگرال با گامبل برازش‌شده جایگزین می‌شود؟ (۲) چند شبیه‌سازی؟',
 ae='(i) The conditional short-term CDF $F_{Z_{3hr\\,max}|H_s,T_p,U_w}(z|h,t,u)$: one Gumbel fitted to the 50 maxima of each sea state. (ii) $9\\times24\\times10\\times50=108\\,000$ simulations.',
 af='(۱) CDF شرطی کوتاه‌مدت؛ برای هر حالت دریا یک گامبل به ۵۰ بیشینه برازش می‌شود. (۲) ۱۰۸٬۰۰۰ شبیه‌سازی.',
 src=[[E26,'Q5c'],[FS,'p. 4 (long-term distribution)']], app=[[4,'Long-term distribution (triple integral)'],[2,'Gumbel']],
 practice=dict(ask=[['number of simulations',108000,0.001]],hints=['Each combination of bins is one sea state.','Multiply the numbers of bins and seeds.']),
 info=dict(fa='انتگرال بلندمدت همان قانون احتمال کل است: «احتمال بیشینه در یک حالت دریا» × «احتمال آن حالت دریا»، جمع روی همه‌ی حالت‌ها. بخش شرطی را از شبیه‌سازی به دست می‌آوریم؛ چون از هر حالت فقط ۵۰ نمونه بیشینه داریم، به آن‌ها گامبل برازش می‌کنیم.',
  mem='Long-term = Σ (short-term CDF × probability of the sea state).'))

card(id='e26-q5-d', topic='ext', sub='Return values', type='ca', pri='P1', diff=2, years=[2026,2025,2024], origin='exam',
 qe='What exceedance probability per 3-hour period defines the 50-year 3-hour maximum, and which equation do you solve?',
 qf='مقدار بیشینه‌ی ۳ ساعته‌ی ۵۰ ساله با چه احتمال تجاوزی در هر دوره‌ی ۳ ساعته تعریف می‌شود و چه معادله‌ای را حل می‌کنی؟',
 ae='A year has $365\\times24/3=2920$ three-hour periods, so $q=1/(50\\times2920)=6.85\\times10^{-6}$. Solve $F_{Z_{3hr\\,max}}(z_{50})=1-q$ numerically (long-term CDF as a sum over all sea states). If the long-term CDF is one Gumbel: $z_{50}=\\alpha-\\beta\\ln(-\\ln(1-q))=\\alpha+11.89\\beta$.',
 af='در هر سال ۲۹۲۰ دوره‌ی ۳ ساعته داریم، پس $q=1/(50\\times2920)=6.85\\times10^{-6}$. معادله‌ی $F(z_{50})=1-q$ را عددی حل کن.',
 src=[[E26,'Q5d'],['TA note Oct 28.pdf','']], app=[[4,'Long-term distribution'],[2,'Gumbel CDF']],
 practice=dict(ask=[['q per 3 h (×1e-6)',6.849,0.01],['Gumbel factor: −ln(−ln(1−q))',11.89,0.01]],hints=['How many 3-hour periods in 50 years?','$q=1/(50\\times2920)$','For small q: $-\\ln(-\\ln(1-q))\\approx-\\ln q$.']),
 info=dict(fa='مقدار N ساله یعنی مقداری که به‌طور میانگین یک بار در N سال رد می‌شود. چون توزیع ما برای «یک دوره‌ی ۳ ساعته» است، احتمال را به تعداد دوره‌های ۳ ساعته در N سال تقسیم می‌کنیم.',
  mist='Using $q=1/50$ (annual) with a 3-hour distribution.',
  mem='2920 = 365 × 8 (eight 3-hour periods per day).'))

card(id='e26-q5-b', topic='ext', sub='Gumbel paper', type='de', pri='P1', diff=2, years=[2026,2025,2024], origin='exam',
 qe='Derive why the Gumbel CDF is a straight line on Gumbel probability paper, and say what the slope and intercept give.',
 qf='نشان بده چرا CDF گامبل روی کاغذ احتمال گامبل یک خط راست است و شیب و عرض از مبدأ چه می‌دهند.',
 ae='$F=\\exp[-\\exp(-(y-\\alpha)/\\beta)]$. Take $\\ln$: $\\ln F=-e^{-(y-\\alpha)/\\beta}$. Multiply by $-1$ and take $\\ln$ again: $-\\ln(-\\ln F)=(y-\\alpha)/\\beta$. With $z=-\\ln(-\\ln F)$ this is $z=\\frac1\\beta y-\\frac\\alpha\\beta$: a straight line with slope $1/\\beta$ and intercept $-\\alpha/\\beta$ (it crosses $z=0$ at $y=\\alpha$). Plot sorted data with $F_i=i/(n+1)$.',
 af='دو بار لگاریتم بگیر تا $-\\ln(-\\ln F)=(y-\\alpha)/\\beta$ شود: خط راست با شیب $1/\\beta$ که در $y=\\alpha$ از صفر رد می‌شود.',
 src=[[E26,'Q5b'],[FS,'p. 2 (Gumbel)']], app=[[2,'Gumbel: $F=\\exp[-\\exp(-(x-\\mu)/\\beta)]$, $E=\\mu+0.57722\\beta$']],
 info=dict(found='The formula sheet writes the Gumbel location as $\\mu$ (not $\\alpha$) and gives $E[X]=\\mu+0.57722\\beta$, $\\mathrm{Var}=(1.28255\\beta)^2$ on p. 2. The exam text printed 0.5722 — the correct value is 0.5772.',
  fa='کاغذ احتمال یعنی محورها را طوری تغییر می‌دهیم که CDF مدل خط راست شود. اگر داده‌ها روی خط بیفتند، مدل مناسب است. شیب و محل عبور خط پارامترها را می‌دهند.',
  mem='"Two logs make it straight."'))

card(id='e26-q5-a', topic='ext', sub='Short-term extremes', type='th', pri='P1', diff=1, years=[2026,2025,2022], origin='exam',
 qe='State the three assumptions behind $F_{Y_{3hr}}(c)=\\left[1-\\exp\\left(-\\tfrac12(c/\\sigma_Y)^2\\right)\\right]^{N_{3hr}}$.',
 qf='سه فرض پشت فرمول $F_{Y_{3hr}}(c)=[1-\\exp(-\\tfrac12(c/\\sigma_Y)^2)]^{N}$ را بنویس.',
 ae='1) Stationary process in the 3 hours (sea state constant, so $\\sigma_Y$ and $N$ are constant). 2) Zero-mean narrow-band Gaussian response → individual maxima are Rayleigh with $\\sigma_Y$. 3) The $N$ maxima are independent (and identically distributed) → multiply: $[F_C]^N$.',
 af='۱) ایستایی در ۳ ساعت. ۲) پاسخ گاوسی باند باریک با میانگین صفر، پس قله‌ها رایلی‌اند. ۳) قله‌ها مستقل و هم‌توزیع‌اند، پس احتمال‌ها ضرب می‌شوند.',
 src=[[E26,'Q5a']], app=[[2,'Rayleigh CDF']],
 info=dict(fa='هر فرض یک بخش فرمول را توجیه می‌کند: ایستایی ← σ و N ثابت؛ گاوسی باند باریک ← رایلی؛ استقلال ← توان N.', mem='S-G-I: Stationary, Gaussian narrow-band, Independent.'))

# ---------------------------------------------------------------- Appendix navigation (formula sheet 2026)
APP=[
 ('Where on the formula sheet are the DAF and the phase angle?','DAF و زاویه‌ی فاز کجای برگه‌ی فرمول‌اند؟','Page 8 (continuation of "Equation of Motion", which starts on p. 7 with $\\omega_n$, $T$ and $\\xi$).','صفحه‌ی ۸ (ادامه‌ی «معادله‌ی حرکت» که از صفحه‌ی ۷ شروع می‌شود).',8,'dyn'),
 ('Where are the Rayleigh, Gumbel and Weibull distributions?','توزیع‌های رایلی، گامبل و وایبول کجا هستند؟','Page 2, "Probabilistic models" (also Poisson, exponential, Gaussian; Gumbel mean $\\mu+0.57722\\beta$, variance $(1.28255\\beta)^2$).','صفحه‌ی ۲، «مدل‌های احتمالاتی».',2,'prob'),
 ('Where is the PDF of $Y=g(X)$ (transformation of variables)?','PDF متغیر $Y=g(X)$ (تبدیل متغیر) کجاست؟','Page 3, "Transformation of variables": $f_Y(y)=\\sum f_X(x_j)\\,|dx/dy|_{x_j}$ and the CDF for monotone increasing/decreasing $g$.','صفحه‌ی ۳، «تبدیل متغیرها».',3,'prob'),
 ('Where are the linear regression formulas for $b_0$ and $b_1$?','فرمول‌های رگرسیون خطی $b_0$ و $b_1$ کجا هستند؟','Page 4, "Linear regression" (also the matrix form with $\\sum x_i$, $\\sum x_i^2$).','صفحه‌ی ۴، «رگرسیون خطی».',4,'reg'),
 ('Where are the autocorrelation–spectrum Fourier pair and the spectral moments?','جفت فوریه‌ی خودهمبستگی–طیف و گشتاورهای طیفی کجا هستند؟','Page 4, "Stationary stochastic processes" (double-sided $S_{XX}$; $m_n=\\int_0^\\infty\\omega^nS\\,d\\omega$). $T_z$ and $S_{\\dot X\\dot X}=\\omega^2S_{XX}$ are on p. 5.','صفحه‌ی ۴ و ادامه در صفحه‌ی ۵.',4,'proc'),
 ('Where is the long-term distribution integral?','انتگرال توزیع بلندمدت کجاست؟','Page 4, "Long-term distribution" (with $H_s$, $T_p$, $U_c$).','صفحه‌ی ۴، «توزیع بلندمدت».',4,'ext'),
 ('Where are the truss shape functions, B matrix and local stiffness matrix?','توابع شکل، ماتریس B و ماتریس سختی محلی خرپا کجا هستند؟','Page 11 ("Derived element matrices – Truss element"); the coordinate transformation $\\mathbf T$ is also on p. 11. Truss mass and force matrices are on p. 12.','صفحه‌ی ۱۱ (و جرم و نیرو در صفحه‌ی ۱۲).',11,'fem'),
 ('Where is the Euler–Bernoulli beam stiffness matrix?','ماتریس سختی تیر اویلر–برنولی کجاست؟','Page 13 (in natural coordinates, element length $2a$). Beam shape functions are on p. 12.','صفحه‌ی ۱۳ (توابع شکل در صفحه‌ی ۱۲).',13,'fem'),
 ('Which page has the standard Gaussian table?','جدول توزیع نرمال استاندارد در کدام صفحه است؟','Page 6.','صفحه‌ی ۶.',6,'prob'),
 ('Where is the inverse of a 2×2 matrix?','وارون ماتریس ۲×۲ کجاست؟','Page 14: $\\mathbf A^{-1}=\\frac{1}{ad-bc}\\begin{bmatrix}d&-b\\\\-c&a\\end{bmatrix}$.','صفحه‌ی ۱۴.',14,'la'),
 ('Where are $\\mathbf k_e=\\int\\mathbf B^T\\mathbf c\\mathbf B\\,dV$ and the consistent mass matrix $\\int\\rho\\mathbf N^T\\mathbf N\\,dV$?','فرمول کلی $\\mathbf k_e$ و ماتریس جرم کجاست؟','Page 10, "Basic element matrices in local coordinate system" (force matrices continue on p. 11).','صفحه‌ی ۱۰.',10,'fem'),
]
for i,(qe,qf,ae,af,p,t) in enumerate(APP,1):
    card(id=f'app-{i:02d}', topic=t, sub='Formula sheet navigation', type='ap', pri='P2', diff=1, years=[2026], origin='concept',
     qe=qe, qf=qf, ae=ae, af=af, src=[[FS,f'p. {p}']], app=[[p,'']], info=dict(fa='سر امتحان، دانستن جای دقیق فرمول وقت زیادی ذخیره می‌کند. فهرست برگه در صفحه‌ی ۱ است.'))

# not on the sheet
card(id='app-12', topic='prob', sub='Formula sheet navigation', type='ap', pri='P1', diff=1, years=[2026], origin='concept',
 qe='Which of these are NOT on the 2026 formula sheet and must be memorised: $H_s=4\\sigma$; $\\omega_d=\\omega_n\\sqrt{1-\\zeta^2}$; $F_{max}=[F]^N$; global 2D truss $\\mathbf K_e$; $T_z=2\\pi\\sqrt{m_0/m_2}$?',
 qf='کدام‌یک از این‌ها در برگه‌ی فرمول ۲۰۲۶ نیست و باید حفظ شود: $H_s=4\\sigma$؛ $\\omega_d=\\omega_n\\sqrt{1-\\zeta^2}$؛ $F_{max}=[F]^N$؛ ماتریس سراسری خرپای دوبعدی؛ $T_z=2\\pi\\sqrt{m_0/m_2}$؟',
 ae='Not on the sheet: $H_s=4\\sigma$, $\\omega_d$, $F_{max}=[F]^N$ and the global 2D truss matrix. $T_z$ IS on the sheet (p. 5).',
 af='در برگه نیستند: $H_s=4\\sigma$، $\\omega_d$، $[F]^N$ و ماتریس سراسری خرپا. $T_z$ در صفحه‌ی ۵ هست.',
 src=[[FS,'all pages checked']], app=[[5,'$T_z$']], info=dict(fa='این‌ها را روی یک کارت کوچک برای مرور روز امتحان بنویس.'))

# ---------------------------------------------------------------- formula selection / error detection extras
card(id='sel-01', topic='ext', sub='Choosing distributions', type='se', pri='P1', diff=2, years=[2026,2025,2024,2023], origin='concept',
 qe='Match each quantity to its usual distribution: (a) sea surface elevation at a time, (b) individual crest heights of a narrow-band sea, (c) the 3-hour maximum, (d) $H_s$ over many years.',
 qf='هر کمیت را به توزیع معمولش وصل کن: (الف) ارتفاع سطح دریا در یک لحظه، (ب) ارتفاع تک‌قله‌ها در دریای باند باریک، (ج) بیشینه‌ی ۳ ساعته، (د) $H_s$ در طول سال‌ها.',
 ae='(a) Gaussian; (b) Rayleigh; (c) Gumbel (or $[F_{Rayleigh}]^N$); (d) Weibull (often 3-parameter) or lognormal.',
 af='(الف) گاوسی؛ (ب) رایلی؛ (ج) گامبل یا $[F]^N$؛ (د) وایبول یا لگ‌نرمال.',
 src=[['N13_Short term and long term statistics.pdf',''],[FS,'p. 2']], app=[[2,'all four distributions']],
 info=dict(fa='سطح دریا جمع موج‌های زیادی است ← گاوسی (حد مرکزی). قله‌های فرایند گاوسی باند باریک ← رایلی. بیشینه‌ی تعداد زیادی مقدار ← گامبل. Hs بلندمدت ← وایبول.', mem='Process → Gaussian; peaks → Rayleigh; maxima → Gumbel; sea states → Weibull.'))

card(id='err-01', topic='dyn', sub='SDOF parameters', type='er', pri='P2', diff=1, years=[2026], origin='generated',
 qe='Find the mistake: "$m=400$ t, $c=288$ kN·s/m, $k=324$ kN/m, so $\\zeta=c/(2km)=288/(2\\cdot324\\cdot400)=0.0011$ — practically undamped."',
 qf='اشتباه را پیدا کن: «$m=400$، $c=288$، $k=324$، پس $\\zeta=c/(2km)=0.0011$؛ عملاً بدون میرایی.»',
 ae='The formula is $\\zeta=c/(2\\sqrt{km})$. $\\sqrt{324\\cdot400}=360$, so $\\zeta=288/720=0.40$ — heavily damped, not undamped.',
 af='فرمول درست $\\zeta=c/(2\\sqrt{km})$ است. $\\zeta=288/720=0.40$؛ یعنی میرایی زیاد.',
 src=[[E26,'Q4b (DOF 2)'],[FS,'p. 7']], app=[[7,'$\\xi=c/(2\\sqrt{mk})$']], info=dict(fa='یکای ζ بدون بعد است؛ $c/(2km)$ بعد دارد (s/kg)، پس همین چک واحد اشتباه را نشان می‌دهد.', short='Dimension check: ζ must be dimensionless.'))

card(id='err-02', topic='proc', sub='Spectral moments', type='er', pri='P2', diff=2, years=[2026], origin='generated',
 qe='Find the mistake: "$S_{LF}=31\\,250$ kN²s/rad on 0.02–0.10 rad/s, so $\\sigma_{LF}=31\\,250\\times0.08=2500$ kN."',
 qf='اشتباه را پیدا کن: «طیف ۳۱۲۵۰ بین ۰٫۰۲ و ۰٫۱۰، پس $\\sigma_{LF}=31\\,250\\times0.08=2500$ kN.»',
 ae='The area under the spectrum is the VARIANCE: $\\sigma^2=2500$ kN², so $\\sigma=50$ kN.',
 af='مساحت زیر طیف واریانس است، نه انحراف معیار: $\\sigma^2=2500$ و $\\sigma=50$ kN.',
 src=[[E26,'Q4d'],[FS,'p. 4']], app=[[4,'$m_0$']], info=dict(fa='واحد را چک کن: kN²·s/rad × rad/s = kN²؛ پس نتیجه واریانس است.', short='Units: spectrum × frequency = unit².'))

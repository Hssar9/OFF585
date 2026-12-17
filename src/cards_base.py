# OFF585 flashcards: (topic, source, q_en, a_en, q_fa, a_fa)
# topics: fem, dyn, proc, prob, ext, reg
C = []
def c(t, src, qe, ae, qf, af): C.append(dict(t=t, s=src, qe=qe, ae=ae, qf=qf, af=af))

# ---------------- FEM ----------------
c('fem','E25 1a','What is the purpose of a shape function?',
  'It interpolates the displacement inside an element from the nodal values: u(x) = N(x)·d. Nᵢ = 1 at node i and 0 at the other nodes, and ΣNᵢ = 1. From it we get strain, stress and the element stiffness matrix.',
  'هدف تابع شکل چیست؟',
  'جابه‌جایی داخل المان را از مقدارهای گره‌ای درون‌یابی می‌کند: u(x) = N(x)·d. مقدار Nᵢ در گره i برابر ۱ و در گره‌های دیگر صفر است و جمع همه ۱ می‌شود. از آن کرنش، تنش و ماتریس سختی المان به دست می‌آید.')
c('fem','E26 1b · E25 1b','The shape function is a polynomial of order p. What is the order of the strain?',
  'Order p − 1, because strain is the derivative of displacement (ε = du/dx). Cubic shape function → quadratic strain; linear → constant strain.',
  'تابع شکل چندجمله‌ای درجه p است. کرنش چه درجه‌ای دارد؟',
  'درجه p − 1، چون کرنش مشتق جابه‌جایی است (ε = du/dx). تابع شکل درجه سه ← کرنش درجه دو؛ خطی ← کرنش ثابت.')
c('fem','','What is the B matrix?',
  'The strain–displacement matrix: B = L·N (derivatives of the shape functions), so ε = B·d.',
  'ماتریس B چیست؟',
  'ماتریس کرنش–جابه‌جایی: B = L·N (مشتق توابع شکل)، پس ε = B·d.')
c('fem','','General formula of the element stiffness matrix, and the result for a bar.',
  'k = ∫ Bᵀ E B dV. For a bar (truss) element: k = (EA/L)·[[1, −1], [−1, 1]].',
  'فرمول کلی ماتریس سختی المان و نتیجه برای میله.',
  'k = ∫ Bᵀ E B dV. برای المان میله (خرپا): k = (EA/L)·[[1, −1], [−1, 1]].')
c('fem','E26 1c · E24 1b','DOFs of one truss element: local and global, in 2D and 3D?',
  'Local: 2 (one axial displacement per node). Global: 4 in 2D (u, v per node) and 6 in 3D (u, v, w per node).',
  'درجه‌های آزادی یک المان خرپا در دستگاه محلی و سراسری، دوبعدی و سه‌بعدی؟',
  'محلی: ۲ (یک جابه‌جایی محوری در هر گره). سراسری: در دوبعدی ۴ (u و v در هر گره) و در سه‌بعدی ۶ (u، v و w در هر گره).')
c('fem','E26 1c','How do you count the total DOFs of a structure?',
  'Number of nodes × DOFs per node (2D truss 2, 3D truss 3, 2D frame 3, 3D frame 6). Not elements × element DOFs, because nodes are shared. Supports then remove some DOFs.',
  'تعداد کل درجه‌های آزادی سازه را چطور می‌شماری؟',
  'تعداد گره × DOF هر گره (خرپای دوبعدی ۲، خرپای سه‌بعدی ۳، قاب دوبعدی ۳، قاب سه‌بعدی ۶). نه تعداد المان × DOF المان، چون گره‌ها مشترک‌اند. بعد تکیه‌گاه‌ها بعضی را حذف می‌کنند.')
c('fem','','Direction cosines of a 2D bar from node 1 to node 2?',
  'l = cos θ = (x₂ − x₁)/L, m = sin θ = (y₂ − y₁)/L, with L = √((x₂ − x₁)² + (y₂ − y₁)²).',
  'کسینوس‌های هادی یک میله‌ی دوبعدی از گره ۱ به گره ۲؟',
  'l = cos θ = (x₂ − x₁)/L و m = sin θ = (y₂ − y₁)/L، که L = √((x₂ − x₁)² + (y₂ − y₁)²).')
c('fem','E26 P2 · E25 P2','Global stiffness matrix of a 2D truss element?',
  'k = (EA/L)·[[T, −T], [−T, T]] with T = [[l², lm], [lm, m²]]. Order: u₁, v₁, u₂, v₂.',
  'ماتریس سختی سراسری المان خرپای دوبعدی؟',
  'k = (EA/L)·[[T, −T], [−T, T]] که T = [[l², lm], [lm, m²]]. ترتیب: u₁، v₁، u₂، v₂.')
c('fem','E26 P2','Stress in a truss bar from the nodal displacements?',
  'σ = (E/L)·[−l −m l m]·d = (E/L)·(l(u₂ − u₁) + m(v₂ − v₁)). Positive = tension. Axial force N = σA.',
  'تنش در میله‌ی خرپا از جابه‌جایی گره‌ها؟',
  'σ = (E/L)·[−l −m l m]·d = (E/L)·(l(u₂ − u₁) + m(v₂ − v₁)). مثبت یعنی کشش. نیروی محوری N = σA.')
c('fem','','What is the direct stiffness method (assembly)?',
  'Add each element matrix k into the global K at the rows and columns of its global DOFs. Shared DOFs get the sum of the contributions.',
  'روش سختی مستقیم (سرهم‌بندی) چیست؟',
  'ماتریس هر المان را در سطر و ستون‌های DOF سراسری خودش به K اضافه کن. DOFهای مشترک جمع سهم‌ها را می‌گیرند.')
c('fem','','Why is K singular before boundary conditions are applied?',
  'The free structure can move as a rigid body without any strain, so K·D = 0 has non-zero solutions and det K = 0. Supports remove the rigid-body modes.',
  'چرا K قبل از اعمال شرایط مرزی منفرد است؟',
  'سازه‌ی آزاد می‌تواند بدون هیچ کرنشی به صورت صلب حرکت کند، پس K·D = 0 جواب غیرصفر دارد و det K = 0. تکیه‌گاه‌ها مودهای صلب را حذف می‌کنند.')
c('fem','','How do you apply boundary conditions and get reactions?',
  'Split DOFs into free (f) and supported (s). Solve K_ff·D_f = R_f − K_fs·D_s (D_s = 0 for fixed supports). Then reactions R_s = K_sf·D_f + K_ss·D_s.',
  'شرایط مرزی را چطور اعمال می‌کنی و واکنش‌ها را چطور به دست می‌آوری؟',
  'DOFها را به آزاد (f) و تکیه‌گاهی (s) تقسیم کن. K_ff·D_f = R_f − K_fs·D_s را حل کن (برای تکیه‌گاه ثابت D_s = 0). بعد واکنش‌ها R_s = K_sf·D_f + K_ss·D_s.')
c('fem','E26 P2','How do you model a spring support in FEM?',
  'Add the spring stiffness k_spring to the diagonal term of that DOF in the global K. The spring force is k_spring × displacement.',
  'تکیه‌گاه فنری را در FEM چطور مدل می‌کنی؟',
  'سختی فنر را به جمله‌ی قطری همان DOF در K سراسری اضافه کن. نیروی فنر = سختی فنر × جابه‌جایی.')
c('fem','E26 P2','How can symmetry make a truss problem smaller?',
  'With symmetric geometry and load, antisymmetric displacements are zero (for example the horizontal displacement on the axis) and mirrored nodes move equally. In a half model, members and springs on the axis get half their stiffness, and the load on the axis is halved.',
  'تقارن چطور مسئله‌ی خرپا را کوچک‌تر می‌کند؟',
  'وقتی هندسه و بار متقارن‌اند، جابه‌جایی‌های پادمتقارن صفرند (مثلاً جابه‌جایی افقی روی محور) و گره‌های قرینه یکسان حرکت می‌کنند. در مدل نیمه، عضو و فنر روی محور نصف سختی و بار روی محور نصف می‌شود.')
c('fem','E26 1a','A truss bar is pinned at one end and loaded perpendicular to it at the free end. What happens?',
  'Nothing resists the load: a truss bar has only axial stiffness. Strain and stress are zero, K is singular in that direction, and the bar is a mechanism that would just rotate. You need another member, a support or a beam element.',
  'میله‌ی خرپا که یک سرش مفصلی است در سر آزاد بار عمود می‌گیرد. چه می‌شود؟',
  'هیچ چیز در برابر بار مقاومت نمی‌کند: میله‌ی خرپا فقط سختی محوری دارد. کرنش و تنش صفرند، K در آن جهت منفرد است و میله مکانیزم است و فقط می‌چرخد. عضو یا تکیه‌گاه دیگر یا المان تیر لازم است.')
c('fem','E26 1d','Augmented matrix [K|R]: when is there a unique solution, infinitely many, or none?',
  'rank K = rank [K|R] = n → unique solution. rank K = rank [K|R] < n → infinitely many (K singular). rank K < rank [K|R] → no solution (a row like 0 = non-zero).',
  'ماتریس افزوده‌ی [K|R]: کی جواب یکتا، بی‌نهایت جواب یا بدون جواب داریم؟',
  'رتبه‌ی K = رتبه‌ی [K|R] = n ← جواب یکتا. رتبه‌ی K = رتبه‌ی [K|R] < n ← بی‌نهایت جواب (K منفرد). رتبه‌ی K < رتبه‌ی [K|R] ← بدون جواب (سطری مثل ۰ = عدد غیرصفر).')
c('fem','','What are the two steps of Gauss elimination?',
  '1) Forward elimination: make the matrix upper triangular with row operations on [K|R]. 2) Back substitution: solve from the last equation upwards.',
  'دو مرحله‌ی حذف گاوس چیست؟',
  '۱) حذف رو به جلو: با عملیات سطری روی [K|R] ماتریس را بالامثلثی کن. ۲) جای‌گذاری برگشتی: از معادله‌ی آخر به بالا حل کن.')
c('fem','','Main properties of the global stiffness matrix K?',
  'Symmetric, square, banded and sparse; positive semi-definite before supports and positive definite (invertible) after enough supports are added.',
  'ویژگی‌های اصلی ماتریس سختی سراسری K؟',
  'متقارن، مربعی، نواری و تُنُک؛ قبل از تکیه‌گاه نیمه‌معین مثبت و بعد از تکیه‌گاه کافی معین مثبت (وارون‌پذیر).')
c('fem','','DOFs and shape functions of a 2D beam element?',
  'Two DOFs per node: transverse displacement v and rotation θ (4 per element). The shape functions are cubic (Hermite). A 2D frame element adds the axial u: 3 per node.',
  'درجه‌های آزادی و توابع شکل المان تیر دوبعدی؟',
  'در هر گره دو DOF: جابه‌جایی عرضی v و دوران θ (۴ تا در المان). توابع شکل درجه سه (هرمیت) هستند. المان قاب دوبعدی u محوری را هم دارد: ۳ در هر گره.')
c('fem','','How do you check a truss FEM answer?',
  'Equilibrium: the support and spring reactions must add up to the applied loads, and the bar forces must balance at every free node. Also check the sign (tension/compression) makes physical sense.',
  'جواب FEM خرپا را چطور چک می‌کنی؟',
  'تعادل: جمع واکنش‌های تکیه‌گاه و فنر باید برابر بار وارده باشد و نیروی میله‌ها در هر گره آزاد متعادل باشد. علامت (کشش/فشار) هم باید منطقی باشد.')
c('fem','','Units check: what are the units of EA/L if E is in kPa, A in m² and L in m?',
  'kN/m (kPa·m²/m = kN/m). With E = 200 GPa = 200·10⁶ kPa, A = 1000 mm² = 10⁻³ m² and L = 4 m: EA/L = 50 000 kN/m.',
  'کنترل واحد: اگر E بر حسب kPa، A بر حسب m² و L بر حسب m باشد، EA/L چه واحدی دارد؟',
  'kN/m. با E = 200 GPa = 200·10⁶ kPa و A = 1000 mm² = 10⁻³ m² و L = 4 m: EA/L = 50 000 kN/m.')

# ---------------- Dynamics ----------------
c('dyn','','Equation of motion of a single-DOF system?',
  'm·ü + c·u̇ + k·u = F(t): inertia + damping + stiffness force = external force.',
  'معادله‌ی حرکت سیستم یک درجه آزادی؟',
  'm·ü + c·u̇ + k·u = F(t): نیروی اینرسی + میرایی + سختی = نیروی خارجی.')
c('dyn','E26 4a · E25 4a','Natural frequency and natural period?',
  'ωₙ = √(k/m) in rad/s, fₙ = ωₙ/2π in Hz, Tₙ = 2π/ωₙ in s. With m in tonnes and k in kN/m, ω comes out in rad/s directly.',
  'فرکانس طبیعی و دوره‌ی طبیعی؟',
  'ωₙ = √(k/m) بر حسب rad/s، fₙ = ωₙ/2π بر حسب هرتز، Tₙ = 2π/ωₙ بر حسب ثانیه. با جرم بر حسب تن و k بر حسب kN/m، ω مستقیم rad/s می‌شود.')
c('dyn','E26 4b','Damping ratio and critical damping?',
  'ζ = c/c_cr with c_cr = 2√(km) = 2mωₙ. ζ < 1 underdamped (oscillates), ζ = 1 critically damped, ζ > 1 overdamped.',
  'نسبت میرایی و میرایی بحرانی؟',
  'ζ = c/c_cr که c_cr = 2√(km) = 2mωₙ. ζ < 1 کم‌میرا (نوسان دارد)، ζ = 1 میرایی بحرانی، ζ > 1 فرامیرا.')
c('dyn','E26 4b','Damped natural frequency?',
  'ω_d = ωₙ√(1 − ζ²). For small damping (ζ ≤ 0.1) ω_d ≈ ωₙ.',
  'فرکانس طبیعی میرا؟',
  'ω_d = ωₙ√(1 − ζ²). برای میرایی کم (ζ ≤ 0.1) تقریباً ω_d ≈ ωₙ.')
c('dyn','','Free vibration of an underdamped system?',
  'u(t) = e^(−ζωₙt)·(A cos ω_d t + B sin ω_d t): oscillation at ω_d with an exponentially decaying amplitude. A and B come from u(0) and u̇(0).',
  'ارتعاش آزاد سیستم کم‌میرا؟',
  'u(t) = e^(−ζωₙt)·(A cos ω_d t + B sin ω_d t): نوسان با فرکانس ω_d و دامنه‌ای که نمایی کم می‌شود. A و B از u(0) و u̇(0) به دست می‌آیند.')
c('dyn','','Logarithmic decrement?',
  'δ = ln(uᵢ/uᵢ₊₁) = 2πζ/√(1 − ζ²) ≈ 2πζ. It gives ζ from two successive peaks of a free-decay record.',
  'کاهش لگاریتمی؟',
  'δ = ln(uᵢ/uᵢ₊₁) = 2πζ/√(1 − ζ²) ≈ 2πζ. از دو قله‌ی پشت‌سرهم رکورد میرایی آزاد، ζ را می‌دهد.')
c('dyn','E26 4a','Transfer function H(s) and frequency response H(ω)?',
  'Laplace transform with zero initial conditions: H(s) = U(s)/F(s) = 1/(ms² + cs + k). Put s = iω: H(ω) = 1/(k − mω² + icω).',
  'تابع انتقال H(s) و پاسخ فرکانسی H(ω)؟',
  'تبدیل لاپلاس با شرایط اولیه‌ی صفر: H(s) = U(s)/F(s) = 1/(ms² + cs + k). با s = iω: H(ω) = 1/(k − mω² + icω).')
c('dyn','','Laplace transforms of u̇ and ü?',
  'L{u̇} = sU(s) − u(0); L{ü} = s²U(s) − s·u(0) − u̇(0).',
  'تبدیل لاپلاس u̇ و ü؟',
  'L{u̇} = sU(s) − u(0) و L{ü} = s²U(s) − s·u(0) − u̇(0).')
c('dyn','E26 4b · E25 4b','Dynamic amplification factor (DAF)?',
  'DAF = |H(ω)|·k = 1/√((1 − β²)² + (2ζβ)²), with β = ω/ωₙ. It is the ratio of the dynamic amplitude to the static displacement F₀/k.',
  'ضریب بزرگ‌نمایی دینامیکی (DAF)؟',
  'DAF = |H(ω)|·k = 1/√((1 − β²)² + (2ζβ)²) که β = ω/ωₙ. نسبت دامنه‌ی دینامیکی به جابه‌جایی استاتیکی F₀/k است.')
c('dyn','E26 4b','DAF at resonance?',
  'At β = 1: DAF = 1/(2ζ). The true peak is 1/(2ζ√(1 − ζ²)) at β = √(1 − 2ζ²). Example: ζ = 0.05 → DAF = 10.',
  'DAF در تشدید؟',
  'در β = 1: DAF = 1/(2ζ). قله‌ی واقعی 1/(2ζ√(1 − ζ²)) در β = √(1 − 2ζ²) است. مثال: ζ = 0.05 ← DAF = 10.')
c('dyn','E26 4c','Three regions of the frequency response?',
  'β ≪ 1: stiffness-controlled, quasi-static, DAF ≈ 1. β ≈ 1: damping-controlled, resonance. β ≫ 1: inertia (mass)-controlled, DAF ≈ 1/β² → 0.',
  'سه ناحیه‌ی پاسخ فرکانسی؟',
  'β خیلی کوچک: کنترل با سختی، شبه‌استاتیک، DAF ≈ ۱. β ≈ ۱: کنترل با میرایی، تشدید. β خیلی بزرگ: کنترل با اینرسی (جرم)، DAF ≈ 1/β² ← صفر.')
c('dyn','E26 4c','When is a quasi-static analysis acceptable?',
  'When all load frequencies are well below the natural frequency (β < about 0.2–0.3). Then DAF ≈ 1, inertia and damping forces are negligible, and u ≈ F/k.',
  'تحلیل شبه‌استاتیک کی قابل قبول است؟',
  'وقتی همه‌ی فرکانس‌های بار خیلی کمتر از فرکانس طبیعی باشند (β کمتر از حدود ۰٫۲ تا ۰٫۳). آنگاه DAF ≈ ۱، نیروهای اینرسی و میرایی ناچیزند و u ≈ F/k.')
c('dyn','','Phase angle of the steady-state response?',
  'tan φ = 2ζβ/(1 − β²). φ ≈ 0 for β ≪ 1, φ = 90° at resonance, φ → 180° for β ≫ 1.',
  'زاویه‌ی فاز پاسخ ماندگار؟',
  'tan φ = 2ζβ/(1 − β²). برای β خیلی کوچک φ ≈ ۰، در تشدید ۹۰ درجه، و برای β خیلی بزرگ به ۱۸۰ درجه می‌رسد.')
c('dyn','','Steady-state response to F₀ sin ωt?',
  'u(t) = (F₀/k)·DAF·sin(ωt − φ): same frequency as the load, amplitude = static displacement × DAF, shifted by φ.',
  'پاسخ ماندگار به F₀ sin ωt؟',
  'u(t) = (F₀/k)·DAF·sin(ωt − φ): همان فرکانس بار، دامنه = جابه‌جایی استاتیکی × DAF، با اختلاف فاز φ.')
c('dyn','','Impulse response function and Duhamel integral?',
  'h(t) = (1/(mω_d))·e^(−ζωₙt)·sin ω_d t. Response to any load: u(t) = ∫₀ᵗ F(τ)·h(t − τ) dτ. h(t) and H(ω) are a Fourier transform pair.',
  'تابع پاسخ ضربه و انتگرال دوهامل؟',
  'h(t) = (1/(mω_d))·e^(−ζωₙt)·sin ω_d t. پاسخ به هر بار: u(t) = ∫₀ᵗ F(τ)·h(t − τ) dτ. h(t) و H(ω) جفت تبدیل فوریه‌اند.')
c('dyn','E26 4d','Mean response of a linear system to a load with a mean F̄?',
  'The mean passes through with the static gain: ū = H(0)·F̄ = F̄/k. Example: 200 kN / 1280 kN/m = 0.156 m.',
  'پاسخ میانگین سیستم خطی به باری با میانگین F̄؟',
  'میانگین با بهره‌ی استاتیکی منتقل می‌شود: ū = H(0)·F̄ = F̄/k. مثال: ۲۰۰ kN تقسیم بر ۱۲۸۰ kN/m = ۰٫۱۵۶ متر.')
c('dyn','E26 4c','A DOF has ωₙ inside the wave-load band and ζ = 0.05. What do you expect?',
  'Resonance: the response is genuinely dynamic and strongly amplified (DAF up to 1/(2ζ) = 10). A quasi-static analysis would be badly unconservative.',
  'یک DOF فرکانس طبیعی‌اش داخل باند بار موج است و ζ = 0.05. چه انتظاری داری؟',
  'تشدید: پاسخ واقعاً دینامیکی است و خیلی بزرگ می‌شود (DAF تا 1/(2ζ) = ۱۰). تحلیل شبه‌استاتیک به‌شدت دست پایین (ناامن) است.')

# ---------------- Stochastic processes ----------------
c('proc','E26 3a · E25 3a','What is a stochastic process?',
  'A random variable that is a function of time, X(t). Each recorded time series is one realization; all possible realizations together form the ensemble. Example: sea surface elevation.',
  'فرایند تصادفی چیست؟',
  'متغیر تصادفی‌ای که تابع زمان است، X(t). هر سری زمانی ثبت‌شده یک تحقق است و همه‌ی تحقق‌های ممکن با هم مجموعه (انسامبل) را می‌سازند. مثال: ارتفاع سطح دریا.')
c('proc','E26 3a','Strictly (strongly) stationary vs weakly stationary?',
  'Strict: all statistical properties (all joint distributions) are unchanged by a time shift. Weak: only the mean is constant and the autocorrelation depends only on the lag τ (so the variance is constant).',
  'ایستای اکید (قوی) در برابر ایستای ضعیف؟',
  'اکید: همه‌ی ویژگی‌های آماری (همه‌ی توزیع‌های توأم) با جابه‌جایی زمان تغییر نمی‌کنند. ضعیف: فقط میانگین ثابت است و خودهمبستگی فقط به تأخیر τ بستگی دارد (پس واریانس ثابت است).')
c('proc','E26 3a','What is an ergodic process?',
  'A stationary process whose time averages over one long realization equal the ensemble averages. So one long record is enough to estimate all its statistics.',
  'فرایند ارگودیک چیست؟',
  'فرایندی ایستا که میانگین زمانی یک تحقق طولانی‌اش با میانگین مجموعه برابر است. پس یک رکورد طولانی برای تخمین همه‌ی آمارهایش کافی است.')
c('proc','E26 3a','Order the sets: ergodic, stochastic, strictly stationary, weakly stationary.',
  'Stochastic ⊃ weakly stationary ⊃ strictly stationary ⊃ ergodic. (For a Gaussian process, weak and strict stationarity are the same.)',
  'این مجموعه‌ها را مرتب کن: ارگودیک، تصادفی، ایستای اکید، ایستای ضعیف.',
  'تصادفی ⊃ ایستای ضعیف ⊃ ایستای اکید ⊃ ارگودیک. (برای فرایند گاوسی، ایستایی ضعیف و اکید یکی‌اند.)')
c('proc','','Autocorrelation function and its properties?',
  'R(τ) = E[X(t)·X(t + τ)]. R(0) = E[X²] = σ² + μ²; R is even, R(−τ) = R(τ); |R(τ)| ≤ R(0). Autocovariance C(τ) = R(τ) − μ².',
  'تابع خودهمبستگی و ویژگی‌هایش؟',
  'R(τ) = E[X(t)·X(t + τ)]. R(0) = E[X²] = σ² + μ²؛ R زوج است، R(−τ) = R(τ)؛ |R(τ)| ≤ R(0). خودکوواریانس C(τ) = R(τ) − μ².')
c('proc','','How are the autocorrelation and the spectrum related?',
  'They are a Fourier transform pair (Wiener–Khinchin). The area under the spectrum is the variance: σ² = ∫₀^∞ S(ω) dω (one-sided spectrum).',
  'خودهمبستگی و طیف چه رابطه‌ای دارند؟',
  'جفت تبدیل فوریه‌اند (وینر–خینچین). مساحت زیر طیف برابر واریانس است: σ² = ∫₀^∞ S(ω) dω (طیف یک‌طرفه).')
c('proc','','Spectral moments?',
  'mₙ = ∫₀^∞ ωⁿ S(ω) dω. m₀ = σ² of the process, m₂ = σ² of its velocity, m₄ = σ² of its acceleration.',
  'گشتاورهای طیفی؟',
  'mₙ = ∫₀^∞ ωⁿ S(ω) dω. m₀ = واریانس فرایند، m₂ = واریانس سرعت آن، m₄ = واریانس شتاب آن.')
c('proc','E26 4e','Mean zero up-crossing period and up-crossing rate?',
  'T_z = 2π√(m₀/m₂); ν₀ = 1/T_z = (1/2π)√(m₂/m₀). Number of cycles in 3 hours: N = 10 800/T_z.',
  'دوره‌ی میانگین عبور صعودی از صفر و نرخ عبور؟',
  'T_z = 2π√(m₀/m₂)؛ ν₀ = 1/T_z = (1/2π)√(m₂/m₀). تعداد سیکل در ۳ ساعت: N = 10 800/T_z.')
c('proc','E26 3b','Significant wave height and peak period?',
  'Hₛ = 4√m₀ = 4σ (about the mean of the highest third of the waves). Tₚ = 2π/ωₚ, the period at the peak of the wave spectrum.',
  'ارتفاع موج شاخص و دوره‌ی قله؟',
  'Hₛ = 4√m₀ = 4σ (تقریباً میانگین یک‌سوم بلندترین موج‌ها). Tₚ = 2π/ωₚ، دوره در قله‌ی طیف موج.')
c('proc','E26 3d','Narrow-band vs broad-band process?',
  'Narrow-band: energy in a small frequency range; looks like a regular wave with slowly varying amplitude; one maximum per cycle; maxima are Rayleigh. Broad-band: energy spread over many frequencies; many local maxima, some below zero.',
  'فرایند باند باریک در برابر باند پهن؟',
  'باند باریک: انرژی در محدوده‌ی کوچکی از فرکانس؛ شبیه موج منظم با دامنه‌ی آهسته‌متغیر؛ در هر سیکل یک قله؛ قله‌ها رایلی‌اند. باند پهن: انرژی روی فرکانس‌های زیاد پخش است؛ قله‌های محلی زیاد، بعضی زیر صفر.')
c('proc','','Spectral bandwidth parameter?',
  'ε = √(1 − m₂²/(m₀m₄)). ε → 0: narrow-band (maxima Rayleigh). ε → 1: broad-band (maxima tend to Gaussian).',
  'پارامتر پهنای باند طیفی؟',
  'ε = √(1 − m₂²/(m₀m₄)). ε ← ۰: باند باریک (قله‌ها رایلی). ε ← ۱: باند پهن (قله‌ها به سمت گاوسی).')
c('proc','E26 3d','NARX model: does a narrow-band or a broad-band process need less history?',
  'Broad-band. A wide spectrum gives a narrow autocorrelation that dies out quickly (short memory), so only a few past values matter. A narrow-band process has a slowly decaying, oscillating R(τ): long memory, long history needed.',
  'مدل NARX: فرایند باند باریک تاریخچه‌ی کمتری لازم دارد یا باند پهن؟',
  'باند پهن. طیف پهن خودهمبستگی باریکی می‌دهد که سریع صفر می‌شود (حافظه‌ی کوتاه)، پس فقط چند مقدار گذشته مهم‌اند. باند باریک R(τ) نوسانی و آهسته‌میرا دارد: حافظه‌ی بلند، تاریخچه‌ی بلند لازم.')
c('proc','E26 4e','Response spectrum of a linear system?',
  'S_Y(ω) = |H(ω)|²·S_X(ω). Then σ_Y² = ∫ S_Y(ω) dω.',
  'طیف پاسخ یک سیستم خطی؟',
  'S_Y(ω) = |H(ω)|²·S_X(ω). سپس σ_Y² = ∫ S_Y(ω) dω.')
c('proc','E26 4e','Variance of an SDOF response to a flat (white-noise-like) load spectrum S₀?',
  'σ² ≈ S₀·π/(2kc) (one-sided S₀). Also m₂ ≈ S₀·π/(2mc), so T_z ≈ Tₙ. Valid when S is flat around ωₙ and ζ is small.',
  'واریانس پاسخ SDOF به طیف بار تخت (شبیه نویز سفید) S₀؟',
  'σ² ≈ S₀·π/(2kc) (طیف یک‌طرفه). همچنین m₂ ≈ S₀·π/(2mc)، پس T_z ≈ Tₙ. وقتی درست است که طیف حول ωₙ تخت و ζ کوچک باشد.')
c('proc','E26 4d','Variance of a load with a constant spectrum S₀ between ω₁ and ω₂?',
  'σ² = S₀·(ω₂ − ω₁), the area of the rectangle. Example: 31 250 × 0.08 = 2500 kN², σ = 50 kN.',
  'واریانس باری با طیف ثابت S₀ بین ω₁ و ω₂؟',
  'σ² = S₀·(ω₂ − ω₁)، مساحت مستطیل. مثال: ۳۱۲۵۰ × ۰٫۰۸ = ۲۵۰۰ kN² و σ = ۵۰ kN.')
c('proc','E26 4d','What comes out of a linear system with a Gaussian input?',
  'A Gaussian output. The mean is scaled by H(0) and the variance comes from the response spectrum. A linear function of a Gaussian variable is Gaussian.',
  'از سیستم خطی با ورودی گاوسی چه خارج می‌شود؟',
  'خروجی گاوسی. میانگین با H(0) ضرب می‌شود و واریانس از طیف پاسخ می‌آید. تابع خطی یک متغیر گاوسی، گاوسی است.')
c('proc','','White noise?',
  'A process with a constant spectrum over all frequencies. Its autocorrelation is a Dirac delta: no correlation between different times. It is an idealisation (infinite variance).',
  'نویز سفید؟',
  'فرایندی با طیف ثابت در همه‌ی فرکانس‌ها. خودهمبستگی آن تابع دلتای دیراک است: هیچ همبستگی بین زمان‌های مختلف. یک ایده‌آل‌سازی است (واریانس بی‌نهایت).')
c('proc','','Correlation between a stationary process and its derivative at the same time?',
  'Zero: E[X(t)·Ẋ(t)] = 0, because R′(0) = 0. For a Gaussian process X and Ẋ at the same time are therefore independent.',
  'همبستگی یک فرایند ایستا و مشتقش در یک لحظه؟',
  'صفر: E[X(t)·Ẋ(t)] = 0، چون R′(0) = 0. پس برای فرایند گاوسی X و Ẋ در یک لحظه مستقل‌اند.')
c('proc','','How do you estimate the spectrum from a measured record?',
  'Split the record into segments, take the FFT of each, average |X(f)|² (Welch method) and scale it so the area equals the variance. Longer records give smaller statistical error.',
  'طیف را از یک رکورد اندازه‌گیری چطور تخمین می‌زنی؟',
  'رکورد را به بخش‌هایی تقسیم کن، از هر کدام FFT بگیر، |X(f)|² را میانگین بگیر (روش ولچ) و مقیاس کن تا مساحت برابر واریانس شود. رکورد طولانی‌تر خطای آماری کمتری دارد.')

# ---------------- Probability ----------------
c('prob','','PDF and CDF: definitions and link?',
  'CDF: F(x) = P(X ≤ x), from 0 to 1, never decreasing. PDF: f(x) = dF/dx, area under it = 1. P(a < X ≤ b) = F(b) − F(a).',
  'PDF و CDF: تعریف و رابطه؟',
  'CDF: F(x) = P(X ≤ x)، بین ۰ و ۱ و هرگز نزولی نیست. PDF: f(x) = dF/dx و مساحت زیرش ۱ است. P(a < X ≤ b) = F(b) − F(a).')
c('prob','','Mean and variance of a random variable?',
  'μ = E[X] = ∫ x f(x) dx. σ² = Var[X] = E[(X − μ)²] = E[X²] − μ². Standard deviation σ = √Var.',
  'میانگین و واریانس متغیر تصادفی؟',
  'μ = E[X] = ∫ x f(x) dx. σ² = Var[X] = E[(X − μ)²] = E[X²] − μ². انحراف معیار σ = √Var.')
c('prob','E26 4d','Useful standard normal quantiles?',
  'z = 1.282 (90 %), 1.645 (95 %), 1.960 (97.5 %), 2.326 (99 %), 3.09 (99.9 %). x_p = μ + z_p·σ.',
  'چندک‌های پرکاربرد توزیع نرمال استاندارد؟',
  'z = 1.282 (۹۰٪)، 1.645 (۹۵٪)، 1.960 (۹۷٫۵٪)، 2.326 (۹۹٪)، 3.09 (۹۹٫۹٪). x_p = μ + z_p·σ.')
c('prob','E26 4d','Linear transformation of a Gaussian variable?',
  'If X ~ N(μ, σ²) then Y = aX + b ~ N(aμ + b, a²σ²). Example: u = F/k gives N(F̄/k, (σ_F/k)²).',
  'تبدیل خطی یک متغیر گاوسی؟',
  'اگر X ~ N(μ, σ²) آنگاه Y = aX + b ~ N(aμ + b, a²σ²). مثال: u = F/k توزیع N(F̄/k, (σ_F/k)²) دارد.')
c('prob','E26 3b','Rayleigh distribution: CDF, exceedance and when it is used?',
  'F(x) = 1 − exp(−x²/(2σ²)), P(X > x) = exp(−x²/(2σ²)). Used for the maxima (crests, amplitudes) of a zero-mean narrow-band Gaussian process with standard deviation σ. Mode = σ, mean = σ√(π/2).',
  'توزیع رایلی: CDF، احتمال تجاوز و کاربرد؟',
  'F(x) = 1 − exp(−x²/(2σ²))، P(X > x) = exp(−x²/(2σ²)). برای قله‌ها (دامنه‌ها) ی فرایند گاوسی باند باریک با میانگین صفر و انحراف معیار σ. مد = σ، میانگین = σ√(π/2).')
c('prob','E26 3b','Crest height with exceedance probability p (Rayleigh)?',
  'c = σ√(−2 ln p). Example: Hₛ = 12 m → σ = 3 m, p = 1 % → c = 3 × 3.035 = 9.10 m.',
  'ارتفاع قله با احتمال تجاوز p (رایلی)؟',
  'c = σ√(−2 ln p). مثال: Hₛ = 12 m ← σ = 3 m، p = ۱٪ ← c = 3 × 3.035 = ۹٫۱۰ متر.')
c('prob','','Weibull distribution?',
  'F(x) = 1 − exp(−((x − γ)/α)^β): scale α, shape β, location γ (2-parameter if γ = 0). Rayleigh is Weibull with β = 2. Often used for Hₛ in long-term statistics.',
  'توزیع وایبول؟',
  'F(x) = 1 − exp(−((x − γ)/α)^β): مقیاس α، شکل β، مکان γ (اگر γ = 0 دوپارامتری است). رایلی همان وایبول با β = 2 است. معمولاً برای Hₛ در آمار بلندمدت.')
c('prob','E26 5b · E25 5b','Gumbel distribution: CDF, mean and standard deviation?',
  'F(y) = exp(−exp(−(y − α)/β)). Mean = α + 0.5772β, std = πβ/√6. Mode = α. It models maxima.',
  'توزیع گامبل: CDF، میانگین و انحراف معیار؟',
  'F(y) = exp(−exp(−(y − α)/β)). میانگین = α + 0.5772β، انحراف معیار = πβ/√6، مد = α. برای مدل کردن بیشینه‌ها.')
c('prob','E26 3c · E25 5c','Aleatory vs epistemic uncertainty?',
  'Aleatory: natural, inherent randomness (waves, wind); more data does not reduce it. Epistemic: lack of knowledge (limited data, model errors); more data or better models reduce it.',
  'عدم قطعیت ذاتی (aleatory) در برابر معرفتی (epistemic)؟',
  'ذاتی: تصادفی بودن طبیعی (موج، باد)؛ داده‌ی بیشتر کمش نمی‌کند. معرفتی: کمبود دانش (داده‌ی محدود، خطای مدل)؛ با داده‌ی بیشتر یا مدل بهتر کم می‌شود.')
c('prob','E26 3c','For a Gaussian X, which part is aleatory and which epistemic?',
  'The spread of X around its mean (described by σ) is aleatory. The uncertainty in the estimated values of μ and σ (from a limited sample) is epistemic.',
  'برای X گاوسی، کدام بخش ذاتی و کدام معرفتی است؟',
  'پراکندگی X حول میانگین (که با σ توصیف می‌شود) ذاتی است. عدم قطعیت در مقدار تخمینی μ و σ (از نمونه‌ی محدود) معرفتی است.')
c('prob','','Law of total probability (continuous form)?',
  'P(A) = ∫ P(A | X = x)·f_X(x) dx. It is the basis of the long-term integral: conditional short-term distribution × probability of each sea state.',
  'قانون احتمال کل (حالت پیوسته)؟',
  'P(A) = ∫ P(A | X = x)·f_X(x) dx. پایه‌ی انتگرال بلندمدت است: توزیع شرطی کوتاه‌مدت × احتمال هر حالت دریا.')
c('prob','','Joint, marginal and conditional PDFs?',
  'Marginal: f_X(x) = ∫ f_XY(x, y) dy. Conditional: f_Y|X(y | x) = f_XY(x, y)/f_X(x). Independent if f_XY = f_X·f_Y.',
  'PDF توأم، حاشیه‌ای و شرطی؟',
  'حاشیه‌ای: f_X(x) = ∫ f_XY(x, y) dy. شرطی: f_Y|X(y | x) = f_XY(x, y)/f_X(x). مستقل‌اند اگر f_XY = f_X·f_Y.')
c('prob','','Covariance and correlation coefficient?',
  'Cov(X, Y) = E[(X − μ_X)(Y − μ_Y)]; ρ = Cov/(σ_X σ_Y), between −1 and 1. Independent → ρ = 0 (but ρ = 0 does not always mean independent, except for Gaussians).',
  'کوواریانس و ضریب همبستگی؟',
  'Cov(X, Y) = E[(X − μ_X)(Y − μ_Y)]؛ ρ = Cov/(σ_X σ_Y)، بین −۱ و ۱. مستقل ← ρ = 0 (ولی ρ = 0 همیشه به معنی استقلال نیست، جز برای گاوسی).')
c('prob','','Variance of a sum of random variables?',
  'Var(X + Y) = Var X + Var Y + 2Cov(X, Y). For independent variables the variances simply add.',
  'واریانس جمع متغیرهای تصادفی؟',
  'Var(X + Y) = Var X + Var Y + 2Cov(X, Y). برای متغیرهای مستقل واریانس‌ها ساده جمع می‌شوند.')
c('prob','','Method of moments vs maximum likelihood?',
  'Method of moments: set the model mean, variance, … equal to the sample ones and solve for the parameters. Maximum likelihood: choose the parameters that make the observed data most probable (maximise ∏ f(xᵢ)).',
  'روش گشتاورها در برابر بیشینه‌ی درست‌نمایی؟',
  'روش گشتاورها: میانگین، واریانس و ... مدل را با نمونه برابر بگذار و پارامترها را حل کن. بیشینه‌ی درست‌نمایی: پارامترهایی را انتخاب کن که داده‌ی مشاهده‌شده را محتمل‌ترین کنند (بیشینه کردن ∏ f(xᵢ)).')
c('prob','','Central limit theorem?',
  'The sum of many independent random contributions tends to a Gaussian distribution, whatever their own distributions. That is why sea surface elevation is close to Gaussian.',
  'قضیه‌ی حد مرکزی؟',
  'جمع تعداد زیادی سهم تصادفی مستقل به توزیع گاوسی میل می‌کند، هر توزیعی که خودشان داشته باشند. به همین دلیل ارتفاع سطح دریا تقریباً گاوسی است.')
c('prob','','Lognormal distribution?',
  'X is lognormal if ln X is Gaussian. Only positive values, skewed to the right. Used for quantities like Hₛ or material strength.',
  'توزیع لگ‌نرمال؟',
  'X لگ‌نرمال است اگر ln X گاوسی باشد. فقط مقدار مثبت، چولگی به راست. برای کمیت‌هایی مثل Hₛ یا مقاومت مصالح.')
c('prob','','Exceedance probability and quantile?',
  'Exceedance: P(X > x) = 1 − F(x). The p-quantile x_p solves F(x_p) = p. Example: the 90 % value has 10 % probability of being exceeded.',
  'احتمال تجاوز و چندک؟',
  'تجاوز: P(X > x) = 1 − F(x). چندک p یعنی x_p که F(x_p) = p. مثال: مقدار ۹۰٪ با احتمال ۱۰٪ رد می‌شود.')

# ---------------- Extreme values ----------------
c('ext','E26 5a · E25 5a','Distribution of the largest of N independent maxima?',
  'F_max(y) = [F(y)]^N: the maximum is below y only if every one of the N values is below y.',
  'توزیع بزرگ‌ترین از N بیشینه‌ی مستقل؟',
  'F_max(y) = [F(y)]^N: بیشینه فقط وقتی کمتر از y است که هر N مقدار کمتر از y باشند.')
c('ext','E26 5a','Three assumptions behind F₃ₕ(c) = [1 − exp(−c²/(2σ²))]^N?',
  '1) Stationary sea state in the 3 hours (σ and N constant). 2) Zero-mean narrow-band Gaussian response, so maxima are Rayleigh. 3) The maxima are independent and identically distributed.',
  'سه فرض پشت F₃ₕ(c) = [1 − exp(−c²/(2σ²))]^N؟',
  '۱) حالت دریا در ۳ ساعت ایستاست (σ و N ثابت). ۲) پاسخ گاوسی باند باریک با میانگین صفر، پس قله‌ها رایلی‌اند. ۳) قله‌ها مستقل و هم‌توزیع‌اند.')
c('ext','E26 4e','Most probable 3-hour maximum of a narrow-band process?',
  'y_mp ≈ σ√(2 ln N). Example: σ = 2.25, N = 1253 → about 8.5.',
  'محتمل‌ترین بیشینه‌ی ۳ ساعته‌ی فرایند باند باریک؟',
  'y_mp ≈ σ√(2 ln N). مثال: σ = 2.25 و N = 1253 ← حدود ۸٫۵.')
c('ext','E26 4e','The p-quantile of the 3-hour maximum (Rayleigh maxima)?',
  'y_p = σ√(−2 ln(1 − p^(1/N))). Example: σ = 0.175 m, N = 1375, p = 0.9 → 0.76 m.',
  'چندک p بیشینه‌ی ۳ ساعته (قله‌های رایلی)؟',
  'y_p = σ√(−2 ln(1 − p^(1/N))). مثال: σ = 0.175 m، N = 1375، p = 0.9 ← ۰٫۷۶ متر.')
c('ext','E26 5b · E25 5b','How does Gumbel probability paper work?',
  '−ln(−ln F) = (y − α)/β, a straight line. Sort the n maxima, give the i-th F = i/(n + 1), plot −ln(−ln F) against y. Straight points → Gumbel fits; slope 1/β, the line crosses 0 at y = α.',
  'کاغذ احتمال گامبل چطور کار می‌کند؟',
  '−ln(−ln F) = (y − α)/β یک خط راست است. n بیشینه را مرتب کن، به i‌امی F = i/(n + 1) بده و −ln(−ln F) را بر حسب y رسم کن. اگر نقطه‌ها روی خط باشند گامبل مناسب است؛ شیب 1/β و خط در y = α از صفر رد می‌شود.')
c('ext','E26 5b','Why do we use a probability paper?',
  'To check visually whether the model fits the data (also in the tail), to estimate the parameters from the line, and to extrapolate to rare (high) values.',
  'چرا از کاغذ احتمال استفاده می‌کنیم؟',
  'برای اینکه با چشم ببینیم مدل با داده جور است (در دنباله هم)، پارامترها را از خط تخمین بزنیم و به مقدارهای نادر (بزرگ) برون‌یابی کنیم.')
c('ext','','Value with non-exceedance probability p from a Gumbel fit?',
  'y_p = α − β·ln(−ln p). Example: p = 0.9 → y = α + 2.25β.',
  'مقدار با احتمال عدم تجاوز p از برازش گامبل؟',
  'y_p = α − β·ln(−ln p). مثال: p = 0.9 ← y = α + 2.25β.')
c('ext','E26 5d · E25 5d','How many 3-hour periods are in one year, and what is the 50-year exceedance probability per 3 hours?',
  '365 × 24/3 = 2920 per year. q = 1/(50 × 2920) = 6.85 × 10⁻⁶ per 3-hour period.',
  'در یک سال چند دوره‌ی ۳ ساعته هست و احتمال تجاوز ۵۰ ساله در هر ۳ ساعت چقدر است؟',
  '۳۶۵ × ۲۴/۳ = ۲۹۲۰ در سال. q = 1/(50 × 2920) = 6.85 × 10⁻⁶ در هر دوره‌ی ۳ ساعته.')
c('ext','E26 5c · E25 5d','The long-term integral and its terms?',
  'F_long(y) = ∫∫∫ F_short(y | h, t, u)·f(h, t, u) dh dt du. f = joint long-term PDF of the sea states; F_short = conditional CDF of the 3-hour maximum in one sea state; F_long = CDF of the 3-hour maximum in a random 3-hour period.',
  'انتگرال بلندمدت و جمله‌هایش؟',
  'F_long(y) = ∫∫∫ F_short(y | h, t, u)·f(h, t, u) dh dt du. f = PDF توأم بلندمدت حالت‌های دریا؛ F_short = CDF شرطی بیشینه‌ی ۳ ساعته در یک حالت دریا؛ F_long = CDF بیشینه‌ی ۳ ساعته در یک دوره‌ی ۳ ساعته‌ی تصادفی.')
c('ext','E26 5c','Which term of the long-term integral is replaced by a fitted Gumbel?',
  'The conditional short-term CDF F(y | Hₛ, Tₚ, U_w): for each sea state, a Gumbel is fitted to the simulated 3-hour maxima.',
  'کدام جمله‌ی انتگرال بلندمدت با گامبل برازش‌شده جایگزین می‌شود؟',
  'CDF شرطی کوتاه‌مدت F(y | Hₛ, Tₚ, U_w): برای هر حالت دریا یک گامبل به بیشینه‌های ۳ ساعته‌ی شبیه‌سازی‌شده برازش می‌شود.')
c('ext','E26 5c','How many simulations for 9 Hₛ × 24 Tₚ × 10 U_w bins with 50 seeds each?',
  '9 × 24 × 10 × 50 = 108 000 three-hour simulations.',
  'برای ۹ مقدار Hₛ × ۲۴ مقدار Tₚ × ۱۰ مقدار U_w با ۵۰ seed، چند شبیه‌سازی؟',
  '۹ × ۲۴ × ۱۰ × ۵۰ = ۱۰۸٬۰۰۰ شبیه‌سازی ۳ ساعته.')
c('ext','E26 5d','How do you find the 50-year 3-hour maximum?',
  'Compute the long-term CDF as a sum over all sea-state cells (Gumbel × probability of the cell), then solve F_long(y₅₀) = 1 − 1/(50 × 2920) numerically.',
  'بیشینه‌ی ۳ ساعته‌ی ۵۰ ساله را چطور پیدا می‌کنی؟',
  'CDF بلندمدت را به صورت جمع روی همه‌ی خانه‌های حالت دریا حساب کن (گامبل × احتمال خانه)، بعد F_long(y₅₀) = 1 − 1/(50 × 2920) را عددی حل کن.')
c('ext','','Why do we run many seeds for each sea state?',
  'One 3-hour simulation gives only one sample of the maximum, which is random. Many seeds (random phases) give a sample of maxima to fit a distribution and reduce statistical uncertainty.',
  'چرا برای هر حالت دریا seed زیادی اجرا می‌کنیم؟',
  'یک شبیه‌سازی ۳ ساعته فقط یک نمونه از بیشینه می‌دهد که تصادفی است. seed زیاد (فازهای تصادفی) نمونه‌ای از بیشینه‌ها می‌دهد تا توزیع برازش شود و عدم قطعیت آماری کم شود.')
c('ext','','Short-term vs long-term analysis?',
  'Short-term: statistics inside one stationary sea state (for example 3 hours, fixed Hₛ, Tₚ). Long-term: combines all sea states with their probabilities over years, to get values such as the 50- or 100-year response.',
  'تحلیل کوتاه‌مدت در برابر بلندمدت؟',
  'کوتاه‌مدت: آمار داخل یک حالت دریای ایستا (مثلاً ۳ ساعت با Hₛ و Tₚ ثابت). بلندمدت: همه‌ی حالت‌های دریا را با احتمالشان در طول سال‌ها ترکیب می‌کند تا مقدارهایی مثل پاسخ ۵۰ یا ۱۰۰ ساله به دست آید.')
c('ext','','Environmental contour method?',
  'A cheaper alternative to the full long-term analysis: draw the contour of (Hₛ, Tₚ) with the target return period, find the worst sea state on it, and use a high percentile (for example 90 %) of its short-term maximum.',
  'روش کانتور محیطی؟',
  'جایگزین ارزان‌تر تحلیل کامل بلندمدت: کانتور (Hₛ, Tₚ) با دوره‌ی بازگشت هدف را رسم کن، بدترین حالت دریا روی آن را پیدا کن و یک چندک بالا (مثلاً ۹۰٪) از بیشینه‌ی کوتاه‌مدت آن را بگیر.')
c('ext','','Return period and probability in a lifetime?',
  'A T-year value has annual exceedance probability 1/T. In a lifetime of n years: P(exceeded at least once) = 1 − (1 − 1/T)ⁿ. 100-year value in 25 years → about 22 %.',
  'دوره‌ی بازگشت و احتمال در طول عمر؟',
  'مقدار T ساله احتمال تجاوز سالانه‌ی 1/T دارد. در عمر n ساله: احتمال حداقل یک بار تجاوز = 1 − (1 − 1/T)ⁿ. مقدار ۱۰۰ ساله در ۲۵ سال ← حدود ۲۲٪.')

# ---------------- Regression and models ----------------
c('reg','E25 P4','Linear regression by least squares?',
  'Fit y = a + bx by minimising the sum of squared residuals Σ(yᵢ − a − bxᵢ)². Matrix form: β = (XᵀX)⁻¹Xᵀy.',
  'رگرسیون خطی با کمترین مربعات؟',
  'y = a + bx را با کمینه کردن مجموع مربع باقی‌مانده‌ها Σ(yᵢ − a − bxᵢ)² برازش کن. فرم ماتریسی: β = (XᵀX)⁻¹Xᵀy.')
c('reg','E25 P4','Coefficient of determination R²?',
  'R² = 1 − SS_res/SS_tot: the share of the variance of y explained by the model. 1 = perfect fit, 0 = no better than the mean.',
  'ضریب تعیین R²؟',
  'R² = 1 − SS_res/SS_tot: سهم واریانس y که مدل توضیح می‌دهد. ۱ = برازش کامل، ۰ = بهتر از میانگین نیست.')
c('reg','E26 3d','What is a NARX model?',
  'Nonlinear AutoRegressive model with eXogenous input: the next output is a (nonlinear) function of past outputs and present and past inputs, yₙ = f(yₙ₋₁, …, yₙ₋ₖ, xₙ, …, xₙ₋ₖ).',
  'مدل NARX چیست؟',
  'مدل خودبازگشتی غیرخطی با ورودی خارجی: خروجی بعدی تابعی (غیرخطی) از خروجی‌های گذشته و ورودی‌های فعلی و گذشته است، yₙ = f(yₙ₋₁, …, yₙ₋ₖ, xₙ, …, xₙ₋ₖ).')
c('reg','','Overfitting and how to detect it?',
  'The model follows the noise of the training data and predicts new data badly. Detect it by testing on data not used for fitting (validation/test set).',
  'بیش‌برازش و تشخیص آن؟',
  'مدل نویز داده‌ی آموزش را دنبال می‌کند و روی داده‌ی جدید بد پیش‌بینی می‌کند. با آزمون روی داده‌ای که در برازش استفاده نشده (مجموعه‌ی اعتبارسنجی/آزمون) تشخیص داده می‌شود.')
c('reg','','What should the residuals of a good regression look like?',
  'Random around zero with constant spread, no trend or pattern, roughly Gaussian and not correlated with each other.',
  'باقی‌مانده‌های یک رگرسیون خوب باید چه شکلی باشند؟',
  'تصادفی حول صفر با پراکندگی ثابت، بدون روند یا الگو، تقریباً گاوسی و بدون همبستگی با هم.')
c('reg','','Why do we use surrogate (meta) models like regression or NARX?',
  'Full time-domain simulations are slow. A surrogate trained on a few simulations predicts the response quickly for many sea states or long time series.',
  'چرا از مدل جانشین (متامدل) مثل رگرسیون یا NARX استفاده می‌کنیم؟',
  'شبیه‌سازی کامل در حوزه‌ی زمان کند است. مدل جانشینی که با چند شبیه‌سازی آموزش دیده، پاسخ را برای حالت‌های دریای زیاد یا سری‌های زمانی طولانی سریع پیش‌بینی می‌کند.')

# مقياس الأنظمة على سلم بارك-إكس — BAREC-X and the 2026 corpus: a system benchmark by readability level

![لقطة من البرنامج / Screenshot](screenshots/en-overview.png)

**أسئلة يجيبها:** أي نظام أقرب للحكم البشري؟ وأين يخطئ الجميع؟
**Questions it answers:** Which system comes closest to human judgement, and where do all of them miss?

## العربية

هذا المشروع تطبيق تحليلي يعمل بلا إنترنت، يقيس **دقة ثلاثة أنظمة** في شرح صعوبة الجملة العربية على **سلم بارك ذي التسعة عشر مستوى**، ثم يقارن المجموعتين النصيتين اللتين تأتي منهما البيانات.

**المجموعتان (من Hugging Face، مستودع CAMeL-Lab، رخصة CC BY-SA 4.0 كما نشرها المصدر):**
- `CAMeL-Lab/BAREC-X` — 1793 جملة، كل جملة بمستوى (1-19) وأسباب لغوية من ستة أبعاد، مع مخرجات GPT-5.5 وGemini-3-Flash ونظام قاعدي بلا تدريب، ومخزون 148 كودًا.
- `CAMeL-Lab/BAREC-Shared-Task-2026-doc` — 1922 مستندًا موسومًا بمستوى على السلم نفسه، موزعة على تدريب (1518) وتحقق (194) واختبار (210).

**الزاوية:** المستوى معطى، والسؤال كيف تتغير دقة الأنظمة عليه. سجل المستويات نفسه — توزيعها، وطول الجملة مقابل المستوى، وصعوبة المجالات وفئات القراءة — محلَّل في المشروع الشقيق «مدونة بارك العربية — BAREC Arabic readability corpus» داخل مجلد البيانات المفتوحة، وهذا المشروع لا يعيده.

**المحتوى:**
- `index.html` — التطبيق كاملًا في ملف واحد: بيانات وتحليلات مدمجة، عربي + إنجليزي مع لغة افتراضية محفوظة، RTL كامل، أشكال SVG مكتوبة يدويًا، صفر مكتبات خارجية وصفر اتصال شبكي وقت التشغيل.
- الشاشات السبع: نظرة عامة، السلاسل، المقارنة، المحاكاة، 117 تحليلًا مرقّمًا في ثمانية أقسام، المصادر، الطريقة.
- أربع محاكاكات: الطول↔المستوى (بارك-إكس)، الطول↔المستوى (المدونة)، زمن القراءة وميزانية الدقائق، خلط فئات القراءة. كل محاكاة تطبع صيغتها بأرقامها، وتوسم كل ناتج «مقاس» أو «متوقع»، وتحسب الاتجاه العكسي من هدف.
- كل شاشة وجدول وشكل وأداة وتحليل يحمل شرحًا مبسّطًا مطويًا (ما يقيسه، مثال من الحياة، من أين تأتي الأرقام، لماذا يهم) بالعربية والإنجليزية.
- `screenshots/` — 14 صورة حقيقية لكل شاشة في اللغتين.
- `<project>-source.zip` — الملفات الخام كما نُزّلت، سكربتات البناء، `fetch.sh` بالروابط الدقيقة، وسكربت التحقق المستقل.

**التحقق:** سكربت مستقل لا يشارك التطبيق أي سطر برمجي يعيد حساب 485 رقمًا من الملفات الخام، ويقارن الـ120 رقمًا المطبوعة في الصفحة عبر Chrome بلا واجهة: 120/120 مطابقة. اختبار ذاتي يمر على كل شاشة وأداة وتحليل بالعربية والإنجليزية: صفر أخطاء جافاسكربت.

**مشكلات بيانات موثقة (لم نصحح شيئًا بصمت):** حقل `Word_Count` لا يُعاد إنتاجه من النص في 85.12% من المستندات (وسيط النسبة 1.166)؛ عمود `num_sentences` الموصوف في بطاقة بارك-إكس غير موجود في `labels.parquet`؛ 8 أكواد تحمل مستوى يخالف مستوى جملتها؛ 12 جملة موسومة بلا أي سبب؛ 45 كودًا من 148 غير مستخدم؛ خمسة مستويات (1، 2، 4، 5، 6) غائبة تمامًا من المدونة؛ النسب الفعلية 78.98/10.09/10.93 بدل 80/10/10 المعلنة؛ 65 صفًا مكررًا في بارك-إكس؛ 9 مصادر محصورة في تقسيم واحد؛ المؤلف غير متاح في 80.07% من المستندات؛ 1620 جملة من بارك-إكس (1555 نصًا فريدًا) موجودة حرفيًا داخل مستندات المدونة.

**ما لم نتحقق منه:** قاعدة اشتقاق مستوى المستند من أصعب جملة (متوافقة مع البيانات: صفر مستند تحت أصعب جملة مشروحة، لكن غير مثبتة)؛ نسبة اتفاق المُعلِّمين 93.3% المذكورة في الورقة؛ توزيع مستويات بارك الكامل.

**التشغيل:** افتح `index.html` في أي متصفح حديث. لا يحتاج سيرفرًا ولا إنترنت.

## English

An offline analysis app that measures how accurately three systems explain the difficulty of Arabic sentences on the 19-level BAREC ladder, then compares the two text sets the data comes from.

**The two sets** (Hugging Face, CAMeL-Lab, licence CC BY-SA 4.0 as published): `BAREC-X` (1,793 sentences, each with a level 1-19 and reasons across six dimensions, plus outputs from GPT-5.5, Gemini-3-Flash and a training-free rule system, and a 148-code inventory) and `BAREC-Shared-Task-2026-doc` (1,922 labelled documents: 1,518 train, 194 validation, 210 test).

**The angle:** the level is given; the question is how system accuracy moves with it. The level census itself (distribution, sentence length against level, domain and reader-group difficulty) lives in the sibling project "مدونة بارك العربية — BAREC Arabic readability corpus" in the same open-data folder and is not repeated here.

**Contents:** `index.html` is the whole app in one file (embedded data and analyses, Arabic + English with a saved default language, full RTL, hand-written SVG charts, no libraries, zero network calls at runtime); seven screens (overview, series, comparison, simulation, 117 numbered analyses in eight sections, sources, method); four simulations that print their formulas, tag every output measured or projected and compute a reverse direction from a target; a collapsed plain explanation on every screen, chart, table, control and analysis in both languages; `screenshots/` with 14 real screenshots (every screen, both languages); a source zip with the raw files, build scripts, `fetch.sh` and the independent verifier.

**Verification:** a separate script sharing no code with the app recomputes 485 figures from the raw files and compares the 120 printed ones in headless Chrome: 120/120 match. A self-test visits every screen, control and analysis in both languages: zero JavaScript errors.

**Documented data problems (nothing silently corrected):** `Word_Count` cannot be reproduced from the text in 85.12% of documents (median ratio 1.166); the `num_sentences` column documented for BAREC-X is absent from `labels.parquet`; 8 codes carry a level that differs from their sentence; 12 labelled sentences carry no reason; 45 of 148 codes are never used; five levels (1, 2, 4, 5, 6) are entirely absent from the corpus; actual split ratios are 78.98/10.09/10.93 rather than the declared 80/10/10; 65 repeated rows in BAREC-X; 9 sources confined to a single split; author unavailable in 80.07% of documents; 1,620 BAREC-X rows (1,555 distinct texts) appear verbatim inside corpus documents.

**Not verified:** the rule deriving a document level from its hardest sentence (consistent with the data — no document sits below its hardest explained sentence — but unproven); the 93.3% annotator agreement reported in the paper; the level mix of full BAREC.

**Run:** open `index.html` in any modern browser. No server, no internet.

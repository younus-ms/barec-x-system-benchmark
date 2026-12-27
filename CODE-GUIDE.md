# دليل الكود — Code guide

## العربية

### خريطة الملفات

| الملف | الدور |
|---|---|
| `index.html` | التطبيق كاملًا: HTML + CSS + JavaScript + البيانات + التحليلات مدمجة. لا يحتاج شيئًا آخر. |
| `<project>-source.zip` | `raw/` (الملفات الخام كما نُزّلت)، `build/` (سكربتات البناء)، `fetch.sh`، `verify.py`، `verify_report.json`، `selftest.json` |
| `screenshots/` | 14 صورة: كل شاشة بالعربية والإنجليزية |
| `README.md` / `LOG.md` / `CODE-GUIDE.md` | التوثيق |

### خط البناء

1. **`build/fetch.sh`** ينزّل الملفات العشرة من Hugging Face بالروابط الدقيقة إلى `raw/` ويطبع بصمات SHA-256.
2. **`build/compute.py`** يقرأ `raw/` بـ`pyarrow` ويحسب كل رقم: توزيعات، متوسطات، وسائط، نسب، ارتباط سبيرمان، انحدار المربعات الصغرى، جاكارد، مسافة جنسن-شانون، كاي مربع، مؤشر هرشمان، ودرجات الأنظمة لكل مستوى وكتلة وعدد أسباب. يكتب `stats.json` و`rows.json` (جداول الصفوف التي تعرضها الشاشات) ويطبع ملخصًا.
3. **`build/an.py` + `a1.py`…`a7.py`** يبنون التحليلات المرقّمة من `stats.json`. كل تحليل: عنوان بالعربية والإنجليزية، أرقام بمفاتيح، صيغة بالأرقام الحقيقية، افتراض، استنتاج. `an.py` يوفّر `A()` و`f()` و`pc()`.
4. **`build/build.py`** يتحقق من التحليلات (معرّفات فريدة، حقول غير فارغة، أرقام في كل صيغة) ثم يجمّع `index.html` من `t_head.html` + `t_body.html` + سكربت البيانات + `t_js1..6.html`.
5. **`build/verify.py`** سكربت مستقل تمامًا: يعيد قراءة `raw/` بكوده الخاص، يحسب 485 رقمًا، يشغّل Chrome بلا واجهة على `index.html?verify=1`، ويقارن الـ120 رقمًا المطبوعة. يكتب `verify_report.json`.

### الواجهة (JavaScript)

- `t_js1.html`: الحالة (`state`)، اللغة المحفوظة في `localStorage`، `L(ar,en)`، منسّقات الأرقام، مولّدات SVG اليدوية (`barV`, `barsGrouped`, `lineChart`, `scatter`, `hbar`, `heat`)، وبناء صناديق الشرح المطوية.
- `t_js2.html`: الترويسة والتبويبات، شاشة النظرة العامة، شاشة السلاسل (9 أشكال) مع جداول القيم.
- `t_js3.html`: شاشة المقارنة: الأنظمة الثلاثة، الدقة حسب البُعد، جدول البُعد المضاف/المحذوف، ثم المجموعتان والتداخل.
- `t_js4.html`: المحاكاكات الأربع؛ كل واحدة دالة تحسب وتطبع الصيغة وتوسم الناتج.
- `t_js5.html`: التحليلات المرقّمة (تصفية + بحث + فتح الشروح)، المصادر، الطريقة.
- `t_js6.html`: تبديل اللغة وحفظها، و`runSelfTest()` الذي يمر على كل شاشة وزر وقائمة وتحليل باللغتين ويسجل الأخطاء في `#selftest-out`.

### نقاط تصميم

- **البيانات مدمجة**: `var DATA = {...}` و`var ANALYSES = [...]` داخل `index.html`. لا `fetch` ولا `XMLHttpRequest` ولا سكربت خارجي.
- **كل رقم مطبوع يحمل مفتاحه**: `<span data-fig="bench.per_level.9.gpt.exact" data-v="88.52">`. هذا ما يجعل التحقق الآلي ممكنًا بلا قراءة شاشة.
- **`?verify=1`** يرسم كل الشاشات دفعة واحدة كي يجدها سكربت التحقق؛ **`?selftest=1`** يشغّل الاختبار الذاتي؛ **`?lang=en&screen=sim`** يفتح شاشة بلغة محددة للقطات.
- **الاتجاه**: `unicode-bidi:plaintext` + `dir="auto"` للصيغ المختلطة، و`dir="ltr"` للصيغ الرياضية الخالصة.

## English

### File map

| File | Role |
|---|---|
| `index.html` | The whole app: HTML, CSS, JavaScript, data and analyses embedded. Needs nothing else. |
| `<project>-source.zip` | `raw/` (files exactly as downloaded), `build/` (build scripts), `fetch.sh`, `verify.py`, `verify_report.json`, `selftest.json` |
| `screenshots/` | 14 images: every screen in Arabic and English |
| `README.md` / `LOG.md` / `CODE-GUIDE.md` | Documentation |

### Pipeline

1. **`build/fetch.sh`** downloads the ten files from Hugging Face with exact URLs into `raw/` and prints SHA-256 hashes.
2. **`build/compute.py`** reads `raw/` with `pyarrow` and computes every figure: distributions, means, medians, shares, Spearman, least-squares fits, Jaccard, Jensen-Shannon, chi-square, Herfindahl, and per-level, per-band and per-reason-count system scores. It writes `stats.json` and `rows.json` and prints a digest.
3. **`build/an.py` + `a1.py`…`a7.py`** build the numbered analyses from `stats.json`. Each has a bilingual title, keyed figures, a formula with real numbers, an assumption and a conclusion.
4. **`build/build.py`** validates the analyses (unique ids, no empty fields, numbers in every formula) and assembles `index.html` from the templates.
5. **`build/verify.py`** is fully independent: it re-reads `raw/` with its own code, recomputes 485 figures, runs headless Chrome on `index.html?verify=1`, and compares the 120 printed figures.

### Design notes

- **Embedded data**: `var DATA` and `var ANALYSES` live inside `index.html`. No `fetch`, no `XMLHttpRequest`, no external script.
- **Every printed figure carries its key**: `data-fig` plus `data-v`, which is what makes automated verification possible without reading the screen.
- **`?verify=1`** renders all screens at once so the verifier can find them; **`?selftest=1`** runs the self-test; **`?lang=en&screen=sim`** opens a screen in a given language for screenshots.
- **Direction**: `unicode-bidi:plaintext` with `dir="auto"` for mixed formulas and `dir="ltr"` for pure math.

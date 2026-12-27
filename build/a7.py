from an import A, S, X, D, C, f, pc
SRC = D['sources']

A('A109', 'quality', 'حقل عدد الكلمات لا يُعاد إنتاجه', "The word-count field cannot be reproduced",
  [('d.wc_mismatch_n', 'مستندات مختلفة', 'documents that differ', f(D['wc_mismatch_n'])), ('d.wc_mismatch_share', 'النصيب (%)', 'share (%)', f(D['wc_mismatch_share'])), ('d.wc_ratio_median', 'وسيط النسبة', 'median ratio', f(D['wc_ratio_median']))],
  f"{f(D['wc_mismatch_n'])} ÷ {f(D['n'])} × 100 = {100 * D['wc_mismatch_n'] / D['n']:,.2f}% من المستندات يختلف فيها حقل Word_Count عن عدّ النص.",
  f"{f(D['wc_mismatch_n'])} ÷ {f(D['n'])} × 100 = {100 * D['wc_mismatch_n'] / D['n']:,.2f}% of documents have a Word_Count that differs from counting the text.",
  'أن العدّ المباشر يفصل على المسافات فقط؛ المصدر قد يستخدم مُقطِّعًا مختلفًا يعد علامات الترقيم أو يفصل الضمائر.',
  'That the direct count splits on whitespace only; the source may use a different tokeniser that counts punctuation or splits clitics.',
  f"في {f(D['wc_mismatch_share'])}% من المستندات لا يمكن إعادة إنتاج الحقل من النص، ووسيط النسبة {f(D['wc_ratio_median'])} (أي أن الحقل أكبر بنحو سُدس). لا نصحح الحقل ولا نتهمه: نستخدمه كما هو ونذكر الفرق.",
  f"In {f(D['wc_mismatch_share'])}% of documents the field cannot be reproduced from the text, with a median ratio of {f(D['wc_ratio_median'])} (the field runs about a sixth higher). We neither correct nor condemn it: we use it as published and state the gap.")

A('A110', 'quality', 'عمود موصوف وغير موجود', 'A documented column that is missing',
  [('a110.flag', 'العمود num_sentences', 'num_sentences column', 'غير موجود / absent'), ('x.codes_distinct_inventory', 'صفوف المخزون', 'inventory rows', f(X['codes_distinct_inventory']))],
  f"بطاقة بيانات بارك-إكس تصف عمود num_sentences في جدول labels؛ الملف المنشور يحتوي {f(X['codes_distinct_inventory'])} صفًا بأعمدة code وdimension وlevel وdescription_ar فقط.",
  f"The BAREC-X dataset card documents a num_sentences column in the labels table; the published file has {f(X['codes_distinct_inventory'])} rows with code, dimension, level and description_ar only.",
  'أننا نقرأ الملف الفعلي لا الوصف، وأن العمود قد يُضاف لاحقًا.',
  'That we read the actual file rather than the description, and the column may be added later.',
  f"العمود num_sentences غير موجود في labels.parquet. أعدنا حسابه من annotations.parquet بدلًا منه، وهذا فرق بين التوثيق والملف نذكره بدلًا من تمريره بصمت.",
  f"The num_sentences column is absent from labels.parquet. We recomputed counts from annotations.parquet instead; this documentation-versus-file gap is reported rather than passed over.")

A('A111', 'quality', 'أكواد بمستوى مخالف', 'Codes carrying a different level',
  [('x.wrong_level_codes', 'أكواد مخالفة', 'mismatched codes', f(X['wrong_level_codes'])), ('a111.example', 'مثال', 'example', X['wrong_level_examples'][0]['code'] + ' @ ' + str(X['wrong_level_examples'][0]['level']))],
  f"{f(X['wrong_level_codes'])} كودًا يحمل رقم مستوى يختلف عن مستوى الجملة، مثال: {X['wrong_level_examples'][0]['code']} على جملة مستواها {X['wrong_level_examples'][0]['level']}.",
  f"{f(X['wrong_level_codes'])} codes carry a level number different from the sentence's level, e.g. {X['wrong_level_examples'][0]['code']} on a level-{X['wrong_level_examples'][0]['level']} sentence.",
  'أن رقم الكود يجب أن يطابق مستوى الجملة بحسب قاعدة الترميز (حرف البُعد ثم المستوى ثم الترتيب).',
  'That the code number should equal the sentence level under the coding rule (dimension letter, level, index).',
  f"{f(X['wrong_level_codes'])} حالة من {f(X['labels_total'])} كودًا ({round(100 * X['wrong_level_codes'] / X['labels_total'], 2)}%) تخالف قاعدة الترميز. أبقيناها كما هي ولم نصححها، واستثنيناها من أي حساب يربط الكود بمستواه.",
  f"{f(X['wrong_level_codes'])} cases out of {f(X['labels_total'])} codes ({round(100 * X['wrong_level_codes'] / X['labels_total'], 2)}%) break the coding rule. We left them untouched, and excluded them from any computation linking a code to its level.")

A('A112', 'quality', 'جمل موسومة بلا سبب', 'Labelled sentences with no reason',
  [('x.no_label_n', 'جمل بلا كود', 'sentences with no code', f(X['no_label_n'])), ('a112.share', 'النصيب (%)', 'share (%)', f(round(100 * X['no_label_n'] / X['n'], 2)))],
  f"{f(X['no_label_n'])} ÷ {f(X['n'])} × 100 = {100 * X['no_label_n'] / X['n']:,.2f}%.",
  f"{f(X['no_label_n'])} ÷ {f(X['n'])} × 100 = {100 * X['no_label_n'] / X['n']:,.2f}%.",
  'أن الجملة بلا سبب ليست خطأً بالضرورة؛ قد لا ينطبق عليها أي سبب في دليل مستواها.',
  'That a sentence with no reason is not necessarily an error; no guideline reason for its level may apply.',
  f"{f(X['no_label_n'])} جملة موسومة بمستوى وبلا أي سبب. هذا يخلق حالة في التقييم: نظام يخرج قائمة فارغة يصيب فيها، ونظام يذكر سببًا يخطئ. أي مقياس دقة يجب أن يفصح عن معاملته لهذه الحالات.",
  f"{f(X['no_label_n'])} sentences have a level and no reason. That creates an evaluation trap: a system returning nothing scores a hit and one naming a reason scores a miss. Any accuracy figure must disclose how it treats these cases.")

A('A113', 'quality', 'ثلاثون في المئة من المخزون غير مستخدم', 'Thirty percent of the inventory is unused',
  [('a113.unused', 'أكواد غير مستخدمة', 'unused codes', f(len(X['codes_unused']))), ('a113.share', 'من المخزون (%)', 'of inventory (%)', f(round(100 * len(X['codes_unused']) / X['codes_distinct_inventory'], 2)))],
  f"{f(len(X['codes_unused']))} ÷ {f(X['codes_distinct_inventory'])} × 100 = {100 * len(X['codes_unused']) / X['codes_distinct_inventory']:,.2f}%.",
  f"{f(len(X['codes_unused']))} ÷ {f(X['codes_distinct_inventory'])} × 100 = {100 * len(X['codes_unused']) / X['codes_distinct_inventory']:,.2f}%.",
  'أن عدم الاستخدام محسوب على هذه المجموعة فقط، وقد تُستخدم الأكواد في أجزاء أخرى من بارك.',
  'That non-use is computed on this set only; the codes may be used elsewhere in BAREC.',
  f"{f(len(X['codes_unused']))} كودًا من {f(X['codes_distinct_inventory'])} لا يظهر في أي جملة ({round(100 * len(X['codes_unused']) / X['codes_distinct_inventory'], 2)}%). تغطية الشرح أضيق من دليل الوسم، وأي ادعاء عن «كل أسباب الصعوبة» يتجاوز ما في البيانات.",
  f"{f(len(X['codes_unused']))} of {f(X['codes_distinct_inventory'])} codes never appear ({round(100 * len(X['codes_unused']) / X['codes_distinct_inventory'], 2)}%). Explanations cover less than the full guideline, so claims about \"all reasons for difficulty\" go beyond the data.")

A('A114', 'quality', 'مستويات ناقصة في المدونة', 'Missing levels in the corpus',
  [('d.levels_absent', 'غائبة', 'absent', ', '.join(map(str, D['levels_absent']))), ('a114.tiny', 'مستندات المستويات 3-9', 'documents at levels 3-9', f(sum(D['level_counts'][str(k)] for k in range(3, 10))))],
  f"المستويات {', '.join(map(str, D['levels_absent']))} غائبة، والمستويات 3-9 معًا تحمل {f(sum(D['level_counts'][str(k)] for k in range(3, 10)))} مستندًا فقط.",
  f"levels {', '.join(map(str, D['levels_absent']))} are absent, and levels 3-9 together hold only {f(sum(D['level_counts'][str(k)] for k in range(3, 10)))} documents.",
  'أن الغياب في الملفات المنشورة لا في تصفيتنا؛ فحصنا الملفات الثلاثة كلها.',
  'That the absence is in the published files, not our filtering; all three files were checked.',
  f"المدونة تصف نفسها بأن التقسيمات «متوازنة عبر مستويات القراءة»، لكن المستويات 1 و2 و4 و5 و6 غير موجودة و3-9 فيها {f(sum(D['level_counts'][str(k)] for k in range(3, 10)))} مستندات. التوازن المعلن لا يشمل النصف السهل من السلم.",
  f"The corpus describes its splits as \"balanced across readability levels\", yet levels 1, 2, 4, 5 and 6 are absent and 3-9 hold {f(sum(D['level_counts'][str(k)] for k in range(3, 10)))} documents. The declared balance does not extend to the easy half of the ladder.")

A('A115', 'quality', 'النسب المعلنة والتقسيم الفعلي', 'Declared ratios against the actual split',
  [('a115.train', 'تدريب (%)', 'train (%)', f(D['split_share']['train'])), ('a115.dev', 'تحقق (%)', 'validation (%)', f(D['split_share']['validation'])), ('a115.test', 'اختبار (%)', 'test (%)', f(D['split_share']['test']))],
  f"{f(SP_TRAIN := D['split_n']['train'])} و{f(D['split_n']['validation'])} و{f(D['split_n']['test'])} من {f(D['n'])} = {f(D['split_share']['train'])}% و{f(D['split_share']['validation'])}% و{f(D['split_share']['test'])}%.",
  f"{f(D['split_n']['train'])}, {f(D['split_n']['validation'])} and {f(D['split_n']['test'])} of {f(D['n'])} = {f(D['split_share']['train'])}%, {f(D['split_share']['validation'])}%, {f(D['split_share']['test'])}%.",
  'أن 80/10/10 نسب معلنة في بطاقة البيانات، وأن الفعلي محسوب على المستندات.',
  'That 80/10/10 is declared in the dataset card and the actual figures are computed on documents.',
  f"الفعلي {f(D['split_share']['train'])}/{f(D['split_share']['validation'])}/{f(D['split_share']['test'])} بدل 80/10/10. الفرق صغير لكنه حقيقي، وذكرناه بدل تدوير الأرقام إلى النسب المعلنة.",
  f"Actual {f(D['split_share']['train'])}/{f(D['split_share']['validation'])}/{f(D['split_share']['test'])} instead of 80/10/10. The gap is small but real, and we state it instead of rounding to the declared ratios.")

A('A116', 'quality', 'مصادر في تقسيم واحد', 'Sources confined to one split',
  [('a116.n', 'عددها', 'count', f(len(D['sources_single_split']))), ('a116.ex', 'أمثلة', 'examples', ', '.join(D['sources_single_split'][:3]))],
  f"{f(len(D['sources_single_split']))} مصدرًا من {f(D['n_sources'])} في تقسيم واحد فقط: {', '.join(D['sources_single_split'][:3])} وغيرها.",
  f"{f(len(D['sources_single_split']))} of {f(D['n_sources'])} sources sit in one split only: {', '.join(D['sources_single_split'][:3])} and others.",
  'أن المصادر الصغيرة قد لا تكفي لتقسيمها على ثلاثة أجزاء.',
  'That small sources may not have enough documents to appear in three parts.',
  f"{f(len(D['sources_single_split']))} مصدرًا محصور في تقسيم واحد. التقسيم متوازن في المستويات ({f(D['chi2_level_split'])} كاي مربع) وغير متوازن في المصادر، وهذا يفتح باب الحفظ بدل التعلم.",
  f"{f(len(D['sources_single_split']))} sources are confined to one split. The split is balanced in levels (chi-square {f(D['chi2_level_split'])}) and unbalanced in sources, which opens the door to memorisation instead of learning.")

A('A117', 'quality', 'جمل مكررة في بارك-إكس', 'Repeated sentences in BAREC-X',
  [('x.dup_rows', 'صفوف مكررة', 'repeated rows', f(X['dup_rows'])), ('x.distinct_sentences', 'نصوص فريدة', 'distinct texts', f(X['distinct_sentences'])), ('x.dup_level_consistent', 'المستوى متسق', 'level consistent', 'نعم / yes')],
  f"{f(X['n'])} صفًا مقابل {f(X['distinct_sentences'])} نصًا فريدًا = {f(X['dup_rows'])} صفًا مكررًا، وكلها بمستوى متسق.",
  f"{f(X['n'])} rows against {f(X['distinct_sentences'])} distinct texts = {f(X['dup_rows'])} repeated rows, all with a consistent level.",
  'أن التكرار لا يضر إذا عُدّ النص مرة واحدة، وهو ما نفعله عند الحديث عن النصوص الفريدة.',
  'That repeats do no harm if each text counts once, which is what we do when discussing distinct texts.',
  f"التكرار متسق المستوى (لا تعارض) لكنه يضخم وزن نصوص قصيرة مثل الترويسات. أبلغناه ولم نحذف شيئًا من الملفات، وحسبنا المعدلات على الصفوف مع ذكر العدد الفريد.",
  f"The repeats are level-consistent (no contradiction) but inflate the weight of short texts such as headers. We report it, delete nothing from the files, and compute rates on rows while stating the distinct count.")

A('A118', 'quality', 'مؤلف وكتاب غير متاحين', 'Author and book not available',
  [('d.author_hash_share', "مؤلف = '#' (%)", "author = '#' (%)", f(D['author_hash_share'])), ('d.book_hash_share', "كتاب = '#' (%)", "book = '#' (%)", f(D['book_hash_share']))],
  f"{f(D['author_hash'])} مستندًا بمؤلف «#» ({f(D['author_hash_share'])}%) و{f(D['book_hash'])} بكتاب «#» ({f(D['book_hash_share'])}%).",
  f"{f(D['author_hash'])} documents carry author '#' ({f(D['author_hash_share'])}%) and {f(D['book_hash'])} book '#' ({f(D['book_hash_share'])}%).",
  'أن «#» علامة غياب في المصدر لا اسم مؤلف.',
  'That # is the source\'s missing-value marker, not an author name.',
  f"غياب المؤلف في {f(D['author_hash_share'])}% من المستندات يلغي أي تحليل بأسلوب الكاتب أو بفروق المؤلفين. هذا حد للبيانات لا للتحليل، ونقولها صريحة بدلًا من استنتاج أسماء.",
  f"A missing author in {f(D['author_hash_share'])}% of documents rules out any author-style analysis. That is a limit of the data, not of the analysis, and we say so plainly instead of inferring names.")

A('A119', 'quality', 'لا يوجد حقل بلد', 'There is no country field',
  [('a119.countries', 'حقل بلد', 'country field', 'غير موجود / absent'), ('a119.sources', 'حقل مصدر', 'source field', f(D['n_sources']) + ' قيمة / values')],
  f"لا يوجد في المجموعتين أي عمود للبلد أو الجغرافيا؛ الموجود حقل Source بـ{f(D['n_sources'])} قيمة هي أسماء إصدارات ومصادر نصية.",
  f"Neither dataset has a country or geography column; what exists is a Source field with {f(D['n_sources'])} values that are publication and text-source names.",
  'أن أسماء المصادر مثل Majed أو Hindawi أو Quran هي تسميات نصية لا دول، ولا تُترجم إلى بلد دون مصدر خارجي.',
  'That source names such as Majed, Hindawi or Quran are text labels, not countries, and cannot be turned into countries without an outside source.',
  f"لذلك لا يوجد في هذا التطبيق أي تحليل «مصري» أو «عربي» بحسب البلد. البيانات عربية اللغة بالكامل، وهذا هو البعد العربي الوحيد الموجود فعلًا، وأي تصنيف قُطري سيكون تخمينًا.",
  f"So this app contains no country breakdown. The data is Arabic by language, and that is the only Arab dimension actually present; any country classification would be a guess.")

A('A120', 'quality', 'مستندان قصيران جدًا', 'Two very short documents',
  [('a120.min', 'أقصر مستند (كلمات)', 'shortest document (words)', f(D['words_min'])), ('a120.n', 'مستندات <10 كلمات', 'documents <10 words', '2')],
  f"أقصر مستند {f(D['words_min'])} كلمات، وهناك مستندان تحت 10 كلمات.",
  f"the shortest document holds {f(D['words_min'])} words, and two documents are under 10 words.",
  'أن المستند القصير جدًا قد يكون عنوانًا أو سطرًا مفردًا في المصدر الأصلي.',
  'That a very short document may be a heading or single line in its source.',
  f"مستندان بطول {f(D['words_min'])} كلمات أو أقل يحملان «مستوى مستند» كاملًا. مستوى من أربع كلمات لا يقيس قراءة نص، وينبغي استثناؤه من أي تحليل للمستند.",
  f"Two documents of {f(D['words_min'])} words or fewer carry a full \"document level\". A level assigned to four words does not measure reading a text and should be excluded from document analyses.")

A('A121', 'quality', 'أين تتعارض الوثيقة مع الملف', 'Where the documentation and the files disagree',
  [('a121.claims', 'بنود متعارضة', 'disagreeing items', '3'), ('a121.checked', 'ما تحقق', 'what was checked', 'الأعمدة، النسب، التغطية / columns, ratios, coverage')],
  f"ثلاثة بنود: عمود num_sentences المفقود، ونسب 80/10/10، وادعاء التوازن عبر المستويات مع غياب خمسة مستويات.",
  f"three items: the missing num_sentences column, the 80/10/10 ratios, and the balance claim against five absent levels.",
  'أننا نتحقق من كل ادعاء في البطاقة مقابل الملف نفسه قبل استخدامه.',
  'That every claim in a dataset card is checked against the file before use.',
  f"ثلاثة ادعاءات في البطاقات لا تطابق الملفات. أبقينا البيانات كما هي، وذكرنا التعارض في موضعه، واستخدمنا الرقم المحسوب من الملفات عند التعارض.",
  f"Three claims in the dataset cards do not match the files. The data is left as published, the conflict is stated where it arises, and the file-derived figure is used where they disagree.")

A('A122', 'quality', 'ما لا يمكن التحقق منه', 'What cannot be verified here',
  [('a122.items', 'بنود غير قابلة للتحقق', 'unverifiable items', '3'), ('a122.rule', 'قاعدة الاشتقاق', 'derivation rule', 'غير قابلة للاختبار كاملة / not fully testable')],
  f"ثلاثة بنود: قاعدة «أصعب جملة»، اتفاق المُعلِّمين 93.3%، وتوزيع المستويات في بارك الكامل.",
  f"three items: the hardest-sentence rule, the 93.3% annotator agreement, and the level mix of full BAREC.",
  'أن هذه البنود تحتاج بيانات غير منشورة في هذين الملفين (وسوم جمل المستندات، وسوم المُعلِّمين الفردية).',
  'That these need data not present in these two releases (per-sentence document labels, individual annotator labels).',
  f"لا نستطيع تأكيد قاعدة اشتقاق مستوى المستند ولا نسبة اتفاق المُعلِّمين من هذه الملفات. أشرنا إلى ما يتوافق معها وما لا يكفي لإثباتها، ولم نقدم أي منها كحقيقة محققة.",
  f"Neither the document-level derivation rule nor the annotator agreement rate can be confirmed from these files. We show what is consistent with them and what falls short of proof, and present neither as established.")

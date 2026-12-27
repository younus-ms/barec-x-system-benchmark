from an import A, S, X, D, C, BD, f, pc, DOCS16, DOCS12
LC = D['level_counts']
SRC = D['sources']
MAJ = D['majed']
TOPSRC = D['top_sources_docs'][0][0]
BIGSRC = D['top_sources_words'][0][0]

A('A63', 'docs', 'حجم مدونة المسابقة', 'How large the shared-task corpus is',
  [('d.n', 'المستندات', 'documents', f(D['n'])), ('d.split_n.train', 'التدريب', 'train', f(D['split_n']['train']))],
  f"عدد المستندات في الملفات الثلاثة = {f(D['n'])} (تدريب {f(D['split_n']['train'])} + تحقق {f(D['split_n']['validation'])} + اختبار {f(D['split_n']['test'])}).",
  f"documents across the three files = {f(D['n'])} (train {f(D['split_n']['train'])} + validation {f(D['split_n']['validation'])} + test {f(D['split_n']['test'])}).",
  'أن كل صف مستند كامل، وأن المستند لا يتكرر بين الملفات (تحققنا: لا تكرار في المعرّف ولا في النص).',
  'That each row is a whole document and no document repeats across files (checked: no duplicate ID and no duplicate text).',
  f"{f(D['n'])} مستندًا مقابل {f(X['n'])} جملة في بارك-إكس. المدونة أكبر من حيث المادة النصية بمرات، لكنها موسومة على مستوى المستند لا الجملة.",
  f"{f(D['n'])} documents against {f(X['n'])} sentences in BAREC-X. The corpus is far larger in text, but it is labelled at document level, not sentence level.")

A('A64', 'docs', 'متوسط مستوى المستند', 'Average document level',
  [('d.mean_level', 'المتوسط', 'mean', f(D['mean_level'])), ('d.median_level', 'الوسيط', 'median', f(D['median_level']))],
  f"مجموع المستويات ÷ {f(D['n'])} = {f(D['mean_level'])}؛ والوسيط {f(D['median_level'])}.",
  f"sum of levels ÷ {f(D['n'])} = {f(D['mean_level'])}; median {f(D['median_level'])}.",
  'أن مستوى المستند مأخوذ من عمود Readability_Level_19 كما نشره المصدر.',
  'That the document level is taken from the Readability_Level_19 column as published.',
  f"متوسط {f(D['mean_level'])} أي أن المستند النموذجي في المدونة عند المستوى 14: نصوص متقدمة لا مواد تعليمية مبسطة. هذا فرق جوهري عن بارك-إكس ({f(X['mean_level'])}).",
  f"A mean of {f(D['mean_level'])} puts the typical document at level 14: advanced text, not simplified teaching material. That is a fundamental difference from BAREC-X ({f(X['mean_level'])}).")

A('A65', 'docs', 'قمة المستوى 14', 'The level-14 spike',
  [('d.level_counts.14', 'مستندات 14', 'level-14 documents', f(LC['14'])), ('d.level_share.14', 'النصيب (%)', 'share (%)', f(D['level_share']['14']))],
  pc(LC['14'], D['n'])[0],
  pc(LC['14'], D['n'])[0],
  'أن ارتفاع المستوى 14 يعود إلى أن مستوى المستند يُشتق من أصعب جملة فيه، وأصعب جملة في نص طويل تكون متقدمة عادة.',
  'That the level-14 spike follows from deriving the document level from its hardest sentence; the hardest sentence of a long text is usually advanced.',
  f"ثلث المستندات ({f(D['level_share']['14'])}%) في مستوى واحد. هذا يجعل أي متوسط أو تصنيف على المدونة شبه قياس للمستوى 14 نفسه.",
  f"A third of the documents ({f(D['level_share']['14'])}%) sit in one level, so any average or classifier over this corpus is nearly a measurement of level 14 itself.")

A('A66', 'docs', 'خمسة مستويات غائبة', 'Five levels are missing',
  [('d.levels_absent', 'مستويات غائبة', 'absent levels', ', '.join(map(str, D['levels_absent']))), ('d.n_levels_absent', 'عدد الغائب', 'how many are absent', f(len(D['levels_absent']))), ('d.levels_present', 'عدد الحاضر', 'levels present', f(len(D['levels_present'])))],
  f"الحاضر {f(len(D['levels_present']))} من 19؛ الغائب {', '.join(map(str, D['levels_absent']))}.",
  f"{f(len(D['levels_present']))} of 19 present; absent: {', '.join(map(str, D['levels_absent']))}.",
  'أن الغياب حقيقي في الملفات المنشورة لا في تصفيتنا، وقد تحققنا منه في كل الملفات الثلاثة.',
  'That the absence is real in the published files, not in our filtering, and we checked it across all three files.',
  f"المستويات {', '.join(map(str, D['levels_absent']))} غير موجودة إطلاقًا. أي نموذج يتدرب على هذه المدونة لا يرى نصوصًا للمبتدئين، ولذلك لا يمكن الحكم على أدائه في القراءة المبكرة.",
  f"Levels {', '.join(map(str, D['levels_absent']))} do not appear at all. A model trained on this corpus never sees beginner text, so its early-reading performance cannot be judged.")

A('A67', 'docs', 'ربع المدونة في أعلى السلم', 'A quarter of the corpus sits at the top',
  [('d.hard_share_16plus', 'نسبة ≥16 (%)', 'share ≥16 (%)', f(D['hard_share_16plus'])), ('a67.n', 'مستندات ≥16', 'documents ≥16', f(DOCS16))],
  pc(DOCS16, D['n'])[0],
  pc(DOCS16, D['n'])[0],
  'أن الحد 16 مأخوذ من سلم بارك نفسه، أي مستوى جامعي متقدم وما فوق.',
  'That the threshold 16 comes from the BAREC ladder itself: advanced university and above.',
  f"{f(DOCS16)} مستندًا ({f(D['hard_share_16plus'])}%) عند 16 أو أعلى. المدونة في جوهرها مجموعة نصوص جامعية، لا مجموعة قراءة عامة.",
  f"{f(DOCS16)} documents ({f(D['hard_share_16plus'])}%) at level 16 or above. The corpus is essentially a university-reading collection, not general reading.")

A('A68', 'docs', 'ما يقع في النصف السهل', 'What sits in the easy half',
  [('d.easy_share_12minus', 'نسبة ≤12 (%)', 'share ≤12 (%)', f(D['easy_share_12minus'])), ('a68.n', 'مستندات ≤12', 'documents ≤12', f(DOCS12))],
  pc(DOCS12, D['n'])[0],
  pc(DOCS12, D['n'])[0],
  'أن 12 هو منتصف السلم تقريبًا وأن ما دونه يُعد مادة مدرسية.',
  'That 12 is roughly the middle of the ladder and below it counts as school material.',
  f"{f(DOCS12)} مستندًا ({f(D['easy_share_12minus'])}%) فقط عند 12 أو أقل. النصف السهل من المدونة شبه فارغ، وهذا يحد من أي تحليل للقراءة المدرسية.",
  f"Only {f(DOCS12)} documents ({f(D['easy_share_12minus'])}%) are at level 12 or below. The easy half of the corpus is nearly empty, which limits any analysis of school-level reading.")

A('A69', 'docs', 'مليون كلمة معلنة', 'The declared million words',
  [('d.words_total', 'مجموع حقل الكلمات', 'sum of Word_Count', f(D['words_total'])), ('d.tokens_total', 'كلمات النص الفعلية', 'actual whitespace tokens', f(D['tokens_total']))],
  f"حقل Word_Count يعطي {f(D['words_total'])} كلمة؛ العدّ المباشر من النص يعطي {f(D['tokens_total'])}.",
  f"the Word_Count field sums to {f(D['words_total'])}; counting the text directly gives {f(D['tokens_total'])}.",
  'أن حقل Word_Count هو ما نشره المصدر، وأن العدّ المباشر يعد كل ما يفصله فراغ.',
  'That Word_Count is as published and the direct count splits on whitespace.',
  f"المصدر يعلن «أكثر من مليون كلمة» ({f(D['words_total'])}). العدّ المباشر {f(D['tokens_total'])} أي أقل بـ{f(D['total_vs_tokens_diff'])} كلمة. نستخدم رقم المصدر عند الحديث عن الحجم ونذكر الفرق دائمًا.",
  f"The source claims \"over 1M words\" ({f(D['words_total'])}). A direct count gives {f(D['tokens_total'])}, {f(D['total_vs_tokens_diff'])} fewer. We use the published figure for size and always state the gap.")

A('A70', 'docs', 'طول المستند النموذجي', 'Typical document length',
  [('d.words_mean', 'المتوسط', 'mean words', f(D['words_mean'])), ('d.words_median', 'الوسيط', 'median words', f(D['words_median'])), ('d.words_max', 'الأقصى', 'max words', f(D['words_max']))],
  f"{f(D['words_total'])} ÷ {f(D['n'])} = {D['words_total'] / D['n']:,.3f} كلمة للمستند؛ الوسيط {f(D['words_median'])}.",
  f"{f(D['words_total'])} ÷ {f(D['n'])} = {D['words_total'] / D['n']:,.3f} words per document; median {f(D['words_median'])}.",
  'أن الطول مأخوذ من الحقل المنشور، وأن الوسيط محسوب على المستندات لا على الكلمات.',
  'That length comes from the published field and the median is over documents, not words.',
  f"الوسيط ({f(D['words_median'])}) أعلى من المتوسط ({f(D['words_mean'])}): المستندات القصيرة الكثيرة تسحب المتوسط لأسفل. أطول مستند {f(D['words_max'])} كلمة، أي نحو خمسة أضعاف الوسيط.",
  f"The median ({f(D['words_median'])}) exceeds the mean ({f(D['words_mean'])}): many short documents pull the mean down. The longest document holds {f(D['words_max'])} words, about five times the median.")

A('A71', 'docs', 'قلة من المستندات تحمل أغلب الكلمات', 'Few documents hold most of the words',
  [('d.long_docs', 'مستندات ≥500 كلمة', 'documents ≥500 words', f(D['long_docs'])), ('d.long_docs_word_share', 'نصيبها من الكلمات (%)', 'their share of words (%)', f(D['long_docs_word_share']))],
  f"{f(D['long_docs'])} ÷ {f(D['n'])} × 100 = {100 * D['long_docs'] / D['n']:,.2f}% من المستندات، وتحمل {f(D['long_docs_word_share'])}% من الكلمات.",
  f"{f(D['long_docs'])} ÷ {f(D['n'])} × 100 = {100 * D['long_docs'] / D['n']:,.2f}% of documents, holding {f(D['long_docs_word_share'])}% of the words.",
  'أن عتبة 500 كلمة اختيرت للوصف فقط، ولا تعني حدًا رسميًا في المصدر.',
  'That the 500-word threshold is descriptive only and is not an official cut in the source.',
  f"{f(D['long_docs'])} مستندًا ({f(D['long_docs_share'])}%) تحمل {f(D['long_docs_word_share'])}% من الكلمات. أي متوسط على مستوى المستند يزن المستندات القصيرة أكثر من وزنها في المادة النصية.",
  f"{f(D['long_docs'])} documents ({f(D['long_docs_share'])}%) carry {f(D['long_docs_word_share'])}% of the words. Document-level averages over-weight short documents relative to their share of text.")

A('A72', 'docs', 'طول الجملة داخل المستندات', 'Sentence length inside documents',
  [('d.wps_mean', 'متوسط كلمات/جملة', 'mean words per sentence', f(D['wps_mean'])), ('d.sent_mean', 'متوسط الجمل/مستند', 'mean sentences per document', f(D['sent_mean']))],
  f"{f(D['words_total'])} كلمة ÷ {f(sum(1 for _ in range(0)) + 0) if False else f(round(D['words_total'] / D['wps_mean']))} جملة ≈ {f(D['wps_mean'])} كلمة للجملة.",
  f"{f(D['words_total'])} words ÷ about {f(round(D['words_total'] / D['wps_mean']))} sentences = {f(D['wps_mean'])} words per sentence.",
  'أن الجملة تُعد بسطر جديد في حقل النص، وأن Sentence_Count يطابق عدد الأسطر غير الفارغة في كل المستندات.',
  'That a sentence is one line in the text field and Sentence_Count equals the non-empty line count in every document.',
  f"جملة المستند ({f(D['wps_mean'])} كلمة) أطول من جملة بارك-إكس ({f(X['words_mean'])}). هذا يفسر جزءًا من فرق المستوى بين المجموعتين: المدونة نصوص كاملة بجمل مركبة.",
  f"A document sentence ({f(D['wps_mean'])} words) is longer than a BAREC-X sentence ({f(X['words_mean'])}). That explains part of the level gap: the corpus holds full texts with compound sentences.")

A('A73', 'docs', 'علاقة طول المستند بمستواه', 'Document length against level',
  [('d.spearman_level_words', 'سبيرمان (كلمات)', 'Spearman (words)', f(D['spearman_level_words'])), ('d.spearman_level_wps', 'سبيرمان (كلمات/جملة)', 'Spearman (words per sentence)', f(D['spearman_level_wps']))],
  f"سبيرمان مع عدد الكلمات = {f(D['spearman_level_words'])}، ومع متوسط الجملة = {f(D['spearman_level_wps'])}.",
  f"Spearman with word count = {f(D['spearman_level_words'])}, with words per sentence = {f(D['spearman_level_wps'])}.",
  'أن الارتباط على مستوى المستند يتأثر بحقيقة أن المستوى مأخوذ من أصعب جملة.',
  'That document-level correlation is affected by the level being taken from the hardest sentence.',
  f"الارتباط الموجب ({f(D['spearman_level_words'])}) أضعف من نظيره في بارك-إكس ({f(X['spearman_level_words'])}). المستند الطويل قد يحمل جملة واحدة صعبة ترفع مستواه كله، فينفصل الطول عن الصعوبة.",
  f"The positive association ({f(D['spearman_level_words'])}) is weaker than in BAREC-X ({f(X['spearman_level_words'])}). A long document may hold one hard sentence that lifts its level, decoupling length from difficulty.")

A('A74', 'docs', 'الآداب والعلوم الإنسانية تهيمن', 'Arts and humanities dominate',
  [('d.domain_n.Arts & Humanities', 'الآداب', 'arts & humanities', f(D['domain_n']['Arts & Humanities'])), ('a74.share', 'النصيب (%)', 'share (%)', f(D['domain_share']['Arts & Humanities']))],
  pc(D['domain_n']['Arts & Humanities'], D['n'])[0],
  pc(D['domain_n']['Arts & Humanities'], D['n'])[0],
  'أن حقل Domain يأتي من المصدر بثلاث قيم فقط، وأن كل مستند يحمل قيمة واحدة.',
  'That Domain comes from the source with exactly three values and one value per document.',
  f"{f(D['domain_share']['Arts & Humanities'])}% من المستندات في الآداب والعلوم الإنسانية. أي حديث عن «صعوبة النصوص العربية» من هذه المدونة هو في معظمه حديث عن نصوص أدبية وإنسانية.",
  f"{f(D['domain_share']['Arts & Humanities'])}% of documents are arts and humanities. Talk of \"Arabic text difficulty\" from this corpus is mostly talk about literary and humanistic prose.")

A('A79', 'docs', 'تركّز المصادر', 'Source concentration',
  [('d.n_sources', 'المصادر', 'sources', f(D['n_sources'])), ('d.top5_share', 'نصيب أكبر خمسة (%)', 'top five share (%)', f(D['top5_share'])), ('d.hhi_sources', 'مؤشر هرشمان', 'HHI', f(D['hhi_sources']))],
  f"مؤشر هرشمان = مجموع مربعات أنصبة المصادر بالمئة = {f(D['hhi_sources'])}؛ وأكبر خمسة تحمل {f(D['top5_share'])}%.",
  f"Herfindahl index = sum of squared percentage shares = {f(D['hhi_sources'])}; the top five sources hold {f(D['top5_share'])}%.",
  'أن المؤشر محسوب على عدد المستندات لا على عدد الكلمات.',
  'That the index is computed on document counts, not word counts.',
  f"{f(D['n_sources'])} مصدرًا لكن أكبر خمسة تحمل {f(D['top5_share'])}% من المستندات (المؤشر {f(D['hhi_sources'])}). التنوع المصدرى أضيق مما يوحي عدد المصادر.",
  f"{f(D['n_sources'])} sources, but the top five hold {f(D['top5_share'])}% of documents (HHI {f(D['hhi_sources'])}). Source diversity is narrower than the source count suggests.")

A('A80', 'docs', 'أكبر مصدر بالكلمات', 'The largest source by words',
  [('a80.name', 'المصدر', 'source', BIGSRC), ('a80.words', 'كلماته', 'its words', f(SRC[BIGSRC]['words'])), ('a80.share', 'من كلمات المدونة (%)', 'of corpus words (%)', f(round(100 * SRC[BIGSRC]['words'] / D['words_total'], 2)))],
  f"{f(SRC[BIGSRC]['words'])} ÷ {f(D['words_total'])} × 100 = {100 * SRC[BIGSRC]['words'] / D['words_total']:,.2f}%.",
  f"{f(SRC[BIGSRC]['words'])} ÷ {f(D['words_total'])} × 100 = {100 * SRC[BIGSRC]['words'] / D['words_total']:,.2f}%.",
  'أن الحجم بالكلمات قد يختلف عن الحجم بعدد المستندات، وأن الاثنين مذكوران.',
  'That size by words can differ from size by document count; both are reported.',
  f"«{BIGSRC}» أكبر مصدر بالكلمات ({f(SRC[BIGSRC]['words'])} كلمة، {round(100 * SRC[BIGSRC]['words'] / D['words_total'], 2)}% من المدونة) رغم أن أكبر مصدر بعدد المستندات هو «{TOPSRC}» ({f(SRC[TOPSRC]['n'])} مستندًا). الترتيب يتغير بحسب وحدة القياس.",
  f"\"{BIGSRC}\" is the largest source by words ({f(SRC[BIGSRC]['words'])}, {round(100 * SRC[BIGSRC]['words'] / D['words_total'], 2)}% of the corpus) although the largest by document count is \"{TOPSRC}\" ({f(SRC[TOPSRC]['n'])} documents). The ranking changes with the unit.")

A('A81', 'docs', 'أصعب مصدر في المدونة', 'The hardest source',
  [('a81.name', 'المصدر', 'source', D['hardest_source'][0]), ('a81.level', 'متوسط مستواه', 'mean level', f(D['hardest_source'][1]['mean_level'])), ('a81.n', 'مستنداته', 'documents', f(D['hardest_source'][1]['n']))],
  f"متوسط مستوى «{D['hardest_source'][0]}» = {f(D['hardest_source'][1]['mean_level'])} على {f(D['hardest_source'][1]['n'])} مستندًا.",
  f"mean level of \"{D['hardest_source'][0]}\" = {f(D['hardest_source'][1]['mean_level'])} over {f(D['hardest_source'][1]['n'])} documents.",
  'أن المتوسط محسوب على كل مستندات المصدر في الملفات الثلاثة، وأن العينة صغيرة.',
  'That the mean covers all the source\'s documents in the three files and that the sample is small.',
  f"«{D['hardest_source'][0]}» عند {f(D['hardest_source'][1]['mean_level'])} من 19 على {f(D['hardest_source'][1]['n'])} مستندات، أي أعلى مستوى ممكن. الشعر القديم يقع في قمة السلم، وهذا متوقع لغويًا لكنه يجعل المصدر غير صالح لقياس التدرج.",
  f"\"{D['hardest_source'][0]}\" sits at {f(D['hardest_source'][1]['mean_level'])} of 19 across {f(D['hardest_source'][1]['n'])} documents, the top of the ladder. Classical poetry lands at the ceiling, expected linguistically but making the source useless for measuring gradation.")

A('A82', 'docs', 'مجلة ماجد عبر 32 سنة', 'Majed magazine across 32 years',
  [('d.majed.n', 'مستندات ماجد', 'Majed documents', f(MAJ['n'])), ('d.majed.first_year', 'أول سنة', 'first year', f(MAJ['first_year'])), ('d.majed.last_year', 'آخر سنة', 'last year', f(MAJ['last_year'])), ('d.majed.spearman_year_level', 'سبيرمان سنة~مستوى', 'Spearman year~level', f(MAJ['spearman_year_level']))],
  f"من {f(MAJ['first_year'])} إلى {f(MAJ['last_year'])} ({f(MAJ['span'])} سنة) على {f(MAJ['n'])} مستندًا؛ سبيرمان بين السنة والمستوى = {f(MAJ['spearman_year_level'])}.",
  f"{f(MAJ['first_year'])} to {f(MAJ['last_year'])} ({f(MAJ['span'])} years) over {f(MAJ['n'])} documents; Spearman between year and level = {f(MAJ['spearman_year_level'])}.",
  'أن السنة مأخوذة من اسم ملف المصدر لا من عمود في البيانات، وأن الأعداد لكل سنة صغيرة (25-40 مستندًا).',
  'That the year is parsed from the source file name, not a data column, and that per-year counts are small (25-40 documents).',
  f"لا اتجاه واضح في مستوى «ماجد» عبر السنين ({f(MAJ['spearman_year_level'])}). المتوسط يبقى بين {f(min(v['mean_level'] for v in MAJ['by_year'].values()))} و{f(max(v['mean_level'] for v in MAJ['by_year'].values()))}. المجلة حافظت على مستوى قراءة ثابت تقريبًا ثلاثة عقود.",
  f"No clear trend in Majed's level over time ({f(MAJ['spearman_year_level'])}); the yearly mean stays between {f(min(v['mean_level'] for v in MAJ['by_year'].values()))} and {f(max(v['mean_level'] for v in MAJ['by_year'].values()))}. The magazine held a nearly constant reading level for three decades.")

A('A83', 'docs', 'بيانات ناقصة في المؤلف والكتاب', 'Missing author and book fields',
  [('d.author_hash', "مؤلف = '#'", "author = '#'", f(D['author_hash'])), ('d.author_hash_share', 'النصيب (%)', 'share (%)', f(D['author_hash_share'])), ('d.book_hash_share', "كتاب = '#' (%)", "book = '#' (%)", f(D['book_hash_share']))],
  f"المؤلف غير معروف في {f(D['author_hash'])} مستندًا ({f(D['author_hash_share'])}%)، والكتاب في {f(D['book_hash_share'])}%.",
  f"author is '#' in {f(D['author_hash'])} documents ({f(D['author_hash_share'])}%) and book in {f(D['book_hash_share'])}%.",
  'أن الرمز # يعني «غير متاح» في المصدر، وأن غيابه لا يعني عدم وجود مؤلف.',
  'That # means \"not available\" in the source, not that no author exists.',
  f"أربعة أخماس المستندات بلا مؤلف ({f(D['author_hash_share'])}%). أي تحليل بأسلوب المؤلف أو بفروق المؤلفين غير ممكن على هذه المدونة؛ وهذا قيد حقيقي على ما يمكن قياسه.",
  f"Four fifths of documents carry no author ({f(D['author_hash_share'])}%). Author-style analysis is impossible on this corpus, a real limit on what can be measured.")

A('A84', 'docs', 'مستندات من جملة واحدة', 'Single-sentence documents',
  [('d.one_sentence_docs', 'مستندات جملة واحدة', 'one-sentence documents', f(D['one_sentence_docs'])), ('d.sent_max', 'أطول مستند (جمل)', 'most sentences in a document', f(D['sent_max']))],
  f"{f(D['one_sentence_docs'])} مستندًا من جملة واحدة، وأطول مستند {f(D['sent_max'])} جملة.",
  f"{f(D['one_sentence_docs'])} documents hold one sentence; the longest holds {f(D['sent_max'])}.",
  'أن الجملة سطر واحد في حقل النص، وهو ما تحققنا منه مقابل Sentence_Count.',
  'That a sentence is one line in the text field, verified against Sentence_Count.',
  f"وجود مستندات من جملة واحدة يعني أن «مستوى المستند» في هذه الحالات هو مستوى جملة. المدونة تخلط وحدتين تحت اسم واحد، وينبغي الانتباه عند المقارنة.",
  f"One-sentence documents mean \"document level\" is a sentence level in those cases. The corpus mixes two units under one label, which matters when comparing.")

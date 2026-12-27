from an import A, S, X, D, C, BX, f, pc
DS = X['dim_share']
DB = X['dim_share_by_level']
LC = X['level_counts']
DIMS_AR = {'spelling': 'الإملاء', 'word_count': 'عدد الكلمات', 'morphology': 'الصرف', 'syntax': 'التركيب', 'vocabulary': 'المفردات', 'content': 'المحتوى'}
DIMS_EN = {'spelling': 'spelling', 'word_count': 'word count', 'morphology': 'morphology', 'syntax': 'syntax', 'vocabulary': 'vocabulary', 'content': 'content'}
BIG = [k for k in range(1, 20) if LC[str(k)] >= 40]
def peak(dim):
    best = max(BIG, key=lambda k: DB[dim][str(k)])
    low = min(BIG, key=lambda k: DB[dim][str(k)])
    return best, DB[dim][str(best)], low, DB[dim][str(low)]
TOP = {t['code']: t for t in X['top_codes']}

A('A31', 'reasons', 'المفردات أكثر سبب يذكره المُعلِّمون', 'Vocabulary is the most cited reason',
  [('x.dim_share.vocabulary', 'نسبة الجمل', 'sentences with it (%)', f(DS['vocabulary']))],
  pc(round(DS['vocabulary'] * X['n'] / 100), X['n'])[0] + ' تقريبًا، أي أن المفردات ترد في أكثر من نصف الجمل.',
  pc(round(DS['vocabulary'] * X['n'] / 100), X['n'])[0] + ' roughly, so vocabulary appears in more than half the sentences.',
  'أن السبب المذكور هو ما اختاره المُعلِّم من دليل المستوى، لا كل ما يمكن قياسه في الجملة.',
  'That a cited reason is what the annotator chose from the level guideline, not everything measurable in the sentence.',
  f"المفردات هي السبب الأكثر ذكرًا ({f(DS['vocabulary'])}%)، أي أن الحكم على صعوبة الجملة العربية هنا حكم على كلماتها أولًا. هذه أهم نتيجة في هذا القسم.",
  f"Vocabulary is the most cited reason ({f(DS['vocabulary'])}%), so judging Arabic sentence difficulty here is mainly judging its words. This is the key result of this section.")

A('A32', 'reasons', 'التركيب ثاني الأسباب', 'Syntax comes second',
  [('x.dim_share.syntax', 'نسبة الجمل', 'sentences with it (%)', f(DS['syntax'])), ('a32.ratio', 'المفردات ÷ التركيب', 'vocabulary ÷ syntax', f(round(DS['vocabulary'] / DS['syntax'], 2)))],
  f"{f(DS['vocabulary'])} ÷ {f(DS['syntax'])} = {DS['vocabulary'] / DS['syntax']:,.2f}.",
  f"{f(DS['vocabulary'])} ÷ {f(DS['syntax'])} = {DS['vocabulary'] / DS['syntax']:,.2f}.",
  'أن النسب تحسب على مستوى الجملة (كم جملة تحمل هذا البُعد) لا على عدد الأكواد.',
  'That rates count sentences carrying the dimension, not the number of codes.',
  f"التركيب يظهر في {f(DS['syntax'])}% من الجمل، أي نحو نصف حضور المفردات. القارئ الذي يفشل في جملة سيعزو ذلك للمعنى غالبًا قبل البناء النحوي.",
  f"Syntax appears in {f(DS['syntax'])}% of sentences, about half the vocabulary rate. A reader who fails on a sentence will more often blame meaning than grammatical structure.")

A('A33', 'reasons', 'المحتوى أقل الأسباب ذكرًا', 'Content is the least cited reason',
  [('x.dim_share.content', 'نسبة الجمل', 'sentences with it (%)', f(DS['content'])), ('x.dim_share.vocabulary', 'المفردات', 'vocabulary (%)', f(DS['vocabulary']))],
  f"{f(DS['content'])}% مقابل {f(DS['vocabulary'])}%، أي فرق {round(DS['vocabulary'] - DS['content'], 2)} نقطة مئوية.",
  f"{f(DS['content'])}% against {f(DS['vocabulary'])}%, a gap of {round(DS['vocabulary'] - DS['content'], 2)} percentage points.",
  'أن «المحتوى» في الدليل يعني مستوى التجريد والمعرفة السابقة، وهو مفهوم يصعب إثباته من جملة واحدة.',
  'That "content" in the guideline means abstraction and prior knowledge, hard to establish from a single sentence.',
  f"بُعد المحتوى نادر جدًا ({f(DS['content'])}%). حين تُقاس الصعوبة على جملة معزولة يختفي أثر المعرفة السابقة، لأن السياق الذي يجعل المحتوى صعبًا قد حُذف.",
  f"The content dimension is rare ({f(DS['content'])}%). Measuring difficulty on an isolated sentence erases prior-knowledge effects, because the context that makes content hard has been removed.")

A('A34', 'reasons', 'الإملاء والصرف', 'Spelling and morphology',
  [('x.dim_share.spelling', 'الإملاء (%)', 'spelling (%)', f(DS['spelling'])), ('x.dim_share.morphology', 'الصرف (%)', 'morphology (%)', f(DS['morphology']))],
  f"الإملاء {f(DS['spelling'])}% والصرف {f(DS['morphology'])}% من الجمل.",
  f"spelling {f(DS['spelling'])}% and morphology {f(DS['morphology'])}% of sentences.",
  'أن أكواد الإملاء تبدأ بحرف O في المخزون، وأكواد الصرف بحرف M، وقد تحققنا من عدم اختلاطها.',
  'That spelling codes start with O in the inventory and morphology codes with M; we verified they do not mix.',
  f"الصرف يظهر في {f(DS['morphology'])}% من الجمل، أي أكثر من ضعف الإملاء ({f(DS['spelling'])}%). البنية الصرفية للكلمة العربية سبب صعوبة أكبر من رسمها.",
  f"Morphology appears in {f(DS['morphology'])}% of sentences, more than double spelling ({f(DS['spelling'])}%). Arabic word structure drives difficulty more than its spelling.")

A('A35', 'reasons', 'عدد الكلمات كسبب صريح', 'Word count as an explicit reason',
  [('x.dim_share.word_count', 'نسبة الجمل', 'sentences with it (%)', f(DS['word_count'])), ('x.spearman_level_words', 'ارتباط الطول بالمستوى', 'length-level Spearman', f(X['spearman_level_words']))],
  f"{f(DS['word_count'])}% من الجمل تحمل سببًا صريحًا لعدد الكلمات.",
  f"{f(DS['word_count'])}% of sentences carry an explicit word-count reason.",
  'أن سبب «عدد الكلمات» يُذكر فقط عندما ينص عليه دليل المستوى، لا لكل جملة طويلة.',
  'That a word-count reason is cited only where the level guideline names it, not for every long sentence.',
  f"عدد الكلمات يُذكر كسبب في {f(DS['word_count'])}% فقط، مع أن الارتباط بين الطول والمستوى {f(X['spearman_level_words'])}. أي أن الطول يؤثر فعليًا أكثر مما يُصرَّح به في التفسير.",
  f"Word count is cited in only {f(DS['word_count'])}% of sentences although length correlates {f(X['spearman_level_words'])} with level. Length matters more in practice than the explanations admit.")

A('A36', 'reasons', 'سبب واحد لكل جملة تقريبًا', 'About one reason per sentence',
  [('x.labels_total', 'إجمالي الأكواد', 'total labels', f(X['labels_total'])), ('x.labels_mean', 'لكل جملة', 'per sentence', f(X['labels_mean']))],
  f"{f(X['labels_total'])} كودًا ÷ {f(X['n'])} جملة = {X['labels_total'] / X['n']:,.3f} كود للجملة.",
  f"{f(X['labels_total'])} labels ÷ {f(X['n'])} sentences = {X['labels_total'] / X['n']:,.3f} labels per sentence.",
  'أن كل كود يُعد مرة واحدة للجملة حتى لو تكرر في أكثر من بُعد (لم يتكرر).',
  'That each code counts once per sentence even if listed twice (it was not).',
  f"معدل {f(X['labels_mean'])} كود للجملة يعني أن الشرح مضغوط: سبب أو سببان لكل حكم. هذا يجعل التفسير سهل القراءة لكنه يخفي أسبابًا محتملة لم تُذكر.",
  f"At {f(X['labels_mean'])} labels per sentence the explanation is compact: one or two reasons per judgement. That keeps it readable but hides plausible reasons left unmentioned.")

A('A37', 'reasons', 'أغلب الجمل بسبب واحد', 'Most sentences have exactly one reason',
  [('x.labels_dist.1', 'جملة بسبب واحد', 'one label', f(X['labels_dist']['1'])), ('a37.share', 'النصيب (%)', 'share (%)', f(round(100 * X['labels_dist']['1'] / X['n'], 2)))],
  pc(X['labels_dist']['1'], X['n'])[0],
  pc(X['labels_dist']['1'], X['n'])[0],
  'أن الجملة قد تحمل أكثر من سبب ووُسمت بواحد فقط لأن المُعلِّم رجّح الأظهر.',
  'That a sentence can carry several reasons and got only one because the annotator picked the clearest.',
  f"{f(X['labels_dist']['1'])} جملة ({pc(X['labels_dist']['1'], X['n'])[1]}%) بسبب واحد فقط. أي مقياس لـ«غنى الشرح» على هذه البيانات سيكون منخفضًا بطبيعتها.",
  f"{f(X['labels_dist']['1'])} sentences ({pc(X['labels_dist']['1'], X['n'])[1]}%) carry a single reason. Any measure of explanatory richness on this data is low by construction.")

A('A38', 'reasons', 'جمل بلا أي سبب', 'Sentences with no reason at all',
  [('x.no_label_n', 'جمل بلا كود', 'sentences with no label', f(X['no_label_n'])), ('a38.share', 'النصيب (%)', 'share (%)', f(round(100 * X['no_label_n'] / X['n'], 2)))],
  pc(X['no_label_n'], X['n'])[0] + f"؛ مستوياتها {', '.join(map(str, X['no_label_levels']))}.",
  pc(X['no_label_n'], X['n'])[0] + f"; their levels are {', '.join(map(str, X['no_label_levels']))}.",
  'أن الخلو من الكود يعني أن لا سببًا في دليل ذلك المستوى ينطبق، لا أن الجملة غير موسومة.',
  'That an empty label list means no guideline reason for that level applies, not that the sentence is unannotated.',
  f"{f(X['no_label_n'])} جملة بلا سبب، موزعة على المستويات {', '.join(map(str, X['no_label_levels']))}. وجودها يعني أن الشرح ليس إلزاميًا في كل حالة، ويجب استثناؤها من أي حساب نسبي.",
  f"{f(X['no_label_n'])} sentences carry no reason, spread over levels {', '.join(map(str, X['no_label_levels']))}. Their existence shows explanations are not mandatory, and they must be excluded from rate denominators.")

A('A39', 'reasons', 'جمل بأكثر من سبب', 'Sentences with more than one reason',
  [('x.multi_label_n', 'جمل متعددة الأسباب', 'multi-label sentences', f(X['multi_label_n'])), ('x.multi_label_share', 'النصيب (%)', 'share (%)', f(X['multi_label_share']))],
  pc(X['multi_label_n'], X['n'])[0],
  pc(X['multi_label_n'], X['n'])[0],
  'أن الجمع بين الأسباب يأتي من اتفاق مُعلِّمين في الجمل المشتركة أو من اختيار مُعلِّم واحد لأكثر من سبب.',
  'That combined reasons come either from annotator agreement on shared sentences or from one annotator choosing several.',
  f"{f(X['multi_label_n'])} جملة ({f(X['multi_label_share'])}%) تحمل سببين أو أكثر، وثلاث جمل فقط تحمل أربعة. تعدد الأسباب نادر نسبيًا في هذه المجموعة.",
  f"{f(X['multi_label_n'])} sentences ({f(X['multi_label_share'])}%) carry two or more reasons and only three carry four. Multi-reason sentences are relatively rare here.")

A('A40', 'reasons', 'الكود الأكثر استخدامًا', 'The single most used code',
  [('a40.code', 'الكود', 'code', X['top_codes'][0]['code']), ('a40.n', 'مرات', 'times', f(TOP[X['top_codes'][0]['code']]['n'])), ('a40.share', 'من كل الأكواد (%)', 'of all labels (%)', f(TOP[X['top_codes'][0]['code']]['share']))],
  f"{f(TOP[X['top_codes'][0]['code']]['n'])} ÷ {f(X['labels_total'])} × 100 = {100 * TOP[X['top_codes'][0]['code']]['n'] / X['labels_total']:,.2f}%.",
  f"{f(TOP[X['top_codes'][0]['code']]['n'])} ÷ {f(X['labels_total'])} × 100 = {100 * TOP[X['top_codes'][0]['code']]['n'] / X['labels_total']:,.2f}%.",
  'أن الكود يخص المستوى 14 وأن كل الجمل التي حملته في المستوى 14 فعلًا (تحققنا من عدم وجود كود بمستوى مخالف).',
  'That the code belongs to level 14 and every sentence carrying it really is level 14 (no level-mismatched codes here).',
  f"الكود {X['top_codes'][0]['code']} وحده {100 * TOP[X['top_codes'][0]['code']]['n'] / X['labels_total']:,.2f}% من كل الأكواد. سبب واحد يفسر سُبع البيانات التفسيرية، وهذا يجعل المقياس عرضة للتركيز على ظاهرة واحدة.",
  f"Code {X['top_codes'][0]['code']} alone accounts for {100 * TOP[X['top_codes'][0]['code']]['n'] / X['labels_total']:,.2f}% of all labels. One reason explains a seventh of the explanatory data, making the measure vulnerable to a single phenomenon.")

A('A41', 'reasons', 'الكودان الأولان معًا', 'The top two codes together',
  [('a41.n1', X['top_codes'][0]['code'], X['top_codes'][0]['code'], f(TOP[X['top_codes'][0]['code']]['n'])), ('a41.n2', X['top_codes'][1]['code'], X['top_codes'][1]['code'], f(TOP[X['top_codes'][1]['code']]['n'])), ('a41.share', 'من كل الأكواد (%)', 'of all labels (%)', f(round(100 * (TOP[X['top_codes'][0]['code']]['n'] + TOP[X['top_codes'][1]['code']]['n']) / X['labels_total'], 2)))],
  f"({f(TOP[X['top_codes'][0]['code']]['n'])} + {f(TOP[X['top_codes'][1]['code']]['n'])}) ÷ {f(X['labels_total'])} × 100 = {100 * (TOP[X['top_codes'][0]['code']]['n'] + TOP[X['top_codes'][1]['code']]['n']) / X['labels_total']:,.2f}%.",
  f"({f(TOP[X['top_codes'][0]['code']]['n'])} + {f(TOP[X['top_codes'][1]['code']]['n'])}) ÷ {f(X['labels_total'])} × 100 = {100 * (TOP[X['top_codes'][0]['code']]['n'] + TOP[X['top_codes'][1]['code']]['n']) / X['labels_total']:,.2f}%.",
  'أن الكودين من بُعد المفردات وأن كلاهما في نطاق المستويات الكثيف (12 و14).',
  'That both codes belong to vocabulary and both sit in the dense level range (12 and 14).',
  f"الكودان {X['top_codes'][0]['code']} و{X['top_codes'][1]['code']} يمثلان {round(100 * (TOP[X['top_codes'][0]['code']]['n'] + TOP[X['top_codes'][1]['code']]['n']) / X['labels_total'], 2)}% من الأكواد. أي تقييم لنظام يشرح الصعوبة سيتحدد عمليًا بقدرته على إنتاج هذين السببين.",
  f"Codes {X['top_codes'][0]['code']} and {X['top_codes'][1]['code']} make up {round(100 * (TOP[X['top_codes'][0]['code']]['n'] + TOP[X['top_codes'][1]['code']]['n']) / X['labels_total'], 2)}% of all labels. A system's score is practically decided by producing these two reasons.")

A('A42', 'reasons', 'المخزون أكبر من المستخدم', 'The inventory is larger than what is used',
  [('x.codes_distinct_used', 'أكواد مستخدمة', 'codes used', f(X['codes_distinct_used'])), ('x.codes_distinct_inventory', 'أكواد المخزون', 'codes in inventory', f(X['codes_distinct_inventory'])), ('a42.unused', 'غير مستخدمة', 'never used', f(len(X['codes_unused'])))],
  f"{f(X['codes_distinct_used'])} من {f(X['codes_distinct_inventory'])}، أي {f(len(X['codes_unused']))} كودًا لم يُستخدم في أي جملة.",
  f"{f(X['codes_distinct_used'])} of {f(X['codes_distinct_inventory'])}; {f(len(X['codes_unused']))} codes never appear on a sentence.",
  'أن عدم الاستخدام لا يعني خطأً في المخزون؛ قد تكون الجمل التي تستدعيها خارج عينة الاتفاق.',
  'That non-use is not an inventory error; the sentences that would trigger them may sit outside the agreement sample.',
  f"{f(len(X['codes_unused']))} كودًا ({round(100 * len(X['codes_unused']) / X['codes_distinct_inventory'], 2)}% من المخزون) لا يظهر أبدًا. هذا يعني أن التغطية اللغوية للمجموعة أضيق من دليل الوسم الكامل.",
  f"{f(len(X['codes_unused']))} codes ({round(100 * len(X['codes_unused']) / X['codes_distinct_inventory'], 2)}% of the inventory) never appear. The set's linguistic coverage is narrower than the full guideline.")

A('A45', 'reasons', 'أكواد «أخرى» بلا مستوى', 'Other-codes with no level',
  [('x.codes_other_suffix', 'أكواد بصيغة -O', 'codes ending -O', f(X['codes_other_suffix'])), ('x.codes_no_level', 'أكواد بمستوى فارغ', 'inventory codes with null level', f(X['codes_no_level']))],
  f"{f(X['codes_other_suffix'])} استخدامًا لأكواد تنتهي بـ-O، و{f(X['codes_no_level'])} كودًا في المخزون مستواه فارغ.",
  f"{f(X['codes_other_suffix'])} uses of codes ending in -O and {f(X['codes_no_level'])} inventory codes with a null level.",
  'أن كود -O يعني «سبب آخر غير مدرج»، وأنه لا ينتمي إلى مستوى محدد في الدليل.',
  'That an -O code means "another reason not listed" and belongs to no specific guideline level.',
  f"{f(X['codes_other_suffix'])} استخدامًا لأسباب خارج القائمة المرقمة. أي تحليل يربط الكود بمستواه يجب أن يستثني هذه الفئة، وإلا نسبتُها إلى المستوى صفر خطأً.",
  f"{f(X['codes_other_suffix'])} uses of reasons outside the numbered list. Any analysis linking a code to its level must exclude this class, or it would attribute them to level zero.")

A('A47', 'reasons', 'الإملاء بأقل عدد أكواد', 'Spelling has the fewest codes',
  [('a47.sp', 'أكواد الإملاء', 'spelling codes', '7'), ('a47.voc', 'أكواد المفردات', 'vocabulary codes', '46')],
  f"7 أكواد إملاء مقابل 46 كود مفردات في المخزون ({f(X['codes_distinct_inventory'])} كودًا إجمالًا).",
  f"7 spelling codes against 46 vocabulary codes in the inventory ({f(X['codes_distinct_inventory'])} in total).",
  'أن عدد الأكواد يعكس تفصيل الدليل لكل بُعد، وأن قلة الأكواد تعني وصفًا أخشن لا أهمية أقل.',
  'That code counts mirror how finely the guideline splits each dimension; fewer codes mean coarser description, not lower importance.',
  f"الفارق بين 7 أكواد إملاء و46 كود مفردات ({round(46 / 7, 2)} ضعفًا) يفسر جزئيًا لماذا تبدو المفردات مهيمنة في أي حساب يعتمد على عدد الأكواد بدل عدد الجمل.",
  f"The gap between 7 spelling codes and 46 vocabulary codes ({round(46 / 7, 2)} times) partly explains why vocabulary dominates any count based on codes rather than sentences.")

A('A48', 'reasons', 'أكثر الأسباب في المستوى 12', 'The most cited reason at level 12',
  [('a48.code', 'الكود', 'code', 'V12-1'), ('a48.n', 'مرات', 'times', f(TOP['V12-1']['n'])), ('a48.share', 'من جمل المستوى 12 (%)', 'of level-12 sentences (%)', f(round(100 * TOP['V12-1']['n'] / LC['12'], 2)))],
  f"{f(TOP['V12-1']['n'])} ÷ {f(LC['12'])} × 100 = {100 * TOP['V12-1']['n'] / LC['12']:,.2f}%.",
  f"{f(TOP['V12-1']['n'])} ÷ {f(LC['12'])} × 100 = {100 * TOP['V12-1']['n'] / LC['12']:,.2f}%.",
  'أن الكود V12-1 يخص المستوى 12 وأنه لا يظهر إلا على جمل في ذلك المستوى.',
  'That code V12-1 belongs to level 12 and appears only on sentences at that level.',
  f"{f(TOP['V12-1']['n'])} جملة من {f(LC['12'])} في المستوى 12 تحمل الكود V12-1 أي {round(100 * TOP['V12-1']['n'] / LC['12'], 2)}% منه. المستوى 12 مفسَّر في معظمه بسبب واحد محدد.",
  f"{f(TOP['V12-1']['n'])} of the {f(LC['12'])} level-12 sentences carry code V12-1, {round(100 * TOP['V12-1']['n'] / LC['12'], 2)}% of the level. Level 12 is explained mostly by one specific reason.")

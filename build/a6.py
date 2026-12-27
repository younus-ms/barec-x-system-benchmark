from an import A, S, X, D, C, BD, f, pc
SP = D['split_n']
LBS = D['level_counts_by_split']
def rng(sp):
    ks = [int(k) for k, v in LBS[sp].items() if v > 0]
    return min(ks), max(ks)

A('A85', 'split', 'أحجام التقسيمات الثلاثة', 'The three split sizes',
  [('d.split_n.train', 'تدريب', 'train', f(SP['train'])), ('d.split_n.validation', 'تحقق', 'validation', f(SP['validation'])), ('d.split_n.test', 'اختبار', 'test', f(SP['test']))],
  f"{f(SP['train'])} + {f(SP['validation'])} + {f(SP['test'])} = {f(D['n'])} مستندًا.",
  f"{f(SP['train'])} + {f(SP['validation'])} + {f(SP['test'])} = {f(D['n'])} documents.",
  'أن التقسيمات منشورة في ثلاثة ملفات منفصلة وأنها لا تتقاطع (تحققنا من المعرّف والنص).',
  'That the splits are published as three files and do not overlap (checked by ID and text).',
  f"التدريب {f(SP['train'])} والتحقق {f(SP['validation'])} والاختبار {f(SP['test'])}. مجموعة الاختبار صغيرة ({f(SP['test'])} مستندًا) فأي دقة عليها تتقلب بسهولة بفارق مستندات قليلة.",
  f"Train {f(SP['train'])}, validation {f(SP['validation'])}, test {f(SP['test'])}. The test set is small ({f(SP['test'])} documents), so its accuracy swings on a handful of documents.")

A('A86', 'split', 'الانحراف عن 80/10/10', 'Deviation from 80/10/10',
  [('a86.train', 'تدريب (%)', 'train (%)', f(D['split_share']['train'])), ('a86.dev', 'انحراف التدريب', 'train deviation', f(D['split_dev_vs_target']['train'])), ('a86.test', 'انحراف الاختبار', 'test deviation', f(D['split_dev_vs_target']['test']))],
  f"التدريب {f(D['split_share']['train'])}% بدل 80% (انحراف {f(D['split_dev_vs_target']['train'])} نقطة)، والاختبار {f(D['split_share']['test'])}% بدل 10% ({f(D['split_dev_vs_target']['test'])} نقطة).",
  f"train {f(D['split_share']['train'])}% instead of 80% (deviation {f(D['split_dev_vs_target']['train'])} points), test {f(D['split_share']['test'])}% instead of 10% ({f(D['split_dev_vs_target']['test'])} points).",
  'أن 80/10/10 هي النسب المعلنة في بطاقة البيانات، وأن الانحراف محسوب على المستندات.',
  'That 80/10/10 is the ratio declared in the dataset card and the deviation is computed on documents.',
  f"النسب قريبة من المعلنة بانحراف أقل من نقطة مئوية واحدة. الادعاء «80/10/10» صحيح تقريبًا لا بالضبط، وهذا فرق يستحق الذكر لا التصحيح الصامت.",
  f"The ratios are within one percentage point of the declared 80/10/10. The claim is approximately right rather than exact, a difference worth stating, not silently correcting.")

A('A87', 'split', 'هل التقسيم متوازن في المستويات؟', 'Are the splits balanced across levels?',
  [('d.chi2_level_split', 'كاي مربع', 'chi-square', f(D['chi2_level_split'])), ('d.chi2_df', 'درجات الحرية', 'degrees of freedom', f(D['chi2_df']))],
  f"كاي مربع = {f(D['chi2_level_split'])} بدرجات حرية {f(D['chi2_df'])} (المستويات الحاضرة ناقص واحد × التقسيمات ناقص واحد).",
  f"chi-square = {f(D['chi2_level_split'])} on {f(D['chi2_df'])} degrees of freedom (levels present minus one × splits minus one).",
  'أن كاي مربع يقيس استقلال المستوى عن التقسيم، وأن القيم المتوقعة صغيرة في المستويات النادرة فتضعف الحساسية.',
  'That chi-square tests independence of level and split, and expected counts in rare levels are small, weakening sensitivity.',
  f"القيمة {f(D['chi2_level_split'])} أقل من الحد الحرج التقريبي 38.9 عند 26 درجة حرية ومستوى 5%، فلا دليل على اختلال توازن المستويات بين التقسيمات. الادعاء «متوازنة» يصمد إحصائيًا.",
  f"The value {f(D['chi2_level_split'])} is below the approximate critical value of 38.9 for 26 degrees of freedom at 5%, so there is no evidence of level imbalance across splits. The claim of balance holds statistically.")

A('A88', 'split', 'متوسط المستوى في كل تقسيم', 'Mean level per split',
  [('a88.train', 'تدريب', 'train', f(D['mean_level_by_split']['train'])), ('a88.dev', 'تحقق', 'validation', f(D['mean_level_by_split']['validation'])), ('a88.test', 'اختبار', 'test', f(D['mean_level_by_split']['test']))],
  f"التدريب {f(D['mean_level_by_split']['train'])}، التحقق {f(D['mean_level_by_split']['validation'])}، الاختبار {f(D['mean_level_by_split']['test'])}.",
  f"train {f(D['mean_level_by_split']['train'])}, validation {f(D['mean_level_by_split']['validation'])}, test {f(D['mean_level_by_split']['test'])}.",
  'أن المتوسط غير مرجح بعدد المستندات في كل تقسيم، بل متوسط بسيط داخله.',
  'That each mean is simple within its split, not weighted across splits.',
  f"الفروق بين التقسيمات صغيرة (أقل من مستوى واحد). أي فرق في أداء نموذج بين التدريب والاختبار لا يمكن تفسيره بصعوبة المستندات.",
  f"Differences across splits are small (under one level). A model's train-test gap cannot be explained by document difficulty.")

A('A89', 'split', 'مدى المستويات في الاختبار', 'The level range in the test set',
  [('a89.lo', 'أدنى مستوى', 'lowest level', f(rng('test')[0])), ('a89.hi', 'أعلى مستوى', 'highest level', f(rng('test')[1])), ('a89.n', 'مستندات', 'documents', f(SP['test']))],
  f"مدى مستويات الاختبار {rng('test')[0]}-{rng('test')[1]} على {f(SP['test'])} مستندًا.",
  f"test levels span {rng('test')[0]}-{rng('test')[1]} over {f(SP['test'])} documents.",
  'أن المدى يعني أدنى وأعلى مستوى ظاهر، لا توزيعًا متساويًا بينهما.',
  'That a range is the lowest and highest level present, not an even spread between them.',
  f"الاختبار يبدأ من المستوى {rng('test')[0]} ولا يحتوي مستويات أدنى. تقييم نموذج على هذا الاختبار يقيس النصوص المتقدمة فقط، والنتيجة لا تنطبق على القراءة المدرسية.",
  f"The test set starts at level {rng('test')[0]} with nothing below. Scoring a model on it measures advanced text only; the result says nothing about school-level reading.")

A('A90', 'split', 'فئات القراءة في التقسيمات', 'Readership classes across splits',
  [('a90.train', 'تأسيسي في التدريب (%)', 'foundational in train (%)', f(D['split_class_share']['train']['Foundational'])), ('a90.test', 'تأسيسي في الاختبار (%)', 'foundational in test (%)', f(D['split_class_share']['test']['Foundational'])), ('a90.spec', 'تخصصي في الاختبار (%)', 'specialized in test (%)', f(D['split_class_share']['test']['Specialized']))],
  f"نصيب التأسيسي {f(D['split_class_share']['train']['Foundational'])}% في التدريب و{f(D['split_class_share']['test']['Foundational'])}% في الاختبار.",
  f"foundational is {f(D['split_class_share']['train']['Foundational'])}% of train and {f(D['split_class_share']['test']['Foundational'])}% of test.",
  'أن النسب محسوبة داخل كل تقسيم على حدة، لا على المدونة كلها.',
  'That shares are computed inside each split, not over the whole corpus.',
  f"الفئات موزعة توزيعًا متقاربًا بين التقسيمات مع ميل بسيط لمزيد من التخصصي في الاختبار ({f(D['split_class_share']['test']['Specialized'])}% مقابل {f(D['split_class_share']['train']['Specialized'])}% في التدريب).",
  f"Classes are distributed similarly across splits with a slight lean toward specialized in test ({f(D['split_class_share']['test']['Specialized'])}% against {f(D['split_class_share']['train']['Specialized'])}% in train).")

A('A91', 'split', 'مصادر في تقسيم واحد فقط', 'Sources in one split only',
  [('a91.n', 'عدد المصادر', 'sources', f(len(D['sources_single_split']))), ('a91.list', 'أمثلة', 'examples', ', '.join(D['sources_single_split'][:4]))],
  f"{f(len(D['sources_single_split']))} مصدرًا من {f(D['n_sources'])} يظهر في تقسيم واحد فقط.",
  f"{f(len(D['sources_single_split']))} of {f(D['n_sources'])} sources appear in only one split.",
  'أن الظهور في تقسيم واحد يشمل مصادر صغيرة العدد قد لا تتسع لتقسيم ثلاثة.',
  'That single-split appearance includes tiny sources that cannot fill three splits.',
  f"{f(len(D['sources_single_split']))} مصدرًا محصور في تقسيم واحد، منها «{D['sources_single_split'][0]}». التقسيم متوازن في المستويات لكنه ليس متوازنًا في المصادر، فالنموذج قد يحفظ أسلوب مصدر بدل أن يتعلم الصعوبة.",
  f"{f(len(D['sources_single_split']))} sources are confined to one split, including \"{D['sources_single_split'][0]}\". The splits are balanced in levels but not in sources, so a model can memorise a source's style instead of learning difficulty.")

A('A92', 'split', 'مصادر غائبة عن الاختبار', 'Sources absent from the test set',
  [('a92.n', 'مصادر بلا اختبار', 'sources without test docs', f(len(D['sources_missing_test']))), ('a92.share', 'من المصادر (%)', 'of sources (%)', f(round(100 * len(D['sources_missing_test']) / D['n_sources'], 2)))],
  f"{f(len(D['sources_missing_test']))} ÷ {f(D['n_sources'])} × 100 = {100 * len(D['sources_missing_test']) / D['n_sources']:,.2f}%.",
  f"{f(len(D['sources_missing_test']))} ÷ {f(D['n_sources'])} × 100 = {100 * len(D['sources_missing_test']) / D['n_sources']:,.2f}%.",
  'أن الغياب عن الاختبار يعني صفر مستندات لا مستندات قليلة.',
  'That absence from test means zero documents, not few.',
  f"{f(len(D['sources_missing_test']))} مصدرًا ({round(100 * len(D['sources_missing_test']) / D['n_sources'], 2)}%) بلا أي مستند اختبار. منها الحديث والقرآن والترجمة، أي نطاقات لغوية كاملة لا تُقاس في الاختبار.",
  f"{f(len(D['sources_missing_test']))} sources ({round(100 * len(D['sources_missing_test']) / D['n_sources'], 2)}%) have no test document, among them Hadith and Quran text. Whole linguistic ranges go unmeasured at test time.")

A('A93', 'split', 'أصغر عينات الاختبار', 'The thinnest test cells',
  [('a93.n', 'مستندات الاختبار', 'test documents', f(SP['test'])), ('a93.levels', 'مستويات فيه', 'levels present', f(sum(1 for v in LBS['test'].values() if v > 0)))],
  f"{f(SP['test'])} مستندًا موزعة على {sum(1 for v in LBS['test'].values() if v > 0)} مستوى؛ متوسط {SP['test'] / max(1, sum(1 for v in LBS['test'].values() if v > 0)):,.2f} مستندًا للمستوى.",
  f"{f(SP['test'])} documents across {sum(1 for v in LBS['test'].values() if v > 0)} levels; {SP['test'] / max(1, sum(1 for v in LBS['test'].values() if v > 0)):,.2f} documents per level on average.",
  'أن التوزيع غير متساوٍ داخل الاختبار، فبعض المستويات فيه مستند أو مستندان.',
  'That the spread inside the test set is uneven; some levels hold one or two documents.',
  f"متوسط {SP['test'] / max(1, sum(1 for v in LBS['test'].values() if v > 0)):,.2f} مستند لكل مستوى في الاختبار يعني أن دقة مستوى واحد قد تتحدد بمستند واحد. أي مقارنة بين نموذجين على مستوى معين في الاختبار غير موثوقة.",
  f"An average of {SP['test'] / max(1, sum(1 for v in LBS['test'].values() if v > 0)):,.2f} documents per level means a single level's accuracy can rest on one document. Per-level model comparisons on this test set are unreliable.")

A('A94', 'split', 'كم من بارك-إكس يقع في مستندات الاختبار', 'How much of BAREC-X sits inside test documents',
  [('c.overlap_by_split.test', 'جمل في مستندات الاختبار', 'sentences in test documents', f(C['overlap_by_split']['test'])), ('c.overlap_by_split.train', 'في التدريب', 'in train', f(C['overlap_by_split']['train']))],
  f"مستندات الاختبار تحتوي {f(C['overlap_by_split']['test'])} جملة من بارك-إكس، والتدريب {f(C['overlap_by_split']['train'])}.",
  f"test documents contain {f(C['overlap_by_split']['test'])} BAREC-X sentences, train {f(C['overlap_by_split']['train'])}.",
  'أن العدّ يحسب كل ظهور، فالجملة الواحدة قد تظهر في أكثر من مستند.',
  'That the count is per appearance, so one sentence can appear in several documents.',
  f"{f(C['overlap_by_split']['test'])} جملة من مجموعة الشرح تقع داخل مستندات اختبار المسابقة. من يستخدم بارك-إكس للتدريب والمسابقة للاختبار سيتدرب على نص موجود في اختباره.",
  f"{f(C['overlap_by_split']['test'])} explanation-set sentences sit inside shared-task test documents. Training on BAREC-X while testing on the shared task means training on text that appears in the test.")

A('A95', 'cross', 'فرق المستوى بين المجموعتين', 'The level gap between the two corpora',
  [('c.mean_diff', 'فرق المتوسطات', 'mean gap', f(C['mean_diff'])), ('x.mean_level', 'بارك-إكس', 'BAREC-X', f(X['mean_level'])), ('d.mean_level', 'المدونة', 'documents', f(D['mean_level']))],
  f"{f(D['mean_level'])} − {f(X['mean_level'])} = {D['mean_level'] - X['mean_level']:,.3f} مستوى.",
  f"{f(D['mean_level'])} − {f(X['mean_level'])} = {D['mean_level'] - X['mean_level']:,.3f} levels.",
  'أن المجموعتين تستخدمان السلم نفسه (1-19)، فالمقارنة المباشرة مشروعة.',
  'That both use the same 1-19 ladder, so a direct comparison is legitimate.',
  f"المدونة أعلى بـ{f(C['mean_diff'])} مستوى من مجموعة الشرح. هذا ليس اختلافًا في الوسم بل في الوحدة: جملة معزولة مقابل نص كامل بمستواه الأصعب.",
  f"The corpus sits {f(C['mean_diff'])} levels above the explanation set. That is a difference of unit, not of labelling: an isolated sentence against a whole text labelled by its hardest sentence.")

A('A97', 'cross', 'المستويات الدنيا', 'The low levels',
  [('c.x_share_low', 'بارك-إكس ≤9 (%)', 'BAREC-X ≤9 (%)', f(C['x_share_low'])), ('c.d_share_low', 'المدونة ≤9 (%)', 'corpus ≤9 (%)', f(C['d_share_low'])), ('a97.ratio', 'النسبة', 'ratio', f(round(C['x_share_low'] / max(C['d_share_low'], 0.01), 1)))],
  f"{f(C['x_share_low'])}% ÷ {f(C['d_share_low'])}% = {C['x_share_low'] / max(C['d_share_low'], 0.01):,.1f} ضعفًا.",
  f"{f(C['x_share_low'])}% ÷ {f(C['d_share_low'])}% = {C['x_share_low'] / max(C['d_share_low'], 0.01):,.1f} times.",
  'أن العتبة 9 هي نهاية المرحلة الابتدائية في سلم بارك.',
  'That level 9 marks the end of primary schooling on the BAREC ladder.',
  f"المستويات 9 أو أقل تمثل {f(C['x_share_low'])}% من جمل بارك-إكس و{f(C['d_share_low'])}% فقط من مستندات المدونة. المادتان لا تخدم نفس القارئ إطلاقًا.",
  f"Levels 9 or below make up {f(C['x_share_low'])}% of BAREC-X sentences and only {f(C['d_share_low'])}% of corpus documents. The two sets do not serve the same reader at all.")

A('A98', 'cross', 'المستويات العليا', 'The high levels',
  [('c.x_share_high', 'بارك-إكس ≥16 (%)', 'BAREC-X ≥16 (%)', f(C['x_share_high'])), ('c.d_share_high', 'المدونة ≥16 (%)', 'corpus ≥16 (%)', f(C['d_share_high']))],
  f"{f(C['d_share_high'])}% ÷ {f(C['x_share_high'])}% = {C['d_share_high'] / C['x_share_high']:,.2f} ضعفًا.",
  f"{f(C['d_share_high'])}% ÷ {f(C['x_share_high'])}% = {C['d_share_high'] / C['x_share_high']:,.2f} times.",
  'أن المستويات 16-19 هي أعلى السلم (جامعي متقدم وما فوق).',
  'That levels 16-19 are the top of the ladder (advanced university and above).',
  f"المدونة تضاعف نصيب المستويات العليا {f(round(C['d_share_high'] / C['x_share_high'], 2))} مرة مقارنة ببارك-إكس ({f(C['d_share_high'])}% مقابل {f(C['x_share_high'])}%). المدونة مادة متقدمة، ومجموعة الشرح عينة متوازنة قصدًا.",
  f"The corpus carries {f(round(C['d_share_high'] / C['x_share_high'], 2))} times the share of top levels that BAREC-X does ({f(C['d_share_high'])}% against {f(C['x_share_high'])}%). The corpus is advanced material; the explanation set is a deliberately balanced sample.")

A('A100', 'cross', 'التداخل النصي بين المجموعتين', 'The textual overlap',
  [('c.overlap_sentences', 'جمل بارك-إكس في المدونة', 'BAREC-X sentences found in documents', f(C['overlap_sentences'])), ('c.overlap_share', 'النصيب (%)', 'share (%)', f(C['overlap_share'])), ('x.distinct_sentences', 'الجمل الفريدة', 'distinct sentences', f(X['distinct_sentences']))],
  f"{f(C['overlap_sentences'])} ÷ {f(X['distinct_sentences'])} × 100 = {100 * C['overlap_sentences'] / X['distinct_sentences']:,.2f}%.",
  f"{f(C['overlap_sentences'])} ÷ {f(X['distinct_sentences'])} × 100 = {100 * C['overlap_sentences'] / X['distinct_sentences']:,.2f}%.",
  'أن المطابقة نصية حرفية بعد حذف المسافات الطرفية، وأن الجمل القصيرة جدًا قد تُطابق بالصدفة.',
  'That matching is exact after trimming, and very short sentences can match by chance.',
  f"{f(C['overlap_sentences'])} جملة ({f(C['overlap_share'])}%) من مجموعة الشرح موجودة حرفيًا في المدونة. المجموعتان ليستا مستقلتين: بارك-إكس عينة مشروحة من النص نفسه.",
  f"{f(C['overlap_sentences'])} sentences ({f(C['overlap_share'])}%) of the explanation set appear verbatim in the corpus. The two are not independent: BAREC-X is an explained sample of the same text.")

A('A101', 'cross', 'كم مستندًا يحتوي جملة مشروحة', 'How many documents contain an explained sentence',
  [('c.docs_with_overlap', 'مستندات', 'documents', f(C['docs_with_overlap'])), ('c.docs_with_overlap_share', 'النصيب (%)', 'share (%)', f(C['docs_with_overlap_share']))],
  pc(C['docs_with_overlap'], D['n'])[0],
  pc(C['docs_with_overlap'], D['n'])[0],
  'أن المستند يُعد مرة واحدة مهما احتوى من جمل مشروحة.',
  'That a document counts once however many explained sentences it holds.',
  f"{f(C['docs_with_overlap'])} مستندًا ({f(C['docs_with_overlap_share'])}%) تحمل جملة مشروحة واحدة على الأقل. أكثر من نصف المدونة موصول بمجموعة الشرح.",
  f"{f(C['docs_with_overlap'])} documents ({f(C['docs_with_overlap_share'])}%) hold at least one explained sentence. More than half the corpus connects to the explanation set.")

A('A102', 'cross', 'اختبار قاعدة «أصعب جملة»', 'Testing the hardest-sentence rule',
  [('c.multi_hit_n', 'مستندات فيها جملتان مشروحتان أو أكثر', 'documents with 2+ explained sentences', f(C['multi_hit_n'])), ('c.doc_eq_max', 'مستوى المستند = أصعبها', 'document level equals the hardest', f(C['doc_eq_max'])), ('c.doc_eq_max_share', 'النصيب (%)', 'share (%)', f(C['doc_eq_max_share']))],
  f"{f(C['doc_eq_max'])} ÷ {f(C['multi_hit_n'])} × 100 = {100 * C['doc_eq_max'] / C['multi_hit_n']:,.2f}%.",
  f"{f(C['doc_eq_max'])} ÷ {f(C['multi_hit_n'])} × 100 = {100 * C['doc_eq_max'] / C['multi_hit_n']:,.2f}%.",
  'أننا نختبر القاعدة على الجمل المشروحة فقط، وهي جزء من جمل كل مستند لا كلها.',
  'That the rule is tested only on explained sentences, a subset of each document\'s sentences.',
  f"في {f(C['doc_eq_max'])} مستندًا فقط ({f(C['doc_eq_max_share'])}%) يطابق مستوى المستند أصعب جملة مشروحة فيه. القاعدة لا تُثبت من هذه البيانات وحدها، لأن الجمل غير المشروحة قد تكون أصعب.",
  f"In only {f(C['doc_eq_max'])} documents ({f(C['doc_eq_max_share'])}%) does the document level equal its hardest explained sentence. The rule cannot be confirmed from this data alone, since unlabelled sentences may be harder.")

A('A103', 'cross', 'مستوى المستند لا يقل عن أصعب جملة', 'The document level never drops below the hardest sentence',
  [('c.doc_below_max', 'مستندات مستواها أقل', 'documents below the hardest', f(C['doc_below_max'])), ('c.doc_above_max', 'مستندات مستواها أعلى', 'documents above the hardest', f(C['doc_above_max']))],
  f"من {f(C['multi_hit_n'])} مستندًا: {f(C['doc_below_max'])} مستواها أقل من أصعب جملة، و{f(C['doc_above_max'])} أعلى.",
  f"of {f(C['multi_hit_n'])} documents: {f(C['doc_below_max'])} sit below their hardest sentence and {f(C['doc_above_max'])} above.",
  'أن «أصعب جملة مشروحة» هو أعلى مستوى بين جمل بارك-إكس الموجودة في المستند.',
  'That "hardest explained sentence" is the highest BAREC-X level found inside the document.',
  f"لا يوجد مستند واحد مستواه أقل من أصعب جملة فيه ({f(C['doc_below_max'])} من {f(C['multi_hit_n'])}). هذا يتوافق مع قاعدة «أصعب جملة» لكنه لا يثبتها، لأن التوافق يمكن أن يأتي من قاعدة أعلى مثل «متوسط أعلى الجمل».",
  f"Not one document sits below its hardest sentence ({f(C['doc_below_max'])} of {f(C['multi_hit_n'])}). That is consistent with the hardest-sentence rule but does not prove it, since a stricter rule would produce the same pattern.")

A('A104', 'cross', 'كم يعلو المستند على أصعب جملة', 'How far documents sit above their hardest sentence',
  [('c.level_gap_mean', 'متوسط الفرق', 'mean gap (levels)', f(C['level_gap_mean'])), ('c.doc_above_max', 'مستندات أعلى', 'documents above', f(C['doc_above_max']))],
  f"متوسط (مستوى المستند − أصعب جملة مشروحة) = {f(C['level_gap_mean'])} مستوى على {f(C['multi_hit_n'])} مستندًا.",
  f"mean of (document level − hardest explained sentence) = {f(C['level_gap_mean'])} levels over {f(C['multi_hit_n'])} documents.",
  'أن الفرق موجب بالضرورة هنا لأن الجمل المشروحة عينة، والجمل غير المشروحة قد ترفع المستوى.',
  'That the gap is necessarily positive here because explained sentences are a sample; unlabelled ones can raise the level.',
  f"المستند يعلو {f(C['level_gap_mean'])} مستوى في المتوسط على أصعب جملة مشروحة فيه. هذا يقدّر كمية الصعوبة غير المرئية في بارك-إكس: الشرح يغطي جزءًا فقط من النص.",
  f"Documents sit {f(C['level_gap_mean'])} levels above their hardest explained sentence on average. That estimates how much difficulty is invisible in BAREC-X: the explanations cover only part of the text.")

A('A105', 'cross', 'فرق وحدة القياس', 'A difference of unit',
  [('c.ratio_words', 'نسبة الطول', 'length ratio', f(C['ratio_words'])), ('x.words_mean', 'جملة بارك-إكس', 'BAREC-X sentence', f(X['words_mean'])), ('d.words_mean', 'مستند المدونة', 'corpus document', f(D['words_mean']))],
  f"{f(D['words_mean'])} ÷ {f(X['words_mean'])} = {D['words_mean'] / X['words_mean']:,.2f}.",
  f"{f(D['words_mean'])} ÷ {f(X['words_mean'])} = {D['words_mean'] / X['words_mean']:,.2f}.",
  'أن المقارنة بين متوسط طول الجملة ومتوسط طول المستند تقارن وحدتين مختلفتين.',
  'That comparing mean sentence length with mean document length compares two different units.',
  f"المستند أطول من الجملة {f(round(C['ratio_words'], 1))} مرة. أي مقارنة مستوى بين المجموعتين يجب أن تذكر هذه الوحدة، وإلا بدت المدونة «أصعب» لمجرد أنها نصوص كاملة.",
  f"A document is {f(round(C['ratio_words'], 1))} times longer than a sentence. Any level comparison between the two must state this, or the corpus looks \"harder\" merely for holding whole texts.")

A('A106', 'cross', 'مجموع المادتين', 'Both corpora together',
  [('c.total_words_both', 'إجمالي الكلمات', 'total words', f(C['total_words_both'])), ('x.words_total', 'بارك-إكس', 'BAREC-X', f(X['words_total'])), ('d.words_total', 'المدونة', 'corpus', f(D['words_total']))],
  f"{f(X['words_total'])} + {f(D['words_total'])} = {f(C['total_words_both'])} كلمة.",
  f"{f(X['words_total'])} + {f(D['words_total'])} = {f(C['total_words_both'])} words.",
  'أن مجموع الكلمات يستخدم حقل المصدر للمدونة والعدّ المباشر لبارك-إكس.',
  'That the total uses the published field for the corpus and a direct count for BAREC-X.',
  f"المجموعتان معًا {f(C['total_words_both'])} كلمة، منها {f(round(100 * D['words_total'] / C['total_words_both'], 2))}% في المدونة. المادة النصية في هذه الدراسة كلها نحو مليون كلمة.",
  f"Together they hold {f(C['total_words_both'])} words, {f(round(100 * D['words_total'] / C['total_words_both'], 2))}% of it in the corpus. All the text in this study is about one million words.")

A('A107', 'cross', 'ما تغطيه إحداهما ولا تغطيه الأخرى', 'What one covers and the other does not',
  [('c.x_levels_absent_in_d', 'مستويات في بارك-إكس فقط', 'levels only in BAREC-X', ', '.join(map(str, C['x_levels_absent_in_d']))), ('c.d_levels_absent_in_x', 'مستويات في المدونة فقط', 'levels only in the corpus', ', '.join(map(str, C['d_levels_absent_in_x'])) if C['d_levels_absent_in_x'] else 'لا شيء / none')],
  f"مستويات موجودة في بارك-إكس وغائبة عن المدونة: {', '.join(map(str, C['x_levels_absent_in_d']))}.",
  f"levels present in BAREC-X and absent from the corpus: {', '.join(map(str, C['x_levels_absent_in_d']))}.",
  'أن الغياب محسوب على المستويات الظاهرة في الملفات المنشورة.',
  'That absence is computed on levels visible in the published files.',
  f"بارك-إكس يغطي المستويات {', '.join(map(str, C['x_levels_absent_in_d']))} والمدونة لا تغطيها إطلاقًا. من يريد تغطية السلم كاملًا يحتاج المجموعتين معًا لا واحدة منهما.",
  f"BAREC-X covers levels {', '.join(map(str, C['x_levels_absent_in_d']))} that the corpus does not reach at all. Covering the ladder needs both sets, not either one.")

A('A108', 'cross', 'أي مجموعة تصلح لأي سؤال', 'Which set answers which question',
  [('x.n', 'جمل مشروحة', 'explained sentences', f(X['n'])), ('d.n', 'مستندات موسومة', 'labelled documents', f(D['n']))],
  f"{f(X['n'])} جملة بأسباب مقابل {f(D['n'])} مستندًا بمستوى واحد لكل مستند.",
  f"{f(X['n'])} sentences with reasons against {f(D['n'])} documents with one level each.",
  'أن كل مجموعة صُممت لسؤال مختلف، وأن الجمع بينهما لا يعني أنهما قابلتان للتبادل.',
  'That each set was designed for a different question and combining them does not make them interchangeable.',
  f"بارك-إكس يجيب «لماذا هذه الجملة صعبة»، والمدونة تجيب «كم يصعب هذا النص». استخدام إحداهما للإجابة عن سؤال الأخرى هو أكثر خطأ متوقع في هذه البيانات.",
  f"BAREC-X answers \"why is this sentence hard\"; the corpus answers \"how hard is this text\". Using one to answer the other's question is the likeliest mistake with this data.")

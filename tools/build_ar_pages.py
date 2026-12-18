"""Builds the real Arabic pages: /ar/ (home) and /ar/service/<slug>/ (one per service).

Run from the repo root:  PYTHONPATH=tools python3 tools/build_ar_pages.py
ALL ARABIC TEXT HERE IS NEW: Claude's translation of the French pages (December 2026),
to be re-read by an Arabic-speaking member of MG Expert. Google indexes these pages,
unlike the Google Translate version, so the site can appear in Arabic searches.
"""
import json, os, re, urllib.parse
from build_service_pages import S, SITE, WA, WA_SVG, esc, dim

IG = 'https://www.instagram.com/mg_expert_service/'
PHONE = '<bdi dir="ltr">+212 665-378868</bdi>'

AR = {
 'femme-de-menage': dict(name='عاملة نظافة منزلية', short='عاملة النظافة',
  title='عاملة نظافة منزلية (خادمة) في الدار البيضاء وكل المغرب | MG Expert',
  desc='عاملات نظافة منزلية مؤهلات وموثوقات في الدار البيضاء والرباط وطنجة وأكادير وكل المغرب: تنظيف، غسيل، كي. ملفات خلال 24 ساعة وضمان 12 شهرًا. استشارة مجانية.',
  kicker='خدمة عاملة النظافة المنزلية', tagline='خدمة موثوقة لبيت نظيف ومرتب',
  h1='عاملة نظافة منزلية في الدار البيضاء <em>وفي كل المغرب</em>', wa='أبحث عن عاملة نظافة منزلية.',
  alt='عاملة نظافة من MG Expert Service تنظف طاولة في صالون مغربي',
  intro=['في MG Expert Service، نوفر لكم <strong>عاملات نظافة مؤهلات</strong> لتنظيف منزلكم أو مقر عملكم بعناية واحترافية. يتم اختيار عاملاتنا بدقة لضمان تنظيف فعال يناسب احتياجاتكم.',
         'نوفر مجموعة واسعة من الملفات <strong>المغربية، ومن إفريقيا جنوب الصحراء، والفلبينية</strong>، لنقدم لكم خدمة متنوعة وموثوقة تلبي متطلباتكم.'],
  incl=['تنظيف وصيانة غرف المعيشة','إزالة الغبار وغسل الأسطح','العناية بالملابس: غسل، تجفيف، كي','تنظيف النوافذ والأرضيات','تعقيم وتنظيف الحمامات والمطبخ'],
  why='إيجاد عاملة نظافة موثوقة يستغرق وقتًا في الغالب. MG Expert Service تتكفل بذلك نيابة عنكم. خلال استشارة مجانية، نحدد معًا وتيرة العمل والمهام والمواعيد والسكن (مقيمة أو غير مقيمة). ثم نتحقق من مراجع كل مرشحة ونقدم لكم ملفات مناسبة، عادة خلال 24 ساعة. تلتقون بالشخص قبل الالتزام، ويحميكم ضمان التعويض لمدة 12 شهرًا.',
  faq=[('في كم من الوقت يمكنكم اقتراح عاملة نظافة؟','عادة خلال 24 ساعة بعد الاستشارة المجانية. تختلف المدة حسب معاييركم: المواعيد، المهام، اللغة، السكن.'),
       ('هل تهتم عاملة النظافة بالغسيل والكي أيضًا؟','نعم. غسل الملابس وتجفيفها وكيها من المهام المقترحة. أخبرونا بذلك خلال الاستشارة المجانية لنختار الملف المناسب.')]),
 'nounou': dict(name='مربية أطفال', short='مربية الأطفال',
  title='مربية أطفال في المنزل بالدار البيضاء وكل المغرب | MG Expert',
  desc='مربيات أطفال مؤهلات وحنونات في الدار البيضاء وكل المغرب: العناية، التنمية، الواجبات المدرسية وسلامة أطفالكم. ملفات موثوقة وضمان 12 شهرًا. استشارة مجانية.',
  kicker='خدمة مربية الأطفال', tagline='حضور حنون من أجل تفتّح طفلكم',
  h1='مربية أطفال في المنزل بالدار البيضاء <em>وفي كل المغرب</em>', wa='أبحث عن مربية أطفال.',
  alt='مربية من MG Expert Service تلعب مع الأطفال',
  intro=['في MG Expert Service، نوفر لكم <strong>مربيات أطفال مؤهلات وذوات خبرة</strong> للعناية بأطفالكم يوميًا. ترافق مربياتنا أطفالكم تربويًا وعاطفيًا، مع الحرص على راحتهم ونموهم.',
         'نضع رهن إشارتكم ملفات <strong>مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، يتم اختيارها بعناية لضمان خدمة موثوقة تناسب نمط حياتكم.'],
  incl=['العناية بنظافة الطفل (الاستحمام، الوجبات، تغيير الحفاض)','المشاركة في أنشطة التنمية والتعلم','المرافقة اليومية (القيلولة، اللعب، النزهات)','المساعدة في الواجبات المدرسية وتعلم العادات الجيدة','السلامة والمراقبة حسب سن الطفل'],
  why='ائتمان شخص على أطفالكم قرار مهم. لذلك تمر كل مربية نقدمها بمقابلات معمقة وبالتحقق من مراجعها. نأخذ بعين الاعتبار سن أطفالكم ومواعيدكم واللغات المستعملة في البيت وعاداتكم التربوية. تتحدثون مع عدة ملفات قبل الاختيار، وتستفيد المربية من فترة اندماج داخل أسرتكم، ونبقى رهن إشارتكم 7 أيام في الأسبوع مع ضمان تعويض لمدة 12 شهرًا.',
  faq=[('هل يمكنني لقاء المربية قبل الالتزام؟','نعم. نقدم لكم عدة ملفات ويمكنكم الحديث مع كل واحدة قبل الاختيار، ثم تستفيد المربية من فترة اندماج.'),
       ('هل لديكم مربيات يتحدثن الفرنسية أو الإنجليزية؟','ملفاتنا مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية. أخبرونا باللغات المطلوبة خلال الاستشارة المجانية، وسنقدم لكم الملفات المناسبة.')]),
 'baby-sitter': dict(name='جليسة أطفال', short='جليسة الأطفال',
  title='جليسة أطفال في الدار البيضاء وكل المغرب | MG Expert Service',
  desc='جليسة أطفال مؤهلة في الدار البيضاء وكل المغرب لرعاية أطفالكم بانتظام: بعد المدرسة، في المساء أو نهاية الأسبوع. ملفات موثوقة وضمان 12 شهرًا.',
  kicker='خدمة جليسة الأطفال', tagline='رعاية منتظمة لأطفالكم أثناء غيابكم',
  h1='جليسة أطفال في الدار البيضاء <em>وفي كل المغرب</em>', wa='أبحث عن جليسة أطفال.',
  alt='جليسة أطفال من MG Expert Service تحمل رضيعًا بين ذراعيها',
  intro=['هل تحتاجون إلى <strong>شخص موثوق</strong> لرعاية أطفالكم بانتظام، بعد المدرسة أو في المساء أو نهاية الأسبوع؟ توفر لكم MG Expert Service <strong>جليسات أطفال مؤهلات وذوات خبرة</strong> للسهر على أطفالكم بأمان.',
         'جليساتنا من ملفات <strong>مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، يتم اختيارهن لجديتهن وقدرتهن على التكيف مع احتياجات الأسر.'],
  incl=['المراقبة والمرافقة في غياب الوالدين','ألعاب وأنشطة مناسبة لسن الطفل','تحضير الوجبات ووقت النوم بهدوء','المساعدة في الواجبات المدرسية عند الحاجة','سلامة الأطفال وراحتهم'],
  why='الخروج المتأخر من العمل، الأمسيات المنتظمة، أو العمل في نهاية الأسبوع: كثير من الآباء يحتاجون إلى شخص موثوق، هو نفسه دائمًا، يعتمدون عليه أسبوعًا بعد أسبوع. تقدم لكم MG Expert Service جليسات أطفال تم التحقق من مراجعهن، معتادات على الأطفال من كل الأعمار. أخبرونا بمواعيدكم خلال الاستشارة المجانية، وسنجد الشخص المناسب مع ضمان لمدة 12 شهرًا.',
  faq=[('هل يمكن أن تعمل جليسة الأطفال في المساء أو نهاية الأسبوع فقط؟','نعم. يمكن لجليسة الأطفال العمل بدوام جزئي وبمواعيد ثابتة: بعد المدرسة أو في المساء أو نهاية الأسبوع، كل أسبوع.'),
       ('ما الفرق بين جليسة الأطفال والمربية؟','جليسة الأطفال ترعى أطفالكم بدوام جزئي وبمواعيد منتظمة أثناء غيابكم. أما المربية فتهتم بطفلكم يوميًا بدوام كامل، بما في ذلك العناية به وتنميته.')]),
 'cuisiniere': dict(name='طباخ(ة) منزلي(ة)', short='الطباخ(ة)',
  title='طباخة في المنزل بالدار البيضاء وكل المغرب | MG Expert',
  desc='طباخ أو طباخة في المنزل بالدار البيضاء وكل المغرب: وجبات متوازنة، مطبخ مغربي أو عالمي، أنظمة غذائية خاصة. ملفات موثوقة وضمان 12 شهرًا.',
  kicker='خدمة الطباخ(ة)', tagline='مطبخ لذيذ يناسب حياتكم اليومية',
  h1='طباخة في المنزل بالدار البيضاء <em>وفي كل المغرب</em>', wa='أبحث عن طباخ أو طباخة.',
  alt='طباخة من MG Expert Service تحضر وجبة في مطبخ مغربي',
  intro=['في MG Expert Service، نوفر لكم <strong>طباخين وطباخات ذوي خبرة</strong> لتحضير وجبات متنوعة ومتوازنة حسب أذواقكم ومتطلباتكم، سواء للطبخ اليومي أو لوجبات خاصة أو للمناسبات.',
         'نضع رهن إشارتكم ملفات <strong>مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، مختارة لخبرتها في الطبخ وموثوقيتها.'],
  incl=['إعداد قوائم طعام متوازنة حسب تفضيلاتكم','تحضير الوجبات اليومية أو للمناسبات الخاصة','طبخ يناسب الأنظمة الغذائية الخاصة (حمية، نباتي، حلال...)','التسوق واختيار المنتجات الغذائية','احترام صارم لقواعد النظافة وسلامة الغذاء'],
  why='مطبخ مغربي تقليدي، أطباق عالمية، وجبات للأطفال أو نظام غذائي خاص: لكل أسرة أذواقها. خلال الاستشارة المجانية، نسجل عاداتكم وعدد الوجبات والأشخاص وأنواع الطبخ التي تحبونها، ثم نقدم لكم طباخين وطباخات تناسب خبرتهم احتياجاتكم، يوميًا أو لاستقبال ضيوفكم.',
  faq=[('هل يمكن للطباخ اتباع نظام غذائي خاص؟','نعم: حمية، نباتي، حلال أو غيره. أخبرونا بذلك خلال الاستشارة المجانية لنختار ملفًا معتادًا على هذا النوع من الطبخ.'),
       ('هل يمكن للطباخ التسوق أيضًا؟','نعم. شراء المواد الغذائية واختيار المنتجات من الخدمات المقترحة.')]),
 'garde-malade': dict(name='مرافقة المرضى وكبار السن', short='مرافقة المرضى',
  title='مرافقة المرضى وكبار السن في المنزل بالدار البيضاء وكل المغرب | MG Expert',
  desc='مرافقة المرضى في المنزل بالدار البيضاء وكل المغرب لكبار السن والمرضى في فترة النقاهة وذوي الحركة المحدودة. ليلًا ونهارًا، ملفات موثوقة وضمان 12 شهرًا.',
  kicker='خدمة مرافقة المرضى', tagline='مساعدة حنونة لأحبائكم',
  h1='مرافقة المرضى وكبار السن في المنزل <em>بالدار البيضاء وكل المغرب</em>', wa='أبحث عن مرافقة للمرضى.',
  alt='مرافقة مرضى من MG Expert Service تساعد شخصًا مسنًا في المنزل',
  intro=['في MG Expert Service، نوفر لكم <strong>مرافقين ومرافقات للمرضى مؤهلين</strong> لمرافقة ومساعدة كبار السن والمرضى في فترة النقاهة وذوي الحركة المحدودة. يضمن مهنيونا متابعة دقيقة وحنونة، توفر لأحبائكم الراحة والمرافقة التي يحتاجونها يوميًا.',
         'تتكون فرقنا من <strong>ملفات مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، مختارة بعناية لجديتها وخبرتها في الرعاية والمرافقة.'],
  incl=['المساعدة في الحركات اليومية','المساعدة على الأكل والشرب','التحريك والمرافقة في التنقلات','السهر والمراقبة ليلًا ونهارًا','التحفيز والدعم المعنوي'],
  why='عندما يتقدم أحد الوالدين في السن أو يخرج من المستشفى أو يفقد استقلاليته، يجب إيجاد شخص كفء وصبور بسرعة. تساعدكم MG Expert Service على تنظيم هذه المرافقة في المنزل: حضور نهارًا أو ليلًا أو الاثنين معًا، مساعدة في الحركات اليومية ومؤانسة. نأخذ بعين الاعتبار الحالة الصحية لقريبكم وعاداته وطبعه لنقترح عليكم الملف المناسب، مع ضمان تعويض لمدة 12 شهرًا.',
  faq=[('هل توفرون مرافقة للمرضى في الليل؟','نعم. السهر والمراقبة ليلًا ونهارًا من خدماتنا. أخبرونا بالمواعيد المطلوبة خلال الاستشارة المجانية.'),
       ('هل تعوّض مرافقة المرضى الممرضة؟','لا. ترافق قريبكم في حياته اليومية (الوجبات، التنقل، الحضور، المراقبة). أما الأعمال الطبية فتبقى من اختصاص مهنيي الصحة.')]),
 'nounou-bonne': dict(name='مربية ليلية', short='المربية الليلية',
  title='مربية ليلية للأطفال في الدار البيضاء وكل المغرب | MG Expert',
  desc='مربية ليلية في الدار البيضاء وكل المغرب: رعاية أطفالكم ليلًا، مراقبة النوم، الرضّاعات والعناية الليلية. ملفات موثوقة وضمان 12 شهرًا.',
  kicker='خدمة المربية الليلية', tagline='خدمة متميزة لاحتياجاتكم الخاصة',
  h1='مربية ليلية في الدار البيضاء <em>وفي كل المغرب</em>', wa='أبحث عن مربية ليلية.',
  alt='مربية ليلية من MG Expert Service في المنزل',
  intro=['هل تحتاجون إلى <strong>مربية ليلية موثوقة وحنونة</strong>؟ توفر لكم MG Expert Service <strong>مربيات ليليات ذوات خبرة</strong> لرعاية أطفالكم ومراقبتهم ليلًا بأمان. تسهر مهنياتنا على نومهم، وتلبي احتياجاتهم، وتضمن جوًا هادئًا ومطمئنًا.',
         'نضع رهن إشارتكم ملفات <strong>مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، مختارة للطفها ويقظتها واحترافيتها.'],
  incl=['السهر على نوم الأطفال ومراقبته','تحضير الرضّاعات والعناية الليلية','الطمأنة والتهدئة عند الاستيقاظ','المساعدة على العودة إلى النوم بلطف','السلامة والراحة طوال الليل'],
  why='الليالي القصيرة ترهق الآباء، خاصة مع مولود جديد. تتولى المربية الليلية المهمة في الليل: تسهر على نوم أطفالكم وتهتم بالرضّاعات والاستيقاظ، لتتمكنوا من الراحة وأنتم مطمئنون. نتحقق من مراجع كل مرشحة ونأخذ بعين الاعتبار سن أطفالكم وعاداتهم ومواعيدكم لنقترح عليكم الملف المناسب.',
  faq=[('هل يمكن للمربية الليلية الاهتمام بمولود جديد؟','نعم. السهر على النوم وتحضير الرضّاعات والعناية الليلية والطمأنة عند الاستيقاظ من مهامها.'),
       ('ما الفرق بين المربية والمربية الليلية؟','المربية ترافق طفلكم يوميًا في النهار. أما المربية الليلية فتتولى رعاية أطفالكم ومراقبتهم خلال الليل.')]),
 'gouvernante': dict(name='مدبرة منزل', short='مدبرة المنزل',
  title='مدبرة منزل في الدار البيضاء وكل المغرب | MG Expert',
  desc='مدبرة منزل ذات خبرة في الدار البيضاء وكل المغرب: تسيير شامل للبيت، الإشراف على العاملين، الوجبات، الملابس والاستقبالات. سرية تامة وضمان 12 شهرًا.',
  kicker='خدمة مدبرة المنزل', tagline='تنظيم مثالي لبيتكم',
  h1='مدبرة منزل في الدار البيضاء <em>وفي كل المغرب</em>', wa='أبحث عن مدبرة منزل.',
  alt='مدبرة منزل من MG Expert Service في بيت مغربي',
  intro=['هل ترغبون في <strong>تسيير شامل وفعال لبيتكم</strong>؟ تضع MG Expert Service رهن إشارتكم <strong>مدبرات منزل ذوات خبرة</strong> يتولين تنسيق الأعمال المنزلية وحسن تنظيم بيتكم.',
         'نختار ملفات <strong>مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، معروفة بدقتها وحسن تنظيمها واحترافيتها.'],
  incl=['الإشراف على العاملين في المنزل وتنسيق عملهم','تدبير الوجبات والملابس والتسوق','صيانة البيت وتنظيمه العام','استقبال الضيوف وتنظيم المناسبات العائلية','سرية واحترافية مضمونتان'],
  why='مدبرة المنزل أكثر من مساعدة منزلية: إنها مسيّرة حقيقية للبيت تسهر على حسن سيره وعلى راحة الأسرة كلها. في البيوت الكبيرة والفيلات التي يعمل فيها عدة أشخاص، تنسق الفريق وتتوقع الاحتياجات وتعفيكم من التنظيم اليومي.',
  faq=[('ما الفرق بين مدبرة المنزل وعاملة النظافة؟','عاملة النظافة تهتم بالتنظيف. أما مدبرة المنزل فتسيّر البيت كله: التنظيم، الوجبات، الملابس، التسوق، استقبال الضيوف، والإشراف على باقي العاملين عند الحاجة.'),
       ('هل يمكن لمدبرة المنزل الإشراف على عاملين آخرين؟','نعم. الإشراف على العاملين في المنزل وتنسيق عملهم من مهامها.')]),
 'chauffeur': dict(name='سائق خاص', short='السائق الخاص',
  title='سائق خاص في الدار البيضاء وكل المغرب | MG Expert',
  desc='سائق خاص موثوق في الدار البيضاء وكل المغرب: التنقلات اليومية، المدرسة، المواعيد، المناسبات والمسافات الطويلة. ملفات موثوقة وضمان 12 شهرًا.',
  kicker='خدمة السائق الخاص', tagline='تنقل آمن ومخصص لكل مشاويركم',
  h1='سائق خاص في الدار البيضاء <em>وفي كل المغرب</em>', wa='أبحث عن سائق خاص.',
  alt='سائقة من MG Expert Service تفتح باب سيارة أمام فيلا',
  intro=['هل تحتاجون إلى <strong>سائق خاص موثوق وذي خبرة</strong>؟ توفر لكم MG Expert Service <strong>سائقين محترفين</strong> لضمان تنقلاتكم براحة وأمان.',
         'نختار ملفات <strong>مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، كفؤة ولبقة، تضمن خدمة راقية تناسب متطلباتكم.'],
  incl=['نقل خاص للتنقلات اليومية أو المهنية','التوفر للمناسبات والتنقلات لمسافات طويلة','قيادة آمنة تحترم قانون السير','المساعدة في التسوق وتنقلات الأسرة','العناية بالسيارة المعهود بها'],
  why='سائق خاص منضبط في مواعيده وكتوم، لتنقلاتكم اليومية وتنقلات أطفالكم ومواعيدكم المهنية، بكل أمان. في زحمة المدن الكبرى، هذا وقت وراحة بال تربحونها كل يوم. نتحقق من خبرة كل مرشح في السياقة ومن مراجعه قبل تقديمه لكم.',
  faq=[('هل يمكن للسائق إيصال أطفالي إلى المدرسة؟','نعم. تنقلات الأسرة (المدرسة، الأنشطة، التسوق) من الخدمات المقترحة.'),
       ('هل يهتم السائق بصيانة السيارة؟','نعم، يعتني بالسيارة المعهود بها إليه. أخبرونا بتوقعاتكم خلال الاستشارة المجانية.')]),
}

INTEG = 'تعرّفوا على الشخص المختار واستفيدوا من فترة اندماج. وإذا لم يكن الملف مطابقًا تمامًا لتوقعاتكم، نمنحكم إمكانية تعويضه.'

GENERAL_FAQ = [
 ('ما هي معايير اختيار العاملين؟','نعتمد عملية توظيف صارمة تشمل التحقق من المراجع ومقابلات معمقة واختبارات للكفاءات حسب المنصب. نتأكد من أن كل مرشح يملك الخبرة والمهارة والصفات الإنسانية اللازمة لتقديم خدمة موثوقة ومهنية.'),
 ('هل تقدمون مهام مؤقتة أو قصيرة المدة؟','لا. نوفر عاملين منزليين على المدى الطويل: بدوام كامل أو جزئي أو مع الإقامة، مع ضمان تعويض لمدة 12 شهرًا.'),
 ('هل الاستشارة مدفوعة؟','لا. الاستشارة مجانية دائمًا: تصفون لنا احتياجاتكم ونقدم لكم ملفات مناسبة.'),
 ('هل تعملون خارج الدار البيضاء؟','نعم. وكالتنا في الدار البيضاء، ونوفر عاملين منزليين في كل أنحاء المغرب، خاصة في الرباط وطنجة وأكادير. ويمكن إجراء الاستشارة عبر الهاتف أو واتساب.'),
]

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Noto+Kufi+Arabic:wght@500;600&family=Noto+Sans+Arabic:wght@400;500;600&display=swap" rel="stylesheet">'

def wa_link(msg): return f'https://api.whatsapp.com/send?phone={WA}&text=' + urllib.parse.quote(f'مرحبًا MG Expert Service، {msg}')

LANG_SW = '<div class="lang notranslate" translate="no" role="group" aria-label="اللغة"><button type="button" data-l="fr" lang="fr" title="Français">FR</button><button type="button" data-l="en" lang="en" title="English">EN</button><button type="button" data-l="es" lang="es" title="Español">ES</button><button type="button" data-l="ar" lang="ar" title="العربية" class="on" aria-pressed="true">ع</button></div>'

def top():
    return f'''<div class="topbar">
  <div class="wrap">
    <div class="tb-left">
      <a href="tel:+212665378868">{PHONE}</a>
      <a href="mailto:contact@mgexpert.ma">contact@mgexpert.ma</a>
    </div>
    <div class="tb-end">
      <div class="tb-right">الإثنين–الجمعة 9:00–17:00 · السبت 10:00–18:00</div>
      {LANG_SW}
    </div>
  </div>
</div>

<header class="site">
  <div class="wrap">
    <a href="/ar/" class="logo"><img width="1035" height="225" src="/images/logo.webp" alt="MG Expert Service"></a>
    <nav class="main" id="nav">
      <a href="/ar/">الرئيسية</a>
      <a href="/ar/#services">خدماتنا</a>
      <a href="/ar/#faq">أسئلة شائعة</a>
      <a href="/ar/#contact">اتصل بنا</a>
    </nav>
    <div class="hdr-cta">
      <a href="tel:+212665378868" class="btn btn-ghost">اتصل</a>
      <a href="/ar/#contact" class="btn btn-primary">استشارة مجانية</a>
      <button class="menu-btn" aria-label="القائمة" onclick="document.getElementById('nav').classList.toggle('open')">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>
</header>

'''

def foot():
    svc = ''.join(f'\n          <li><a href="/ar/service/{s["slug"]}/">{AR[s["slug"]]["name"]}</a></li>' for s in S)
    return f'''<footer>
  <div class="ft-zellige" aria-hidden="true"></div>
  <div class="wrap">
    <div class="ft-top">
      <div>
        <span class="ft-kicker"><i></i>ضمان 12 شهرًا · خدمة العملاء 7 أيام في الأسبوع</span>
        <h2>لديكم سؤال؟ <em>تحدثوا معنا.</em></h2>
      </div>
      <div class="ft-actions">
        <a class="ft-btn wa" href="https://api.whatsapp.com/send?phone={WA}">{WA_SVG}راسلونا على واتساب</a>
        <a class="ft-btn tel" href="tel:+212665378868"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>{PHONE}</a>
      </div>
    </div>
    <div class="ft-grid">
      <div class="ft-brand">
        <div class="ft-logo"><img width="1035" height="225" src="/images/logo-dark.webp" alt="MG Expert Service"></div>
        <p>متخصصون في التوظيف الموثوق للعاملين المنزليين، مع ضمان 12 شهرًا وخدمة عملاء 7 أيام في الأسبوع، تجمع بين الأمان والرضا.</p>
        <span class="ft-place"><svg viewBox="0 0 900 600" aria-hidden="true"><rect width="900" height="600" fill="#C1272D"/><path d="M450 150 538.17 421.35 307.34 253.65H592.66L361.83 421.35Z" fill="none" stroke="#006233" stroke-width="30"/></svg>الدار البيضاء، المغرب</span>
        <p class="ft-cities">نعمل في الدار البيضاء · الرباط · طنجة · أكادير وفي كل أنحاء المغرب.</p>
      </div>
      <div>
        <p class="ft-h">القائمة</p>
        <ul>
          <li><a href="/ar/">الرئيسية</a></li>
          <li><a href="/ar/#services">خدماتنا</a></li>
          <li><a href="/ar/#faq">أسئلة شائعة</a></li>
          <li><a href="/ar/#contact">اتصل بنا</a></li>
          <li><a href="/" lang="fr">Version française</a></li>
        </ul>
      </div>
      <div>
        <p class="ft-h">الخدمات</p>
        <ul class="ft-svc">{svc}
        </ul>
      </div>
      <div>
        <p class="ft-h">أوقات العمل</p>
        <ul class="ft-hours">
          <li data-d="1-5"><span>الإثنين – الجمعة</span><b>9:00 – 17:00</b></li>
          <li data-d="6"><span>السبت</span><b>10:00 – 18:00</b></li>
          <li data-d="0"><span>الأحد</span><b>مغلق</b></li>
        </ul>
        <ul class="ft-contact">
          <li>55 شارع محمد الزرقطوني، الطابق الأول، الشقة 3، الدار البيضاء 20000</li>
          <li><a href="mailto:contact@mgexpert.ma">contact@mgexpert.ma</a></li>
          <li><a class="ft-ig" href="{IG}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/></svg>إنستغرام @mg_expert_service</a></li>
        </ul>
      </div>
    </div>
    <div class="ft-bottom">
      <span>© <span class="ft-year">2026</span> MG Expert Service. جميع الحقوق محفوظة.</span>
      <a class="ft-up" href="#top">أعلى الصفحة <span>↑</span></a>
    </div>
  </div>
  <script>
    (function(){{
      var f=document.currentScript.parentElement;
      var d=new Date(), w=new Intl.DateTimeFormat('en-US',{{timeZone:'Africa/Casablanca',weekday:'short'}}).format(d);
      var n=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(w);
      f.querySelectorAll('.ft-hours li').forEach(function(li){{
        var r=li.dataset.d.split('-').map(Number);
        if(n>=r[0]&&n<=(r[1]==null?r[0]:r[1]))li.classList.add('today');
      }});
      f.querySelector('.ft-year').textContent=d.getFullYear();
      f.querySelector('.ft-up').addEventListener('click',function(e){{e.preventDefault();scrollTo({{top:0,behavior:'smooth'}})}});
    }})();
  </script>
</footer>

<a class="wa-float" href="https://api.whatsapp.com/send?phone={WA}" target="_blank" rel="noopener" aria-label="واتساب">
  <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.3.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 .9c.3.1.5.2.5.3.1.2.1.6-.1 1.2Z"/></svg>
</a>

<script src="/js/anim.js" defer></script>
<script src="/js/lang.js" defer></script>
</body>
</html>
'''

def head(title, desc, url, fr_url, ld, img=f'{SITE}/images/og-image.jpg'):
    ldtags = '\n'.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" class="lang-ar translated-rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<link rel="alternate" hreflang="ar" href="{url}">
<link rel="alternate" hreflang="x-default" href="{fr_url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<meta name="theme-color" content="#E8559A">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:site_name" content="MG Expert Service">
<meta property="og:locale" content="ar_MA">
<meta property="og:locale:alternate" content="fr_MA">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONTS}
<link rel="stylesheet" href="/css/style.css">
<link rel="stylesheet" href="/css/service.css">
<link rel="stylesheet" href="/css/ar.css">
{ldtags}
</head>
'''

PROVIDER = {"@type":"EmploymentAgency","@id":f"{SITE}/#business","name":"MG Expert Service","url":SITE+'/',"telephone":"+212665378868",
            "address":{"@type":"PostalAddress","streetAddress":"55 Bd Mohammed Zerktouni, 1er étage, appt 3","addressLocality":"Casablanca","postalCode":"20000","addressCountry":"MA"}}
AREAS = [{"@type":"City","name":c} for c in ['الدار البيضاء','الرباط','طنجة','أكادير']]+[{"@type":"Country","name":"المغرب"}]

def faq_cards(faqs):
    return ''.join(f'<div class="qcard"><div class="q"><span>{n+1}</span><h3>{esc(q)}</h3></div><p>{esc(a)}</p></div>' for n,(q,a) in enumerate(faqs))

STEPS = '''  <section class="h-steps sp-steps">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">كيف نعمل</span><h2>خطوات بسيطة وسريعة وآمنة</h2></div>
      <ol class="tl">
        <li><span class="tl-star"><b>1</b></span><h3>استشارة مجانية</h3><p>تصفون لنا احتياجاتكم: المواعيد، المهام، اللغات، السكن.</p></li>
        <li><span class="tl-star"><b>2</b></span><h3>الاختيار والتحقق</h3><p>نتحقق من المراجع ونقدم لكم أفضل الملفات.</p></li>
        <li><span class="tl-star"><b>3</b></span><h3>التوظيف والمتابعة</h3><p>يبدأ العامل(ة) العمل، ونبقى رهن إشارتكم 7 أيام في الأسبوع مع ضمان 12 شهرًا.</p></li>
      </ol>
    </div>
  </section>
'''

def others(cur=None):
    return ''.join(f'<a href="/ar/service/{o["slug"]}/"><img width="900" height="900" loading="lazy" src="/images/{o["img"]}" alt=""><span>{AR[o["slug"]]["name"]}</span></a>' for o in S if o is not cur)

def service_page(sv):
    a = AR[sv['slug']]
    url = f'{SITE}/ar/service/{sv["slug"]}/'
    fr = f'{SITE}/service/{sv["slug"]}/'
    wa = wa_link(a['wa'])
    hw, hh = dim(sv['hero'])
    faqs = a['faq'] + GENERAL_FAQ
    ld = [{"@context":"https://schema.org","@type":"Service","name":a['name'],"serviceType":a['name'],"description":a['desc'],"url":url,
           "inLanguage":"ar","image":f"{SITE}/images/{sv['img']}","provider":PROVIDER,"areaServed":AREAS},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"الرئيسية","item":SITE+'/ar/'},
            {"@type":"ListItem","position":2,"name":"خدماتنا","item":SITE+'/ar/#services'},
            {"@type":"ListItem","position":3,"name":a['name'],"item":url}]},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in faqs]}]
    intro = ''.join(f'<p>{p}</p>' for p in a['intro'])
    incl = ''.join(f'<li><span class="inc-ic" aria-hidden="true"></span>{esc(i)}</li>' for i in a['incl'])
    return head(a['title'], a['desc'], url, fr, ld) + f'''<body class="svc-page">

{top()}<main>
  <section class="sp-hero">
    <span class="mz-ring" aria-hidden="true"></span><span class="mz-deco" aria-hidden="true"></span>
    <div class="wrap">
      <div class="sp-hero-txt">
        <nav class="crumbs" aria-label="مسار التنقل"><a href="/ar/">الرئيسية</a><span>/</span><a href="/ar/#services">خدماتنا</a><span>/</span>{esc(a['name'])}</nav>
        <span class="eyebrow">{esc(a['kicker'])}</span>
        <h1>{a['h1']}</h1>
        <p class="lead">{esc(a['tagline'])}</p>
        <div class="sp-btns">
          <a class="btn btn-primary" href="{esc(wa)}" target="_blank" rel="noopener">اطلبوا هذا الملف</a>
          <a class="btn btn-ghost" href="/ar/#contact">استشارة مجانية</a>
        </div>
        <ul class="sp-facts"><li><b>24 ساعة</b>لاقتراح ملف</li><li><b>12 شهرًا</b>من الضمان</li><li><b>7/7</b>خدمة العملاء</li></ul>
      </div>
      <figure class="sp-hero-img"><img width="{hw}" height="{hh}" src="/images/{sv['hero']}" alt="{esc(a['alt'])}"></figure>
    </div>
  </section>

  <section class="sp-intro-sec">
    <div class="wrap sp-intro-grid">
      <div class="sp-intro">{intro}</div>
      <aside class="sp-incl">
        <h2>تشمل خدماتنا</h2>
        <ul class="inc">{incl}</ul>
      </aside>
    </div>
  </section>

  <section class="sp-why-sec">
    <div class="wrap sp-why">
      <span class="eyebrow">لماذا MG Expert Service</span>
      <h2>{esc(a['short'])} في كل المغرب، دون عناء التوظيف</h2>
      <p>{esc(a['why'])}</p>
      <p class="sp-cities">نعمل في الدار البيضاء والرباط وطنجة وأكادير وفي كل أنحاء المغرب.</p>
    </div>
  </section>

{STEPS}
  <section class="gband">
    <div class="wrap">
      <span class="g-star" aria-hidden="true"></span>
      <p>{INTEG}</p>
      <a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{WA_SVG}واتساب</a>
    </div>
  </section>

  <section class="faq-cards">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">أسئلة شائعة</span><h2>أسئلتكم حول خدمة {esc(a['short'])}</h2></div>
      <div class="qgrid q4">{faq_cards(faqs)}</div>
    </div>
  </section>

  <section class="oth-sec">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">خدماتنا الأخرى</span><h2>ثماني مهن، ومخاطب واحد</h2></div>
      <div class="oth">{others(sv)}</div>
      <p class="oth-all"><a class="link-arrow" href="/ar/#services">كل خدماتنا ←</a></p>
    </div>
  </section>
</main>

''' + foot()

def home():
    url, fr = f'{SITE}/ar/', f'{SITE}/'
    title = 'عاملون منزليون في كل المغرب: خادمة، مربية، طباخة | MG Expert Service'
    desc = 'وكالة MG Expert Service: عاملات نظافة، مربيات أطفال، طباخات، مرافقة المرضى، موثوقون في الدار البيضاء والرباط وطنجة وأكادير وكل المغرب. ضمان 12 شهرًا.'
    ld = [{"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":url,"inLanguage":"ar","about":{"@id":f"{SITE}/#business"},
           "mainEntity":{**PROVIDER,"areaServed":AREAS,"email":"contact@mgexpert.ma","sameAs":["https://maps.google.com/?cid=12633955215654079455",IG]}},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in GENERAL_FAQ]}]
    wa = wa_link('أريد استشارة مجانية.')
    return head(title, desc, url, fr, ld) + f'''<body class="svc-page ar-home">

{top()}<main>
  <section class="sp-hero">
    <span class="mz-ring" aria-hidden="true"></span><span class="mz-deco" aria-hidden="true"></span>
    <div class="wrap">
      <div class="sp-hero-txt">
        <span class="eyebrow">وكالة توظيف العاملين المنزليين · الدار البيضاء · كل المغرب</span>
        <h1>عاملون منزليون موثوقون <em>في كل المغرب</em></h1>
        <p class="lead">نجد لكم الشخص المناسب: عاملة نظافة، مربية أطفال، طباخة، مرافقة للمرضى، مدبرة منزل أو سائق خاص.</p>
        <div class="sp-btns">
          <a class="btn btn-primary" href="{esc(wa)}" target="_blank" rel="noopener">استشارة مجانية</a>
          <a class="btn btn-ghost" href="#services">اكتشفوا خدماتنا</a>
        </div>
        <ul class="sp-facts"><li><b>24 ساعة</b>لاقتراح ملف</li><li><b>12 شهرًا</b>من الضمان</li><li><b>7/7</b>خدمة العملاء</li></ul>
      </div>
      <figure class="sp-hero-img"><img width="848" height="1264" src="/images/hero-gouvernante.webp" alt="مدبرة منزل من MG Expert Service"></figure>
    </div>
  </section>

  <section class="sp-intro-sec">
    <div class="wrap sp-intro-grid">
      <div class="sp-intro">
        <p>MG Expert Service وكالة مقرها في الدار البيضاء، متخصصة في <strong>التوظيف الموثوق للعاملين المنزليين</strong>. نختار لكم عاملات نظافة ومربيات أطفال وطباخات ومرافقات للمرضى ومدبرات منزل وسائقين، بعد التحقق من مراجعهم ومقابلات معمقة.</p>
        <p>نوفر ملفات <strong>مغربية، ومن إفريقيا جنوب الصحراء، وفلبينية</strong>، على المدى الطويل: بدوام كامل أو جزئي أو مع الإقامة، في الدار البيضاء والرباط وطنجة وأكادير وفي كل أنحاء المغرب.</p>
      </div>
      <aside class="sp-incl">
        <h2>لماذا تختاروننا؟</h2>
        <ul class="inc"><li><span class="inc-ic" aria-hidden="true"></span>استشارة مجانية دائمًا، في الوكالة أو عبر الهاتف أو واتساب</li><li><span class="inc-ic" aria-hidden="true"></span>ملفات تم التحقق من مراجعها</li><li><span class="inc-ic" aria-hidden="true"></span>اقتراح ملفات خلال 24 ساعة في الغالب</li><li><span class="inc-ic" aria-hidden="true"></span>فترة اندماج وضمان تعويض لمدة 12 شهرًا</li><li><span class="inc-ic" aria-hidden="true"></span>خدمة العملاء 7 أيام في الأسبوع</li></ul>
      </aside>
    </div>
  </section>

  <section class="oth-sec" id="services">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">خدماتنا</span><h2>ثماني مهن، ومخاطب واحد</h2></div>
      <div class="oth">{others()}</div>
    </div>
  </section>

{STEPS}
  <section class="gband">
    <div class="wrap">
      <span class="g-star" aria-hidden="true"></span>
      <p>ضمان 12 شهرًا: إذا لم يكن الملف مطابقًا تمامًا لتوقعاتكم، نمنحكم إمكانية تعويضه.</p>
      <a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{WA_SVG}واتساب</a>
    </div>
  </section>

  <section class="faq-cards" id="faq">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">أسئلة شائعة</span><h2>أسئلتكم حول خدماتنا</h2></div>
      <div class="qgrid q4">{faq_cards(GENERAL_FAQ)}</div>
    </div>
  </section>

  <section class="sp-why-sec ar-contact" id="contact">
    <div class="wrap sp-why">
      <span class="eyebrow">اتصل بنا</span>
      <h2>اطلبوا استشارتكم المجانية</h2>
      <p>صفوا لنا احتياجاتكم عبر واتساب أو الهاتف، أو زورونا في الوكالة بالدار البيضاء. نجيبكم بسرعة.</p>
      <ul class="ar-contact-list">
        <li><b>واتساب والهاتف</b><a href="tel:+212665378868">{PHONE}</a></li>
        <li><b>البريد الإلكتروني</b><a href="mailto:contact@mgexpert.ma">contact@mgexpert.ma</a></li>
        <li><b>العنوان</b>55 شارع محمد الزرقطوني، الطابق الأول، الشقة 3، الدار البيضاء</li>
        <li><b>أوقات العمل</b>الإثنين–الجمعة 9:00–17:00 · السبت 10:00–18:00</li>
      </ul>
      <div class="sp-btns"><a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{WA_SVG}راسلونا على واتساب</a><a class="btn btn-ghost" href="tel:+212665378868">اتصلوا بنا</a></div>
    </div>
  </section>
</main>

''' + foot()

if __name__ == '__main__':
    os.makedirs('ar', exist_ok=True)
    open('ar/index.html','w',encoding='utf-8').write(home()); print('page ar/')
    for sv in S:
        d = f'ar/service/{sv["slug"]}'; os.makedirs(d, exist_ok=True)
        open(f'{d}/index.html','w',encoding='utf-8').write(service_page(sv)); print('page', d)

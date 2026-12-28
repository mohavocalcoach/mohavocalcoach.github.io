# 2026-12-28: the academy - one landing page and two course pages, English and Arabic.
# Exec'd by gen.py before the page-writing loop, so these pages are built by the same
# template as every other page (head, hreflang, canonical, schema, shell, footer) and
# land in sitemap.xml, which gen6.py splits into sitemap-en.xml / sitemap-ar.xml.
#
# CONTENT LIVES IN ACADEMY BELOW. Everything under "body" is restricted markdown:
#   ## heading      paragraph text      - bullet
#   | a | b |       pipe tables, header row then a |---|---| separator row
#   **bold**        {{TOKEN}} link tokens (see LINKS)
# Nothing here is HTML, and nothing here should be turned into HTML by hand.
import re

ACADEMY = {
 'academy': {
  'en': {"title": 'Moha Vocal Academy | Two Singing Courses by Mohamed Nasser', "h1": 'Moha Vocal Academy', "meta": 'A structured singing course in two levels from Moha Vocal Academy, Cairo. Course 001 is filmed and finished, Course 002 is written. See what exists today.',
         "state": 'Course 001 filmed and finished, not published; Course 002 written and length-checked, not filmed; completion certificate on recorded scores, no external accreditation.',
         "body": "## What the academy is\n\nMoha Vocal Academy is a singing course built in levels. Each level is a filmed course with its own workbook, its own quizzes and its own final assessment. The method, the scripts and the corrections are written by the academy, and every lesson is numbered so that the workbook page and the video always match.\n\nThe academy is part of Mohamed Nasser's teaching practice in Cairo. He is a vocal coach and music teacher, and the academy is where his studio method is written down and recorded, so that a student can work through it in order instead of collecting tips from wherever they find them.\n\n## Who it is for\n\n- Complete beginners who have never sung in front of anyone and want a clear place to start.\n- Singers who already sing and want the basics checked properly, in order, with no gaps.\n- Teachers and choir leaders who want a reference they can follow.\n- Students who prefer to work at their own pace and repeat a lesson until it settles.\n\n## The two levels\n\n## Level 1 · Course 001 · Singing From Zero\n\n26 episodes in 6 modules. Beginner level, and it assumes nothing at all. It starts with what singing is and ends with a short performance task you record yourself.\n\n## Level 2 · Course 002 · Foundational Vocal Technique\n\n30 episodes in 8 modules. Intermediate level, and it builds directly on Course 001. Breath management, onset and release, resonance, vowels and consonants, intonation, and the first work on registration.\n\n## What exists today\n\nA course is listed here only once it has actually been made. The two levels are at different stages, and the difference matters.\n\n| Course | Level | Episodes | State |\n| --- | --- | --- | --- |\n| 001 · Singing From Zero | Beginner | 26 | Filmed and finished. Not published. |\n| 002 · Foundational Vocal Technique | Intermediate | 30 | Written and length-checked. Not filmed. |\n\nCourse 001 is complete as a production. Every episode is recorded in both an English and an Arabic edition, and the run times are confirmed. The workbook, the module quizzes and the final assessment are written. It is not published, and there is nothing to buy on this page.\n\nCourse 002 is complete as a script: 30 episodes across 8 modules, each one written and checked against its target run time of 14 to 18 minutes. It has not been filmed.\n\n## What the academy does not claim\n\n- No accreditation. The completion certificate is issued by Moha Vocal Academy on recorded scores. It is not accredited by any external body, and no such claim is made anywhere on this site.\n- No student numbers. The academy does not publish how many students it has taught, because a number on a page is easy to inflate and hard to check.\n- No testimonials. Nothing on this page is a quote from a student.\n- No prices. There are none to give yet.\n\n## The instructor in the videos\n\nThe instructor you see in the course videos is AI-generated. It is not Mohamed Nasser and it is not a human performer. The method, the lesson scripts and the corrections in every episode are written by Moha Vocal Academy, founded by Mohamed Nasser, and he is the one who decides what a lesson teaches and what a student is asked to do.\n\n## Early access\n\nThe academy opens course by course. When a course is ready to publish, the early-access list hears about it first, and that list is the only place the dates are given.\n\nTo join it, write to the academy by email or through the contact page and say which level you want. There is also a short early-access form: {{EARLY_ACCESS_FORM}}"},
  'ar': {"title": 'أكاديمية موها فوكال | كورسين غنا مع محمد ناصر', "h1": 'أكاديمية موها فوكال', "meta": 'أكاديمية موها فوكال: كورس غنا على مستويين. الكورس ٠٠١ متصوّر وخلص، والكورس ٠٠٢ مكتوب. شوف الموجود النهارده بالظبط.',
         "state": 'الكورس ٠٠١ متصوّر وخلص ومش منشور؛ الكورس ٠٠٢ مكتوب ومتراجع على الطول ومش متصوّر؛ شهادة الإتمام بتطلع من الأكاديمية على الدرجات المسجّلة، ومفيش اعتماد خارجي.',
         "body": '## الأكاديمية دي إيه\n\nأكاديمية موها فوكال كورس غنا مبني على مستويات. كل مستوى كورس متصوّر، ليه كتاب شغل خاص بيه، وامتحانات قصيرة بعد كل وحدة، وتقييم نهائي. الطريقة والسكريبتات والتصحيحات كلها مكتوبة في الأكاديمية، وكل درس ليه رقم، فصفحة الكتاب وفيديو الدرس على نفس الرقم على طول.\n\nالأكاديمية جزء من شغل محمد ناصر في القاهرة، مدرّب صوت ومدرّس موسيقى. الفكرة إن طريقة الشغل في الاستوديو تتكتب وتتصوّر مرة واحدة، فالطالب يمشي ورا ترتيب واضح بدل ما يجمع نصايح من كل حتة.\n\n## لمين\n\n- حد لسه بيبدأ، عمره ما غنى قدام حد، وعايز أول خطوة واضحة.\n- مغني بيغني بالفعل وعايز يراجع الأساسيات بالترتيب من غير فراغات.\n- مدرّس أو قائد كورال عايز مرجع يمشي عليه.\n- طالب بيحب يمشي على راحته ويعيد الدرس لحد ما يثبت.\n\n## المستويين\n\n## المستوى الأول · الكورس ٠٠١ · الغنا من الصفر\n\n٢٦ حلقة في ٦ وحدات. مستوى مبتدئ، ومش بيفترض أي حاجة خالص. بيبدأ من الغنا أصلاً إيه، ويخلص بمهمة أداء صغيرة تسجّلها بنفسك.\n\n## المستوى التاني · الكورس ٠٠٢ · أساسيات تقنية الصوت\n\n٣٠ حلقة في ٨ وحدات. مستوى متوسط، ومبني على الكورس ٠٠١ على طول. إدارة النفس، وبداية النغمة ونهايتها، والرنين، والحركات والحروف، وضبط التون، وأول شغل على السجلات.\n\n## الموجود النهارده\n\nالكورس بيتكتب هنا بس لما يكون اتعمل فعلاً. المستويين في مرحلتين مختلفين، والفرق مهم.\n\n| الكورس | المستوى | الحلقات | الحالة |\n| --- | --- | --- | --- |\n| ٠٠١ · الغنا من الصفر | مبتدئ | ٢٦ | متصوّر وخلص. مش منشور. |\n| ٠٠٢ · أساسيات تقنية الصوت | متوسط | ٣٠ | مكتوب ومتراجع على الطول. مش متصوّر. |\n\nالكورس ٠٠١ خلص كإنتاج: كل حلقة متصوّرة بنسختين، إنجليزي وعربي، ومددها متأكدة. وكتاب الشغل وامتحانات الوحدات والتقييم النهائي مكتوبين. لسه مش منشور، ومفيش حاجة تتباع في الصفحة دي.\n\nالكورس ٠٠٢ خلص كمكتوب: ٣٠ حلقة على ٨ وحدات، كل حلقة مكتوبة ومتراجعة على مدة مستهدفة من ١٤ لـ ١٨ دقيقة. لسه متصوّرش.\n\n## الأكاديمية مش بتدّعي إيه\n\n- مفيش اعتماد خارجي. شهادة الإتمام بتطلع من أكاديمية موها فوكال على الدرجات المسجّلة، ومش معتمدة من أي جهة خارجية، ومفيش أي كلام زي كده في أي حتة في الموقع.\n- مفيش أرقام طلبة. الأكاديمية مش بتنشر عدد الطلبة اللي درستهم، لأن الرقم سهل يتضخم وصعب يتأكد.\n- مفيش آراء طلبة. مفيش جملة في الصفحة دي منسوبة لطالب.\n- مفيش أسعار. لسه مفيش.\n\n## اللي بيشرح في الفيديوهات\n\nاللي بيظهر في فيديوهات الكورس متولّد بالذكاء الاصطناعي. مش محمد ناصر، ومش مؤدي بشري. الطريقة وسكريبتات الدروس والتصحيحات في كل حلقة مكتوبة في أكاديمية موها فوكال اللي أسسها محمد ناصر، وهو اللي بيحدد الدرس بيعلّم إيه والطالب مطلوب منه إيه.\n\n## الوصول المبكر\n\nالأكاديمية بتفتح كورس ورا كورس. ولما كورس يبقى جاهز للنشر، قايمة الوصول المبكر بتعرف الأول، وهي المكان الوحيد اللي بتتقال فيه المواعيد.\n\nلو عايز تنضم، ابعت للأكاديمية بالإيميل أو من صفحة التواصل، وقول عايز أنهي مستوى. وفيه كمان فورم قصير للوصول المبكر: {{EARLY_ACCESS_FORM}}'},
 },
 'academy/course-001': {
  'en': {"title": 'Course 001 · Singing From Zero | Moha Vocal Academy', "h1": 'Course 001 · Singing From Zero', "meta": 'Level 1 of Moha Vocal Academy: 26 beginner singing episodes in 6 modules, filmed in English and Arabic, with a workbook, quizzes and a final assessment.',
         "state": 'Course 001 filmed and finished, not published; Course 002 written and length-checked, not filmed; completion certificate on recorded scores, no external accreditation.',
         "body": '## What this course is\n\nCourse 001 is the first level of Moha Vocal Academy: 26 episodes across 6 modules, beginner level. The episodes are short, between 2:46 and 5:20 depending on the edition, so a lesson fits into a real day and can be repeated without eating an evening.\n\nThe course follows one line: what singing is, how the voice makes sound, how to stand and breathe, how to find a note and hold it, how to keep time, and then how to put all of it into one song and record it.\n\n## Who it is for\n\n- You have never had a singing lesson and want to start somewhere that makes sense.\n- You sing already, but nobody ever checked the basics with you in order.\n- You want a fixed 15-minute routine instead of a folder of random exercises.\n- You teach beginners and want a reference you can follow.\n\n## What it assumes\n\nNothing. No previous lessons, no ability to read music, no instrument, no theory. The course asks for 15 minutes a day and somewhere you can make noise.\n\n## The six modules\n\n| Module | Episodes | What it covers |\n| --- | --- | --- |\n| 1 · First contact | 1 to 5 | What singing is, how sound is made, the first sounds (hiss, hum, vowel), finding your range, and the myths worth dropping. |\n| 2 · Posture and breath | 6 to 9 | How to stand, how to release the jaw, tongue and neck, the low breath, and singing on a relaxed exhale. |\n| 3 · Pitch and ear | 10 to 13 | Matching a pitch, telling sharp from flat and fixing it, the five-note ladder, and learning a melody by ear in four steps. |\n| 4 · Time | 14 to 17 | Pulse, counting in 4/4 and 3/4, singing with a backing track, and phrasing with planned breaths. |\n| 5 · A song of your own | 18 to 21 | Choosing a song your voice can win, layering it, dynamics and feeling, and recording yourself the way a coach listens. |\n| 6 · The habit | 22 to 26 | The 15-minute daily routine, vocal health, a clinic of beginner mistakes, the final performance task, and where the next level starts. |\n\n## The episodes\n\n| # | Episode | English edition | Arabic edition |\n| --- | --- | --- | --- |\n| 1 | What singing really is | 5:20 | 4:48 |\n| 2 | How the voice makes sound | 4:41 | 4:45 |\n| 3 | Hiss, hum and vowel | 4:18 | 4:31 |\n| 4 | Find your range | 4:51 | 4:14 |\n| 5 | Myths about singing | 4:01 | 3:18 |\n| 6 | Posture | 4:08 | 3:36 |\n| 7 | Release: jaw, tongue, neck | 4:33 | 4:09 |\n| 8 | The low breath | 4:10 | 3:59 |\n| 9 | Singing on a relaxed exhale | 3:51 | 3:36 |\n| 10 | Matching pitch | 3:19 | 3:28 |\n| 11 | Sharp, flat, and how to fix it | 4:00 | 3:47 |\n| 12 | The five-note ladder | 3:36 | 3:20 |\n| 13 | Melody by ear in four steps | 3:30 | 3:14 |\n| 14 | Pulse | 3:37 | 3:12 |\n| 15 | Counting 4/4 and 3/4 | 3:40 | 3:35 |\n| 16 | Singing with a backing track | 3:04 | 2:54 |\n| 17 | Phrasing and where to breathe | 3:18 | 3:16 |\n| 18 | Choose a song your voice can win | 3:17 | 3:13 |\n| 19 | Layer a song | 3:55 | 3:37 |\n| 20 | Dynamics and feeling | 3:01 | 3:04 |\n| 21 | Record yourself like a coach | 2:55 | 2:55 |\n| 22 | The 15-minute daily routine | 2:46 | 2:59 |\n| 23 | Vocal health for beginners | 3:08 | 3:13 |\n| 24 | Beginner mistakes clinic | 2:46 | 2:44 |\n| 25 | Your final performance task | 2:54 | 3:00 |\n| 26 | Recap and your next level | 3:00 | 3:04 |\n\n## What the package contains\n\n- A student workbook with one page per lesson, 26 pages, numbered to the episodes.\n- Six module quizzes.\n- A final assessment with a published rubric, so you know what is being marked before you record anything.\n- A completion certificate, issued by the academy on your recorded scores.\n\n## What you need\n\n- A phone, tablet or laptop that records audio or video. Your own recordings are the main feedback in this course.\n- A backing track for the song work. Any track you can play will do, and the course shows you how to pick one that fits your range.\n- 15 minutes a day.\n- No instrument, no software and no microphone.\n\n## Sample lesson\n\nWatch a lesson before you decide. The same lesson is here in both editions: {{SAMPLE_EN}} and {{SAMPLE_AR}}\n\n## Where it stands\n\nCourse 001 is filmed and finished in both editions. It is not published yet, so there is nothing to buy on this page. When it opens, the early-access list hears first: {{EARLY_ACCESS_FORM}}'},
  'ar': {"title": 'الكورس ٠٠١ · الغنا من الصفر | أكاديمية موها فوكال', "h1": 'الكورس ٠٠١ · الغنا من الصفر', "meta": 'المستوى الأول في أكاديمية موها فوكال: ٢٦ حلقة غنا للمبتدئين في ٦ وحدات، بنسخة إنجليزي وبنسخة عربي، مع كتاب شغل وامتحانات وتقييم نهائي.',
         "state": 'الكورس ٠٠١ متصوّر وخلص ومش منشور؛ الكورس ٠٠٢ مكتوب ومتراجع على الطول ومش متصوّر؛ شهادة الإتمام بتطلع من الأكاديمية على الدرجات المسجّلة، ومفيش اعتماد خارجي.',
         "body": '## الكورس ده إيه\n\nالكورس ٠٠١ هو المستوى الأول في أكاديمية موها فوكال: ٢٦ حلقة على ٦ وحدات، مستوى مبتدئ. الحلقات قصيرة، من ٢:٤٦ لـ ٥:٢٠ حسب النسخة، فالدرس يخلص في وقت قصير ويتكرر من غير ما ياخد الليلة كلها.\n\nالكورس ماشي على خط واحد: الغنا إيه، والصوت بيتكوّن إزاي، والوقفة والنفس، وإزاي تلاقي نغمة وتثبت عليها، وإزاي تحافظ على الوقت، وبعد كده إزاي تحط ده كله في أغنية واحدة وتسجّلها.\n\n## لمين\n\n- حد عمره ما خد درس غنا وعايز يبدأ من مكان مفهوم.\n- حد بيغني بالفعل، بس محدش راجع معاه الأساسيات بالترتيب.\n- حد عايز روتين ثابت ١٥ دقيقة بدل كذا تمرين مبعثر.\n- مدرّس مبتدئين عايز مرجع يمشي عليه.\n\n## بيفترض إيه\n\nمفيش. مفيش دروس قبل كده، ومش لازم تقرا نوتة، ومش لازم آلة، ومش لازم نظريات. الكورس طالب ١٥ دقيقة كل يوم ومكان تقدر تطلع فيه صوتك.\n\n## الوحدات الستة\n\n| الوحدة | الحلقات | بتغطي إيه |\n| --- | --- | --- |\n| ١ · أول لقاء مع الصوت | ١ لـ ٥ | الغنا إيه، والصوت بيتكوّن إزاي، وأول أصوات (سيس، هم، حركة)، وتلاقي الرينج بتاعك، والكلام الغلط اللي يستاهل تسيبه. |\n| ٢ · الوقفة والنفس | ٦ لـ ٩ | تقف إزاي، وتفك الفك واللسان والرقبة، والنفس من تحت، والغنا على زفير مرتاح. |\n| ٣ · النغمة والسمع | ١٠ لـ ١٣ | تطابق النغمة، وتفرّق بين العالي والواطي وتصلحهم، وسلم الخمس نقط، وتتعلم لحن بالسمع في أربع خطوات. |\n| ٤ · الوقت | ١٤ لـ ١٧ | النبض، والعد في ٤/٤ و ٣/٤، والغنا مع بلاي باك، والجملة وفين تاخد نفس. |\n| ٥ · أغنية بتاعتك | ١٨ لـ ٢١ | تختار أغنية صوتك يكسبها، وتركّبها طبقات، والقوة والإحساس، وتسجّل نفسك زي ما الكوتش بيسمع. |\n| ٦ · العادة | ٢٢ لـ ٢٦ | روتين ١٥ دقيقة كل يوم، وصحة الصوت، وعيادة أخطاء المبتدئين، ومهمة الأداء الأخيرة، والمستوى اللي بعده بيبدأ منين. |\n\n## الحلقات\n\n| # | الحلقة | النسخة الإنجليزية | النسخة العربية |\n| --- | --- | --- | --- |\n| ١ | الغنا هو إيه أصلاً | ٥:٢٠ | ٤:٤٨ |\n| ٢ | الصوت بيتكوّن إزاي | ٤:٤١ | ٤:٤٥ |\n| ٣ | سيس وهم وحركة | ٤:١٨ | ٤:٣١ |\n| ٤ | اعرف الرينج بتاعك | ٤:٥١ | ٤:١٤ |\n| ٥ | كلام غلط عن الغنا | ٤:٠١ | ٣:١٨ |\n| ٦ | الوقفة | ٤:٠٨ | ٣:٣٦ |\n| ٧ | فك الضيق: الفك واللسان والرقبة | ٤:٣٣ | ٤:٠٩ |\n| ٨ | النفس من تحت | ٤:١٠ | ٣:٥٩ |\n| ٩ | غنا على زفير مرتاح | ٣:٥١ | ٣:٣٦ |\n| ١٠ | تطابق النغمة | ٣:١٩ | ٣:٢٨ |\n| ١١ | عالي وواطي وإزاي تصلحهم | ٤:٠٠ | ٣:٤٧ |\n| ١٢ | سلم الخمس نقط | ٣:٣٦ | ٣:٢٠ |\n| ١٣ | اللحن بالسمع في أربع خطوات | ٣:٣٠ | ٣:١٤ |\n| ١٤ | النبض | ٣:٣٧ | ٣:١٢ |\n| ١٥ | العد ٤/٤ و ٣/٤ | ٣:٤٠ | ٣:٣٥ |\n| ١٦ | غنا مع بلاي باك | ٣:٠٤ | ٢:٥٤ |\n| ١٧ | الجملة وفين تاخد نفس | ٣:١٨ | ٣:١٦ |\n| ١٨ | اختار أغنية صوتك يكسبها | ٣:١٧ | ٣:١٣ |\n| ١٩ | ركّب الأغنية طبقات | ٣:٥٥ | ٣:٣٧ |\n| ٢٠ | القوة والإحساس | ٣:٠١ | ٣:٠٤ |\n| ٢١ | سجّل نفسك زي الكوتش | ٢:٥٥ | ٢:٥٥ |\n| ٢٢ | روتين ١٥ دقيقة كل يوم | ٢:٤٦ | ٢:٥٩ |\n| ٢٣ | صحة الصوت للمبتدئين | ٣:٠٨ | ٣:١٣ |\n| ٢٤ | عيادة أخطاء المبتدئين | ٢:٤٦ | ٢:٤٤ |\n| ٢٥ | مهمة الأداء الأخيرة | ٢:٥٤ | ٣:٠٠ |\n| ٢٦ | مراجعة والمستوى اللي بعده | ٣:٠٠ | ٣:٠٤ |\n\n## الباكدج فيها إيه\n\n- كتاب شغل للطالب، صفحة لكل درس، ٢٦ صفحة، مرقّمة على أرقام الحلقات.\n- ٦ امتحانات، واحد بعد كل وحدة.\n- تقييم نهائي بمعايير منشورة، فتعرف بيتقيّم إيه قبل ما تسجّل أي حاجة.\n- شهادة إتمام بتطلع من الأكاديمية على الدرجات المسجّلة.\n\n## محتاج إيه\n\n- موبايل أو تابلت أو لابتوب بيسجّل صوت أو فيديو. تسجيلاتك هي أهم مصدر للتقييم في الكورس ده.\n- بلاي باك لشغل الأغاني. أي تراك تقدر تشغّله يمشي، والكورس بيوريك إزاي تختار واحد على مقاس رينجك.\n- ١٥ دقيقة كل يوم.\n- مفيش آلة، ومفيش برامج، ومفيش مايك.\n\n## درس للتجربة\n\nاتفرج على درس قبل ما تقرر. نفس الدرس موجود هنا بنسختين: {{SAMPLE_EN}} و {{SAMPLE_AR}}\n\n## واقف على إيه\n\nالكورس ٠٠١ متصوّر وخلص بنسختين. لسه مش منشور، فمفيش حاجة تتباع في الصفحة دي. ولما يفتح، قايمة الوصول المبكر بتعرف الأول: {{EARLY_ACCESS_FORM}}'},
 },
 'academy/course-002': {
  'en': {"title": 'Course 002 · Foundational Vocal Technique | Moha Vocal Academy', "h1": 'Course 002 · Foundational Vocal Technique', "meta": 'Level 2 of Moha Vocal Academy: 30 intermediate technique episodes in 8 modules, written and length-checked, with two assessments and a published rubric.',
         "state": 'Course 001 filmed and finished, not published; Course 002 written and length-checked, not filmed; completion certificate on recorded scores, no external accreditation.',
         "body": '## What this course is\n\nCourse 002 is the second level of Moha Vocal Academy: 30 episodes across 8 modules, intermediate level, with a target run time of 14 to 18 minutes per episode.\n\nWhere Level 1 gets a beginner singing in tune and in time, this course works on the machinery underneath: how much air and pressure a note needs, how a note starts and ends, where the sound rings, how words stay clear when the tempo rises, why the top of a scale goes flat, and how the two productions of the voice meet and pass each other.\n\n## What it assumes\n\nCourse 001 · Singing From Zero, or the equivalent. Before you start, you should be able to match a pitch, sing a five-note scale in tune, keep time in 4/4 and 3/4, and record yourself without freezing. If any of that is still shaky, start at Level 1: {{COURSE_001}}\n\n## Who it is for\n\n- Singers who have been singing for a while and want the mechanics checked properly.\n- Students who finished Level 1 and want the next step.\n- Teachers who want the vocabulary and the corrections in one place.\n- Singers getting ready for auditions, recordings or a heavier weekly load.\n\n## The eight modules\n\n| Module | Episodes | What it covers |\n| --- | --- | --- |\n| 1 · Breath management | E01 to E05 | Support as pressure rather than push, airflow you can measure, pressure at pitch and volume, planning the breath, and one note that grows and shrinks. |\n| 2 · Onset, release, offset | E06 to E09 | Three ways to start a note, naming an onset by ear, how a note ends, and onsets inside a phrase. |\n| 3 · Resonance fundamentals | E10 to E14 | What resonance is and is not, the ng bridge, ringing without spreading, keeping the larynx still, and placement inside a song line. |\n| 4 · Vowels and consonants | E15 to E19 | The five vowels on one pitch, the vowel ladder, consonants that carry the word, clear words at speed, and vowels across the range. |\n| 5 · Pitch stability and intonation | E20 to E23 | Why the top of the scale goes flat, scooping and how to stop it, tuning against a reference, and the octave scale in tune. |\n| 6 · First registration work | E24 | Two productions, one voice. |\n| 7 · The transition | E25 to E28 | Finding the transition point, the octave slide on oo, slides on five vowels, and registration inside a song. |\n| 8 · Coordination and consolidation | E29 to E30 | Combining the demands, then consolidating the level and looking at what comes next. |\n\n## The episodes\n\n| Module | # | Episode | Target length |\n| --- | --- | --- | --- |\n| 1 | E01 | Support is pressure, not push | 14 to 18 min |\n| 1 | E02 | Airflow you can measure | 14 to 18 min |\n| 1 | E03 | Pressure at pitch and volume | 14 to 18 min |\n| 1 | E04 | The planned breath | 14 to 18 min |\n| 1 | E05 | One note that grows and shrinks | 14 to 18 min |\n| 2 | E06 | Three ways to start a note | 14 to 18 min |\n| 2 | E07 | Name that onset | 14 to 18 min |\n| 2 | E08 | How a note ends | 14 to 18 min |\n| 2 | E09 | The onset matrix inside a phrase | 14 to 18 min |\n| 3 | E10 | What resonance is, and what it is not | 14 to 18 min |\n| 3 | E11 | The ng bridge | 14 to 18 min |\n| 3 | E12 | Ring without spreading | 14 to 18 min |\n| 3 | E13 | Keep the larynx still | 14 to 18 min |\n| 3 | E14 | Placement inside a song line | 14 to 18 min |\n| 4 | E15 | The five vowels on one pitch | 14 to 18 min |\n| 4 | E16 | The vowel ladder | 14 to 18 min |\n| 4 | E17 | Consonants that carry the word | 14 to 18 min |\n| 4 | E18 | Clear words at speed | 14 to 18 min |\n| 4 | E19 | Vowels across the range | 14 to 18 min |\n| 5 | E20 | Why the top of the scale goes flat | 14 to 18 min |\n| 5 | E21 | Scooping, and how to stop it | 14 to 18 min |\n| 5 | E22 | Tuning against a reference | 14 to 18 min |\n| 5 | E23 | The octave scale in tune | 14 to 18 min |\n| 6 | E24 | Two productions, one voice | 14 to 18 min |\n| 7 | E25 | Finding the transition point | 14 to 18 min |\n| 7 | E26 | The octave slide on oo | 14 to 18 min |\n| 7 | E27 | Slides on five vowels | 14 to 18 min |\n| 7 | E28 | Registration inside a song | 14 to 18 min |\n| 8 | E29 | Combine the demands | 14 to 18 min |\n| 8 | E30 | Consolidation, and Level 3 | 14 to 18 min |\n\n## The two assessments\n\n- A mid-course assessment after Module 4, covering breath, onset and release, resonance, and vowels and consonants.\n- A final assessment after Module 8, covering intonation, registration and coordination, marked against a published rubric.\n\n## What the package contains\n\n- A student workbook with one page per lesson, 30 pages, numbered to the episodes.\n- Eight module quizzes.\n- A mid-course assessment.\n- A final assessment with a published rubric.\n- A completion certificate, issued by the academy on your recorded scores.\n\n## What you need\n\n- A phone, tablet or laptop that records audio or video.\n- A reference tone or a keyboard app for the tuning work, and any backing track you can play for the song work.\n- A room where you can sing at full voice for a few minutes at a time.\n- No instrument of your own is required, but a keyboard helps if you have one.\n\n## Sample lesson\n\nThere is no Course 002 footage to show yet, because the course is not filmed. The sample lessons on this site are from Level 1, and they show the format, the pacing and the level of detail a lesson works at: {{COURSE_001}}\n\n## Where it stands\n\nCourse 002 is written and length-checked: 30 episodes, each written and checked against its target run time. It has not been filmed and it is not published, so there is nothing to buy on this page. When it opens, the early-access list hears first: {{EARLY_ACCESS_FORM}}'},
  'ar': {"title": 'الكورس ٠٠٢ · أساسيات تقنية الصوت | أكاديمية موها فوكال', "h1": 'الكورس ٠٠٢ · أساسيات تقنية الصوت', "meta": 'المستوى التاني في أكاديمية موها فوكال: ٣٠ حلقة تقنية للمتوسطين في ٨ وحدات، مكتوبة ومتراجعة على الطول، مع تقييمين ومعايير منشورة.',
         "state": 'الكورس ٠٠١ متصوّر وخلص ومش منشور؛ الكورس ٠٠٢ مكتوب ومتراجع على الطول ومش متصوّر؛ شهادة الإتمام بتطلع من الأكاديمية على الدرجات المسجّلة، ومفيش اعتماد خارجي.',
         "body": '## الكورس ده إيه\n\nالكورس ٠٠٢ هو المستوى التاني في أكاديمية موها فوكال: ٣٠ حلقة على ٨ وحدات، مستوى متوسط، ومدة كل حلقة مستهدفة من ١٤ لـ ١٨ دقيقة.\n\nالمستوى الأول بيوصّل المبتدئ إنه يغني في التون وفي الوقت. الكورس ده بيشتغل على المكنة اللي تحت: النغمة محتاجة هوا وضغط قد إيه، والنغمة بتبدأ وتخلص إزاي، والصوت بيرن فين، والكلام بيفضل واضح إزاي وانت مسرّع، وليه قمة السلم بتوطى، وإزاي الإنتاجين بتوع الصوت بيتقابلوا ويعدّوا من بعض.\n\n## بيفترض إيه\n\nالكورس ٠٠١ · الغنا من الصفر، أو نفس المستوى من مكان تاني. قبل ما تبدأ، المفروض تعرف تطابق نغمة، وتغني سلم خمس نقط في التون، وتحافظ على الوقت في ٤/٤ و ٣/٤، وتسجّل نفسك من غير ما تتلخبط. ولو أي حاجة من دي لسه مش ثابتة، ابدأ من المستوى الأول: {{COURSE_001}}\n\n## لمين\n\n- مغني بيغني من فترة وعايز المكنة تتظبط صح.\n- طالب خلص المستوى الأول وعايز الخطوة اللي بعده.\n- مدرّس عايز المصطلحات والتصحيحات في مكان واحد.\n- مغني بيستعد لاختبار أو تسجيل أو شغل أسبوعي أتقل.\n\n## الوحدات الثمانية\n\n| الوحدة | الحلقات | بتغطي إيه |\n| --- | --- | --- |\n| ١ · إدارة النفس | E01 لـ E05 | الدعم ضغط مش زق، وهوا تقدر تقيسه، والضغط لما النغمة تعلى والعلو يزيد، والنفس المخطط، ونغمة واحدة تكبر وتصغر. |\n| ٢ · البداية والإطلاق والنهاية | E06 لـ E09 | ٣ طرق تبدأ بيهم النغمة، وتعرف البداية من السمع، والنغمة بتخلص إزاي، والبدايات جوه جملة. |\n| ٣ · أساسيات الرنين | E10 لـ E14 | الرنين هو إيه ومش إيه، وكوبري الـ ng، وإضاءة من غير فرد، وحنجرة ثابتة، والمكان جوه سطر أغنية. |\n| ٤ · الحركات والحروف | E15 لـ E19 | الحركات الخمسة على نغمة واحدة، وسلم الحركات، والحروف اللي بتشيل الكلمة، وكلام واضح وانت مسرّع، والحركات عبر الرينج. |\n| ٥ · ثبات النغمة والتون | E20 لـ E23 | ليه قمة السلم بتوطى، والدخول من تحت وإزاي تبطله، واضبط على مرجع، وسلم أوكتاف في التون. |\n| ٦ · أول شغل على السجلات | E24 | إنتاجين… صوت واحد. |\n| ٧ · التحول | E25 لـ E28 | فين نقطة التحول، وسلايد أوكتاف على أو، وسلايدات على خمس حركات، والسجلات جوه أغنية. |\n| ٨ · التنسيق والتثبيت | E29 لـ E30 | اجمع كل المطالب، وتثبيت المستوى والمستوى اللي بعده. |\n\n## الحلقات\n\n| الوحدة | # | الحلقة | المدة المستهدفة |\n| --- | --- | --- | --- |\n| ١ | E01 | الدعم ضغط… مش زق | ١٤ لـ ١٨ دقيقة |\n| ١ | E02 | هوا تقدر تقيسه | ١٤ لـ ١٨ دقيقة |\n| ١ | E03 | الضغط لما النغمة تعلى والعلو يزيد | ١٤ لـ ١٨ دقيقة |\n| ١ | E04 | النفس المخطط | ١٤ لـ ١٨ دقيقة |\n| ١ | E05 | نغمة واحدة تكبر وتصغر | ١٤ لـ ١٨ دقيقة |\n| ٢ | E06 | ٣ طرق تبدأ بيهم النغمة | ١٤ لـ ١٨ دقيقة |\n| ٢ | E07 | اعرف البداية من السمع | ١٤ لـ ١٨ دقيقة |\n| ٢ | E08 | النغمة بتخلص إزاي | ١٤ لـ ١٨ دقيقة |\n| ٢ | E09 | البدايات جوه جملة | ١٤ لـ ١٨ دقيقة |\n| ٣ | E10 | الرنين: هو إيه ومش إيه | ١٤ لـ ١٨ دقيقة |\n| ٣ | E11 | كوبري الـ ng | ١٤ لـ ١٨ دقيقة |\n| ٣ | E12 | إضاءة من غير فرد | ١٤ لـ ١٨ دقيقة |\n| ٣ | E13 | حنجرة ثابتة | ١٤ لـ ١٨ دقيقة |\n| ٣ | E14 | المكان جوه سطر أغنية | ١٤ لـ ١٨ دقيقة |\n| ٤ | E15 | الحركات الخمسة على نغمة واحدة | ١٤ لـ ١٨ دقيقة |\n| ٤ | E16 | سلم الحركات | ١٤ لـ ١٨ دقيقة |\n| ٤ | E17 | الحروف اللي بتشيل الكلمة | ١٤ لـ ١٨ دقيقة |\n| ٤ | E18 | كلام واضح وانت مسرّع | ١٤ لـ ١٨ دقيقة |\n| ٤ | E19 | الحركات عبر الرينج | ١٤ لـ ١٨ دقيقة |\n| ٥ | E20 | ليه قمة السلم بتوطى | ١٤ لـ ١٨ دقيقة |\n| ٥ | E21 | الدخول من تحت وإزاي تبطله | ١٤ لـ ١٨ دقيقة |\n| ٥ | E22 | اضبط على مرجع | ١٤ لـ ١٨ دقيقة |\n| ٥ | E23 | سلم أوكتاف في التون | ١٤ لـ ١٨ دقيقة |\n| ٦ | E24 | إنتاجين… صوت واحد | ١٤ لـ ١٨ دقيقة |\n| ٧ | E25 | فين نقطة التحول | ١٤ لـ ١٨ دقيقة |\n| ٧ | E26 | سلايد أوكتاف على أو | ١٤ لـ ١٨ دقيقة |\n| ٧ | E27 | سلايدات على خمس حركات | ١٤ لـ ١٨ دقيقة |\n| ٧ | E28 | السجلات جوه أغنية | ١٤ لـ ١٨ دقيقة |\n| ٨ | E29 | اجمع كل المطالب | ١٤ لـ ١٨ دقيقة |\n| ٨ | E30 | تثبيت… والمستوى اللي بعده | ١٤ لـ ١٨ دقيقة |\n\n## التقييمين\n\n- تقييم في نص الكورس بعد الوحدة ٤، على النفس، والبداية والإطلاق، والرنين، والحركات والحروف.\n- تقييم نهائي بعد الوحدة ٨، على التون والسجلات والتنسيق، بمعايير منشورة.\n\n## الباكدج فيها إيه\n\n- كتاب شغل للطالب، صفحة لكل درس، ٣٠ صفحة، مرقّمة على أرقام الحلقات.\n- ٨ امتحانات، واحد بعد كل وحدة.\n- تقييم في نص الكورس.\n- تقييم نهائي بمعايير منشورة.\n- شهادة إتمام بتطلع من الأكاديمية على الدرجات المسجّلة.\n\n## محتاج إيه\n\n- موبايل أو تابلت أو لابتوب بيسجّل صوت أو فيديو.\n- نغمة مرجع أو أبلكيشن كيبورد لشغل التون، وأي بلاي باك تقدر تشغّله لشغل الأغاني.\n- مكان تقدر تغني فيه بصوتك الكامل كام دقيقة على دفعات.\n- مفيش آلة مطلوبة، لكن لو عندك كيبورد بيسهّل.\n\n## درس للتجربة\n\nمفيش تصوير للكورس ٠٠٢ لحد دلوقتي، فمفيش درس من المستوى ده تسمعه. الدروس اللي تقدر تسمعها دلوقتي من المستوى الأول، وهي بتوريك شكل الدرس وإيقاعه ومستوى التفصيل فيه: {{COURSE_001}}\n\n## واقف على إيه\n\nالكورس ٠٠٢ مكتوب ومتراجع على الطول: ٣٠ حلقة، كل حلقة مكتوبة ومتراجعة على مدتها المستهدفة. لسه متصوّرش ولسه مش منشور، فمفيش حاجة تتباع في الصفحة دي. ولما يفتح، قايمة الوصول المبكر بتعرف الأول: {{EARLY_ACCESS_FORM}}'},
 },
}

# Home page link text, one line each. It is added to the home page body as a single
# link, not to the site-wide nav, so navigation on the other 510 pages is untouched.
HOME_LINK = {"en": 'Moha Vocal Academy: two structured singing levels, one filmed and one written. See exactly what exists today', "ar": 'أكاديمية موها فوكال: مستويين غنا بالترتيب، واحد متصوّر وواحد مكتوب. شوف الموجود النهارده بالظبط'}

SAMPLE_EN = "academy/sample/mva-course-001-sample-en.pdf"
SAMPLE_AR = "academy/sample/mva-course-001-sample-ar.pdf"
EARLY_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeVsgdLKvxxzLT8y2XNj2tAjjTNt1JyHjS2CJfbBtyFq-9ELQ/viewform"

_LINK_LABEL = {
 "en": {"ACADEMY": "the academy", "COURSE_001": "Course 001", "COURSE_002": "Course 002",
        "SAMPLE_EN": "download the English sample (PDF, 2 pages)",
        "SAMPLE_AR": "download the Arabic sample (PDF, 2 pages)",
        "EARLY_ACCESS_FORM": "join the early-access list"},
 "ar": {"ACADEMY": "الأكاديمية", "COURSE_001": "كورس 001", "COURSE_002": "كورس 002",
        "SAMPLE_EN": "حمّل النموذج الإنجليزي (PDF، صفحتان)",
        "SAMPLE_AR": "حمّل النموذج العربي (PDF، صفحتان)",
        "EARLY_ACCESS_FORM": "انضم لقائمة الوصول المبكر"},
}

def _tok(name, l):
    if name == "ACADEMY": return url("academy", l)
    if name == "COURSE_001": return url("academy/course-001", l)
    if name == "COURSE_002": return url("academy/course-002", l)
    if name == "SAMPLE_EN": return BASE + "/" + SAMPLE_EN
    if name == "SAMPLE_AR": return BASE + "/" + SAMPLE_AR
    if name == "EARLY_ACCESS_FORM": return EARLY_FORM
    return ""

def _inline(s, l):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    def rep(m):
        n = m.group(1)
        href = _tok(n, l)
        label = _LINK_LABEL[l].get(n, n)
        if not href: return m.group(0)
        ext = ' rel="noopener"' if href.startswith("http") and not href.startswith(BASE) else ""
        dl = ' download' if n.startswith("SAMPLE") else ""
        return f'<a href="{href}"{ext}{dl}>{label}</a>'
    return re.sub(r"\{\{([A-Z_0-9]+)\}\}", rep, s)

def _sample_present(name):
    import os as _os
    return _os.path.exists(_os.path.join("academy", "sample", name.split("/")[-1]))

def _md_to_html(md, l):
    out, para, ul, tbl = [], [], [], []

    def flush_para():
        if para:
            out.append("<p>" + _inline(" ".join(para), l) + "</p>")
            para.clear()

    def flush_ul():
        if ul:
            out.append('<ul class="ac-list">' + "".join("<li>" + _inline(x, l) + "</li>" for x in ul) + "</ul>")
            ul.clear()

    def flush_tbl():
        if tbl:
            rows = [r for r in tbl if not re.match(r"^\s*\|?[\s:-]+\|[\s:|-]*$", r)]
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            if cells:
                h = "<tr>" + "".join("<th>" + _inline(c, l) + "</th>" for c in cells[0]) + "</tr>"
                b = "".join("<tr>" + "".join("<td>" + _inline(c, l) + "</td>" for c in r) + "</tr>" for r in cells[1:])
                out.append('<div class="ac-tbl"><table><thead>' + h + "</thead><tbody>" + b + "</tbody></table></div>")
            tbl.clear()

    # A block that points at a sample PDF is dropped while that PDF is not in the tree,
    # so the page never links to a file that is not there.
    for _tok, _path in (("{{SAMPLE_EN}}", SAMPLE_EN), ("{{SAMPLE_AR}}", SAMPLE_AR)):
        if _tok in md and not _sample_present(_path):
            _blocks, _keep = md.split("\n\n"), []
            for _b in _blocks:
                if _tok in _b:
                    if _keep and _keep[-1].lstrip().startswith("## "):
                        _keep.pop()
                    continue
                _keep.append(_b)
            md = "\n\n".join(_keep)
            print("academy: %s not in the tree, its sample block and heading were left out" % _path)
    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith("|"):
            flush_para(); flush_ul(); tbl.append(line); continue
        flush_tbl()
        if not line.strip():
            flush_para(); flush_ul(); continue
        if line.startswith("## "):
            flush_para(); flush_ul(); out.append("<h2>" + _inline(line[3:].strip(), l) + "</h2>"); continue
        if line.startswith("- "):
            flush_para(); ul.append(line[2:].strip()); continue
        flush_ul(); para.append(line.strip())
    flush_tbl(); flush_para(); flush_ul()
    return "".join(out)

def _state_html(txt, l):
    if not txt or txt == "PLACEHOLDER": return ""
    return '<p class="ac-state">' + _inline(txt, l) + "</p>"

def _body(spec, l):
    body = spec.get("body", "")
    if body == "PLACEHOLDER":
        return _state_html(spec.get("state", ""), l) + '<p class="ac-state">Content pending.</p>'
    return _state_html(spec.get("state", ""), l) + _md_to_html(body, l)

# Minimal table and callout styling for the academy pages only (class-scoped).
# It travels inside the academy pages themselves rather than in the site-wide stylesheet,
# so not one byte of CSS changes on the other 510 pages.
_ACADEMY_CSS = """
.ac-tbl{overflow-x:auto;margin:1.2em 0}
.ac-tbl table{border-collapse:collapse;width:100%;font-size:.95em}
.ac-tbl th,.ac-tbl td{border:1px solid #3a4160;padding:.5em .6em;text-align:start;vertical-align:top}
.ac-tbl th{background:#1b2237;color:#f3e6bf;font-weight:700}
.ac-list{margin:.8em 0;padding-inline-start:1.2em}
.ac-list li{margin:.35em 0}
.ac-state{border-inline-start:4px solid #c9a227;background:#1b2237;color:#f3e6bf;padding:.8em 1em;margin:1em 0;border-radius:6px}
.ac-home{margin:1.6em 0;font-size:1.05em}
"""
ACADEMY_STYLE = "<style>" + _ACADEMY_CSS.strip() + "</style>"

for _slug, _pair in ACADEMY.items():
    P[_slug] = [
        _pair["en"]["title"], _pair["ar"]["title"],
        _pair["en"]["h1"], _pair["ar"]["h1"],
        _pair["en"]["meta"], _pair["ar"]["meta"],
        ACADEMY_STYLE + _body(_pair["en"], "en"), ACADEMY_STYLE + _body(_pair["ar"], "ar"),
    ]


# One link on the home page body, both languages. Placed here rather than in the nav so
# the site-wide navigation on the other pages is untouched.
# HOME_EN / HOME_AR are lists of plain-text paragraphs that page() escapes one by one, so
# they are turned into the same <p> markup here and the link is appended as one more
# paragraph. Rendering is identical to before, plus the link.
def _home_with_link(paras, l):
    if HOME_LINK.get(l) in (None, "", "PLACEHOLDER"):
        return paras
    html_paras = "".join("<p>" + html.escape(x) + "</p>" for x in paras)
    link = '<p class="ac-home"><strong><a href="%s">%s</a></strong></p>' % (
        url("academy", l), html.escape(HOME_LINK[l]))
    return html_paras + link

HOME_EN = _home_with_link(HOME_EN, "en")
HOME_AR = _home_with_link(HOME_AR, "ar")

print("academy: %d pages staged" % len(ACADEMY))

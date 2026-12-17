def _ins_once(out, chunk):
    """Insert a block once. A page can be written twice in one run (a later pass
    re-reads the built page and adds to it), so without this guard the same
    sections get emitted twice on those pages."""
    if not chunk or chunk in out:
        return out
    return out.replace('<p class="cta">', chunk + '<p class="cta">', 1)

# --- Batch 15: online music theory + online kids singing + memorising-lyrics guide (2026-12-03) ---
P["online-music-theory-lessons"]=("Online Music Theory Lessons: Read, Hear and Understand Music","دروس نظريات موسيقية أونلاين: اقرأ واسمع وافهم الموسيقى","Online music theory lessons","دروس نظريات موسيقية أونلاين",
 "Online music theory lessons with Moha: notes and rhythm, intervals, scales, chords and harmony, and maqam basics, one-to-one over video in Arabic or English.",
 "دروس نظريات موسيقية أونلاين مع محمد ناصر: النغمات والإيقاع والمسافات والسلالم والكوردات والهارموني وأساسيات المقامات، فردية بالفيديو بالعربية أو الإنجليزية.",
 ["Moha teaches music theory online, one-to-one over video, in Arabic or English. Lessons are for instrumentalists, singers and producers who want to understand what they already play, and for students preparing for a music exam or an audition.",
  "The starting point depends on what you already do. A guitarist may start from intervals and chord function, a singer from scales and key, and a beginner from reading notes and counting rhythm.",
  "Theory is taught with the instrument in your hands and by ear rather than as notation drills. Every idea is played, sung or clapped before it is written down, so it connects to music you already hear.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He also teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera.",
  "For an online lesson you need your instrument or your voice, a phone or laptop with a camera, and a notebook. To book, send a message on WhatsApp or email mmohanaser@gmail.com with your instrument, your level and what you want to understand."],
 ["يدرّس محمد ناصر النظريات الموسيقية أونلاين، فردياً بالفيديو، بالعربية أو الإنجليزية. الدروس لعازفين ومغنين ومنتجين يريدون فهم ما يعزفونه بالفعل، ولطلاب يستعدون لامتحان موسيقي أو اختبار أداء.",
  "نقطة البداية تعتمد على ما تفعله الآن. عازف الجيتار قد يبدأ من المسافات ووظيفة الكورد، والمغني من السلالم والمقام، والمبتدئ من قراءة النوتة وعدّ الإيقاع.",
  "تُدرّس النظريات والآلة في يدك وبالسمع، لا كتمارين نوتة. كل فكرة تُعزف أو تُغنّى أو تُصفّق قبل أن تُكتب، حتى تتصل بموسيقى تسمعها بالفعل.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس أيضاً حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا.",
  "لدرس أونلاين تحتاج آلتك أو صوتك وهاتفاً أو لابتوب بكاميرا ودفتراً. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر آلتك ومستواك وما تريد فهمه."])
P["online-singing-lessons-for-kids"]=("Online Singing Lessons for Kids: Singing at Home by Video","دروس غناء أونلاين للأطفال: الغناء من البيت بالفيديو","Online singing lessons for kids","دروس غناء أونلاين للأطفال",
 "Online singing lessons for children with Moha: breathing, pitch and confidence through songs children love, short one-to-one video lessons in Arabic or English.",
 "دروس غناء أونلاين للأطفال مع محمد ناصر: التنفس ودقة النغمة والثقة من خلال أغانٍ يحبها الطفل، دروس فردية قصيرة بالفيديو بالعربية أو الإنجليزية.",
 ["Moha teaches singing to children online, one-to-one over video, in Arabic or English. He has taught children in international schools and teaches children in person in Cairo as well.",
  "Lessons are built around songs the child already likes, because a child who enjoys the song will sing it at home without being asked. Younger children do better with short, frequent sessions than with one long weekly one.",
  "The work covers breathing, matching pitch, singing in tune with a backing track, and confidence in front of other people. With children the aim is a healthy habit: no pushing, no shouting, and a voice that is looked after while it is still changing.",
  "A parent should be nearby for the first lesson and for the technical set-up: a phone or laptop with a camera, a quiet room and headphones.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the child's age, level and what they like to sing."],
 ["يدرّس محمد ناصر الغناء للأطفال أونلاين، فردياً بالفيديو، بالعربية أو الإنجليزية. درّس الأطفال في مدارس دولية، ويدرّس الأطفال حضورياً في القاهرة أيضاً.",
  "تُبنى الدروس حول أغانٍ يحبها الطفل بالفعل، لأن الطفل الذي يستمتع بالأغنية يغنّيها في البيت دون أن يُطلب منه. والأطفال الأصغر سناً يستفيدون من جلسات قصيرة متكررة أكثر من جلسة أسبوعية طويلة.",
  "يشمل العمل التنفس ومطابقة النغمة والغناء مع موسيقى مصاحبة والثقة أمام الآخرين. والهدف مع الأطفال عادة صحية: بلا دفع للصوت وبلا صراخ، وصوت يُعتنى به وهو ما زال في طور التغيّر.",
  "يفضّل أن يكون أحد الوالدين قريباً في الدرس الأول وفي تجهيز الاتصال: هاتف أو لابتوب بكاميرا وغرفة هادئة وسماعات.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر عمر الطفل ومستواه وما يحب أن يغنيه."])
ART["how-to-memorise-lyrics"]=("How to Memorise Lyrics: A Method That Sticks","كيف تحفظ كلمات الأغنية: طريقة تثبت في الذاكرة","How to memorise lyrics","كيف تحفظ كلمات الأغنية",
 "How to memorise song lyrics: learn the melody first, chunk the text, use the backing track as a cue, and test yourself at the line where you break.",
 "كيف تحفظ كلمات الأغنية: تعلّم اللحن أولاً، وقسّم النص، واستخدم الموسيقى كإشارة، واختبر نفسك عند السطر الذي تنساه.",
 ["Most singers do not forget the whole song. They forget one line, and the missing line takes the next two with it. Memorising lyrics works better when you plan for that one line instead of trying to hold the whole song at once.",
  "Learn the melody before the text. The tune is a sequence of cues, and once the melody is automatic the words have somewhere to hang. Hum the song through a few times without any words at all.",
  "Chunk the text into the phrases you actually breathe at, and mark the first word of each chunk. Those first words are the handles: if you can recall how a line starts, the rest usually follows.",
  "Sing with the recording, then without it, then with the backing track only. The backing track is the cue you will really have on stage, so practise with it more than with the full vocal.",
  "Test yourself where you break, not from the top. Take the line before the one you lose and start there ten times, until it stops being the place you break.",
  "Write the lyrics out by hand once, in chunks, and keep the sheet for the days before a performance. Then put it away and sing the song in a different room, because a song learned in one room can feel lost in another."],
 ["معظم المغنين لا ينسون الأغنية كلها. ينسون سطراً واحداً، ويأخذ السطر الناقص معه السطرين التاليين. حفظ الكلمات ينجح أكثر عندما تخطط لهذا السطر الواحد بدل محاولة حمل الأغنية كلها مرة واحدة.",
  "تعلّم اللحن قبل النص. اللحن سلسلة إشارات، وعندما يصبح اللحن تلقائياً تجد الكلمات مكاناً تتعلق به. دندن الأغنية كاملة عدة مرات بدون كلمات.",
  "قسّم النص إلى الجُمل التي تتنفس عندها فعلاً، وعلّم على أول كلمة في كل مقطع. هذه الكلمات الأولى هي المقابض: إذا تذكرت كيف يبدأ السطر جاء باقيه عادة.",
  "غنِّ مع التسجيل، ثم بدونه، ثم مع الموسيقى فقط. الموسيقى المصاحبة هي الإشارة التي ستكون معك فعلاً على المسرح، لذلك تدرّب معها أكثر من التسجيل الكامل.",
  "اختبر نفسك عند موضع الانقطاع لا من البداية. خذ السطر الذي قبل السطر الذي تنساه وابدأ منه عشر مرات، حتى يتوقف عن أن يكون موضع انقطاعك.",
  "اكتب الكلمات بخط يدك مرة واحدة، مقسّمة إلى مقاطع، واحتفظ بالورقة في الأيام التي تسبق الأداء. ثم أبعدها وغنِّ الأغنية في غرفة أخرى، لأن أغنية حُفظت في غرفة قد تضيع في غرفة غيرها."])
P["how-to-memorise-lyrics"]=ART["how-to-memorise-lyrics"]
_LB_SLUGS|={"online-music-theory-lessons","online-singing-lessons-for-kids"}
_REL15={
"online-music-theory-lessons":('<p>Related: <a href="/music-theory-basics/">Music theory basics</a> · <a href="/music-theory-teacher-cairo/">Music theory teacher in Cairo</a> · <a href="/intervals-and-chord-function-for-intermediate-musicians/">Intervals and chord function</a></p>','<p>صفحات ذات صلة: <a href="/ar/music-theory-basics/">أساسيات النظريات الموسيقية</a> · <a href="/ar/music-theory-teacher-cairo/">مدرس نظريات موسيقية في القاهرة</a> · <a href="/ar/intervals-and-chord-function-for-intermediate-musicians/">المسافات ووظيفة الكورد</a></p>'),
"online-singing-lessons-for-kids":('<p>Related: <a href="/kids-singing-lessons-cairo/">Kids singing lessons in Cairo</a> · <a href="/singing-lessons-for-beginners/">Singing lessons for beginners</a> · <a href="/how-to-find-your-vocal-range/">How to find your vocal range</a></p>','<p>صفحات ذات صلة: <a href="/ar/kids-singing-lessons-cairo/">دروس غناء للأطفال في القاهرة</a> · <a href="/ar/singing-lessons-for-beginners/">دروس غناء للمبتدئين</a> · <a href="/ar/how-to-find-your-vocal-range/">كيف تعرف مساحتك الصوتية</a></p>'),
"how-to-memorise-lyrics":('<p>Related: <a href="/performance-preparation-for-singers/">Performance preparation</a> · <a href="/choosing-songs-that-fit-your-voice/">Choosing songs that fit your voice</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/performance-preparation-for-singers/">التحضير للأداء</a> · <a href="/ar/choosing-songs-that-fit-your-voice/">اختيار أغنيات تناسب صوتك</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"music-theory":('<p>Related: <a href="/online-music-theory-lessons/">Online music theory lessons</a> · <a href="/music-theory-teacher-cairo/">Music theory teacher in Cairo</a> · <a href="/music-theory-basics/">Music theory basics</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-music-theory-lessons/">دروس نظريات موسيقية أونلاين</a> · <a href="/ar/music-theory-teacher-cairo/">مدرس نظريات موسيقية في القاهرة</a> · <a href="/ar/music-theory-basics/">أساسيات النظريات الموسيقية</a></p>'),
"performance-preparation-for-singers":('<p>Related: <a href="/how-to-memorise-lyrics/">How to memorise lyrics</a> · <a href="/stage-fright-and-performance-anxiety-for-singers/">Stage fright and performance anxiety</a> · <a href="/vocal-coach-for-auditions/">Audition preparation</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-memorise-lyrics/">كيف تحفظ كلمات الأغنية</a> · <a href="/ar/stage-fright-and-performance-anxiety-for-singers/">رهاب المسرح وقلق الأداء</a> · <a href="/ar/vocal-coach-for-auditions/">التحضير لاختبارات الأداء</a></p>')}
_pw15=_HW2.write
class _Cap15:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write15(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw15(s,t)
    cap=_Cap15(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw15(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s3=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s3 in _REL15:
        _en,_ar=_REL15[_s3]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s3 in ("online-music-theory-lessons","online-singing-lessons-for-kids"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    if _s3=="kids-singing-lessons-cairo":
        if _a:
            out=out.replace('<a href="/ar/singing-lessons-cairo/">دروس غناء في القاهرة</a> · <a href="/ar/vocal-coach/">مدرب صوت في القاهرة وأونلاين</a>','<a href="/ar/singing-lessons-cairo/">دروس غناء في القاهرة</a> · <a href="/ar/online-singing-lessons-for-kids/">دروس غناء أونلاين للأطفال</a>')
        else:
            out=out.replace('<a href="/singing-lessons-cairo/">Singing lessons in Cairo</a> · <a href="/vocal-coach/">Vocal coach in Cairo and online</a>','<a href="/singing-lessons-cairo/">Singing lessons in Cairo</a> · <a href="/online-singing-lessons-for-kids/">Online singing lessons for kids</a>')
    return s.f.write(out)
_HW2.write=_write15

# --- Depth edit 16: vocal-coaching + voice-training get real sections (2026-12-03) ---
_DEEP16={
"vocal-coaching":{
 "en":[("h2","What vocal coaching is, and what it is not"),
  ("p","Vocal coaching is not the same as a singing lesson that only works on a song. Coaching looks at how the voice is produced: where the breath comes from, whether the throat is free, how the registers join, and what happens to the tone when the pitch rises."),
  ("p","It is also not a quick fix. Most habits that make a voice sound uneven took years to build, and the work is to replace them with something repeatable, one at a time, at a speed you can keep."),
  ("h2","What a coaching session looks like"),
  ("p","A session starts with the voice you brought that day, not with a plan written in advance. Five minutes of gentle warm-up shows where the voice is tight or tired, and the rest of the session follows that."),
  ("p","Work usually moves between three things: an exercise for the specific habit, the same idea applied to a phrase of a song, and then the phrase back in context. If an exercise works but the song does not change, the exercise is not finished."),
  ("p","You leave with one or two things to practise, not a list."),
  ("h2","Who comes for coaching"),
  ("p","Singers who have sung for years and have hit a ceiling, beginners who want to start without building habits they will have to undo, presenters and voice-over artists who speak for a living, and people coming back to singing after a long break."),
  ("p","The level does not change the method much. What changes is the material: a working singer brings repertoire and a deadline, and a beginner brings curiosity and a song they love.")],
 "ar":[("h2","ما هو التدريب الصوتي وما ليس هو"),
  ("p","التدريب الصوتي ليس درس غناء يعمل على أغنية فقط. التدريب ينظر إلى كيفية إنتاج الصوت: من أين يأتي النفس، وهل الحلق حر، وكيف تتصل المناطق، وماذا يحدث للنبرة عندما ترتفع الطبقة."),
  ("p","وهو ليس حلاً سريعاً. معظم العادات التي تجعل الصوت غير متساوٍ أخذت سنوات لتُبنى، والعمل هو استبدالها بشيء قابل للتكرار، عادة واحدة في كل مرة، وبسرعة تستطيع الاستمرار عليها."),
  ("h2","كيف تبدو جلسة التدريب"),
  ("p","تبدأ الجلسة بالصوت الذي جئت به اليوم، لا بخطة مكتوبة مسبقاً. خمس دقائق من إحماء لطيف تُظهر أين الصوت مشدود أو متعب، وبقية الجلسة تتبع ذلك."),
  ("p","العمل يتحرك عادة بين ثلاثة أشياء: تمرين للعادة المحددة، ثم الفكرة نفسها على جملة من أغنية، ثم الجملة في سياقها. وإذا نجح التمرين ولم تتغير الأغنية، فالتمرين لم ينته."),
  ("p","تخرج من الجلسة بشيء أو شيئين للتدريب، لا بقائمة."),
  ("h2","من يأتي للتدريب"),
  ("p","مغنون غنّوا سنوات ووصلوا إلى سقف، ومبتدئون يريدون البدء دون بناء عادات سيضطرون لتفكيكها، ومقدمون وفنانو تعليق صوتي يعملون بالكلام، وأشخاص يعودون إلى الغناء بعد انقطاع طويل."),
  ("p","المستوى لا يغيّر الطريقة كثيراً. الذي يتغيّر هو المادة: مغنٍّ محترف يأتي بريبرتوار وموعد أداء، ومبتدئ يأتي بفضول وأغنية يحبها.")]},
"voice-training":{
 "en":[("h2","Technique you can repeat"),
  ("p","Voice training is the part of singing work that stays with you after the lesson ends: how you stand, how you take the breath, where the sound is placed, and what you do when the voice feels tired."),
  ("p","The aim is a voice that behaves the same way on a good day and a bad one. That means exercises short enough to do daily, and habits simple enough to remember under pressure."),
  ("h2","Training the speaking voice and the singing voice"),
  ("p","Many people use one voice for both and damage one with the other. Presenters, teachers and voice-over artists speak for hours and then wonder where the top of the singing range went."),
  ("p","Training both together means the speaking habits support the singing instead of competing with it: the same breath support, the same relaxed jaw, and the same pitch placed on purpose rather than by accident."),
  ("h2","What progress looks like"),
  ("p","The first change is usually stamina: the voice stops tiring after twenty minutes of singing or an hour of talking."),
  ("p","The second is control: you can choose a softer or louder version of the same note without the tone breaking."),
  ("p","The third is that the voice sounds like you on purpose, rather than like whoever you were imitating.")],
 "ar":[("h2","تقنية تستطيع تكرارها"),
  ("p","تدريب الصوت هو الجزء من العمل الذي يبقى معك بعد انتهاء الدرس: كيف تقف، وكيف تأخذ النفس، وأين توضع النبرة، وماذا تفعل عندما يتعب الصوت."),
  ("p","الهدف صوت يتصرف بالطريقة نفسها في اليوم الجيد والسيئ. وهذا يعني تمارين قصيرة بما يكفي لتفعلها يومياً، وعادات بسيطة بما يكفي لتتذكرها تحت الضغط."),
  ("h2","تدريب صوت الكلام وصوت الغناء"),
  ("p","كثيرون يستخدمون صوتاً واحداً للاثنين ويضرّون أحدهما بالآخر. المقدمون والمدرسون وفنانو التعليق الصوتي يتكلمون ساعات ثم يتساءلون أين ذهب أعلى مساحة الغناء."),
  ("p","تدريب الاتجاهين معاً يعني أن عادات الكلام تدعم الغناء بدل أن تنافسه: نفس دعم النفس، ونفس الفك المرتخي، ونفس الطبقة الموضوعة عن قصد لا بالمصادفة."),
  ("h2","كيف يبدو التقدم"),
  ("p","التغيير الأول عادة هو التحمّل: يتوقف الصوت عن التعب بعد عشرين دقيقة غناء أو ساعة كلام."),
  ("p","والثاني هو التحكم: تستطيع اختيار نسخة أهدأ أو أعلى من النغمة نفسها دون أن تنكسر النبرة."),
  ("p","والثالث أن يبدو الصوت صوتك أنت عن قصد، لا صوت من كنت تقلده.")]}}
_pw16=_HW2.write
class _Cap16:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write16(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw16(s,t)
    cap=_Cap16(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw16(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s4=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s4 in _DEEP16 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP16[_s4]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write16

# --- Batch 17: teens singing + online ear training + quiet-practice guide (2026-12-03) ---
P["singing-lessons-for-teens"]=("Singing Lessons for Teens: Technique, Songs and Confidence","دروس غناء للمراهقين: تقنية وأغانٍ وثقة","Singing lessons for teens","دروس غناء للمراهقين",
 "Singing lessons for teenagers with Moha: healthy technique while the voice changes, songs they choose, audition and school-show preparation, online or in person in Cairo.",
 "دروس غناء للمراهقين مع محمد ناصر: تقنية سليمة والصوت في طور التغيّر، وأغانٍ يختارها الطالب، والتحضير لاختبار أداء أو حفلة مدرسية، أونلاين أو حضورياً في القاهرة.",
 ["Moha teaches singing to teenagers, online or in person in Cairo by arrangement, in Arabic or English. Lessons are one-to-one, so a shy singer is not asked to perform in front of a group.",
  "The teenage voice is still changing, and that shapes the work. Technique matters more than range: breathing, a relaxed throat, and singing without pushing, so the voice develops instead of being forced.",
  "Repertoire is chosen with the student. Pop, musical theatre, soul and jazz are all workable, and songs are transposed into a key that fits the voice rather than copied from the recording.",
  "Many teenagers come with a specific goal: a school show, an audition, a first open mic, or a video they want to record. When there is a date, the lessons work backwards from it.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the singer's age, level and goal."],
 ["يدرّس محمد ناصر الغناء للمراهقين، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية. الدروس فردية، حتى لا يُطلب من المغني الخجول أن يؤدي أمام مجموعة.",
  "صوت المراهق ما زال في طور التغيّر، وهذا يحدد شكل العمل. التقنية أهم من المساحة: التنفس والحلق المرتخي والغناء دون دفع، حتى يتطور الصوت بدل أن يُجبر.",
  "يُختار الريبرتوار مع الطالب. البوب والمسرح الغنائي والسول والجاز كلها ممكنة، وتُنقل الأغاني إلى مقام يناسب الصوت بدل نسخها من التسجيل.",
  "كثير من المراهقين يأتون بهدف محدد: حفلة مدرسية أو اختبار أداء أو أول ظهور على مسرح مفتوح أو فيديو يريدون تسجيله. وعندما يكون هناك موعد، تُبنى الدروس بالعكس منه.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر عمر المغني ومستواه وهدفه."])
P["online-ear-training-lessons"]=("Online Ear Training Lessons: Sing and Hear in Tune","دروس تدريب الأذن أونلاين: غنِّ واسمع النغمة","Online ear training lessons","دروس تدريب الأذن أونلاين",
 "Online ear training with Moha: matching pitch, hearing intervals and chords, singing in tune and recognising maqam, one-to-one over video in Arabic or English.",
 "تدريب الأذن أونلاين مع محمد ناصر: مطابقة النغمة وسماع المسافات والكوردات والغناء بشكل صحيح وتمييز المقامات، فردياً بالفيديو بالعربية أو الإنجليزية.",
 ["Ear training is the skill behind everything else: knowing whether a note is in tune, hearing when a chord changes, and being able to sing what you hear in your head.",
  "Moha teaches it online, one-to-one, in Arabic or English, to singers and instrumentalists. It is also useful for oud and guitar players who learn by ear and want names for what they already recognise.",
  "Work starts with matching a pitch and holding it, then moves to intervals, then to simple chord progressions, then to singing a line back after hearing it once. For Arabic music the same work is applied to maqam, where the intervals are not the same as in a Western scale.",
  "Everything is done by ear first, with the voice or the instrument, and written down afterwards, so the names attach to sounds you can already produce.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He also teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with your instrument, your level and what you find hardest to hear."],
 ["تدريب الأذن هو المهارة التي تقف خلف كل شيء: أن تعرف إن كانت النغمة صحيحة، وتسمع متى يتغير الكورد، وتستطيع أن تغني ما تسمعه في رأسك.",
  "يدرّسه محمد ناصر أونلاين، فردياً، بالعربية أو الإنجليزية، للمغنين والعازفين. وهو مفيد أيضاً لعازفي العود والجيتار الذين يتعلمون بالسمع ويريدون أسماء لما يميزونه بالفعل.",
  "يبدأ العمل بمطابقة نغمة والثبات عليها، ثم المسافات، ثم تتابعات كوردات بسيطة، ثم غناء جملة بعد سماعها مرة واحدة. وفي الموسيقى العربية يُطبَّق العمل نفسه على المقام، حيث تختلف المسافات عن السلّم الغربي.",
  "كل شيء يُؤدّى بالسمع أولاً، بالصوت أو بالآلة، ويُكتب بعد ذلك، حتى ترتبط الأسماء بأصوات تستطيع إنتاجها بالفعل.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس أيضاً حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر آلتك ومستواك وما يصعب عليك سماعه."])
ART["how-to-practise-singing-quietly-at-home"]=("How to Practise Singing Quietly at Home","كيف تتدرّب على الغناء بهدوء في البيت","How to practise singing quietly at home","كيف تتدرّب على الغناء بهدوء في البيت",
 "How to practise singing at home without disturbing anyone: sing softly with support rather than whispering, use humming and lip trills, work on rhythm and words, and keep the voice healthy.",
 "كيف تتدرّب على الغناء في البيت دون إزعاج: غنِّ بهدوء مع دعم النفس لا بالهمس، واستخدم الطنين وتمرين الشفاه، واعمل على الإيقاع والكلمات، وحافظ على صحة صوتك.",
 ["Practising quietly is a real skill, and it is not the same as whispering. A soft, supported tone keeps the vocal folds together; a whisper leaves them apart and dries them, which is harder on the voice than quiet singing.",
  "Pick a time and keep it. Twenty minutes at the same hour each day is easier to defend to a household than an hour that keeps moving, and short regular practice works better anyway.",
  "Use the quiet part of the session for the things that do not need volume: rhythm, words, intervals, breathing, and marking where you breathe in each phrase.",
  "Start with a closed-mouth hum or lip trills. They are quiet, they warm the voice, and they train the same coordination you need at full volume.",
  "If you have to sing softly, keep the support the same as at full volume. The most common mistake is dropping the breath support when the volume drops, which moves the strain into the throat.",
  "Headphones with a backing track let you hear yourself at low volume without pushing to compete with the room.",
  "Before a performance, do at least one full-volume run somewhere you are allowed to be loud, a few days ahead. A song rehearsed only quietly feels like a different song when it is loud."],
 ["التدريب الهادئ مهارة حقيقية، وهو ليس همساً. النبرة الهادئة المدعومة تُبقي الحبال الصوتية مغلقة، أما الهمس فيتركها مفتوحة ويجففها، وهو أقسى على الصوت من الغناء الهادئ.",
  "اختر وقتاً والتزم به. عشرون دقيقة في الساعة نفسها كل يوم أسهل في التبرير لأهل البيت من ساعة يتغيّر موعدها، والتدريب القصير المنتظم أنفع على أي حال.",
  "استخدم الجزء الهادئ من الجلسة لما لا يحتاج صوتاً عالياً: الإيقاع والكلمات والمسافات والتنفس وتحديد مواضع أخذ النفس في كل جملة.",
  "ابدأ بالطنين بالفم المغلق أو تمرين الشفاه. فهي هادئة وتُحمّي الصوت وتدرّب التنسيق نفسه الذي تحتاجه بالصوت الكامل.",
  "إذا اضطررت للغناء بهدوء، أبقِ الدعم كما هو في الصوت العالي. الخطأ الأشهر هو إسقاط دعم النفس عند خفض الصوت، فينتقل الإجهاد إلى الحلق.",
  "السماعات مع موسيقى مصاحبة تتيح لك سماع نفسك بصوت منخفض دون أن تدفع صوتك لمنافسة الغرفة.",
  "قبل أي أداء، اعمل مرة واحدة على الأقل بالصوت الكامل في مكان يُسمح فيه بالعلو، قبل أيام. الأغنية التي تدرّبت بهدوء فقط تبدو أغنية أخرى عندما تعلو."])
P["how-to-practise-singing-quietly-at-home"]=ART["how-to-practise-singing-quietly-at-home"]
_LB_SLUGS|={"singing-lessons-for-teens","online-ear-training-lessons"}
_REL17={
"singing-lessons-for-teens":('<p>Related: <a href="/singing-lessons-for-beginners/">Singing lessons for beginners</a> · <a href="/kids-singing-lessons-cairo/">Kids singing lessons</a> · <a href="/vocal-coach-for-auditions/">Audition preparation</a></p>','<p>صفحات ذات صلة: <a href="/ar/singing-lessons-for-beginners/">دروس غناء للمبتدئين</a> · <a href="/ar/kids-singing-lessons-cairo/">دروس غناء للأطفال</a> · <a href="/ar/vocal-coach-for-auditions/">التحضير لاختبارات الأداء</a></p>'),
"online-ear-training-lessons":('<p>Related: <a href="/ear-training-for-singers/">Ear training for singers</a> · <a href="/learning-songs-by-ear/">Learning songs by ear</a> · <a href="/maqam-basics-for-beginners/">Maqam basics</a></p>','<p>صفحات ذات صلة: <a href="/ar/ear-training-for-singers/">تدريب الأذن للمغنين</a> · <a href="/ar/learning-songs-by-ear/">تعلّم الأغاني بالسمع</a> · <a href="/ar/maqam-basics-for-beginners/">أساسيات المقام</a></p>'),
"how-to-practise-singing-quietly-at-home":('<p>Related: <a href="/how-to-practice-singing-every-day/">How to practise singing every day</a> · <a href="/vocal-warm-up-routine-for-intermediate-singers/">Vocal warm-up routine</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-practice-singing-every-day/">كيف تتدرّب على الغناء كل يوم</a> · <a href="/ar/vocal-warm-up-routine-for-intermediate-singers/">روتين إحماء الصوت</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"ear-training-for-singers":('<p>Related: <a href="/online-ear-training-lessons/">Online ear training lessons</a> · <a href="/learning-songs-by-ear/">Learning songs by ear</a> · <a href="/sight-singing-for-beginners/">Sight-singing for beginners</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-ear-training-lessons/">دروس تدريب الأذن أونلاين</a> · <a href="/ar/learning-songs-by-ear/">تعلّم الأغاني بالسمع</a> · <a href="/ar/sight-singing-for-beginners/">الغناء من النوتة للمبتدئين</a></p>'),
"how-to-practice-singing-every-day":('<p>Related: <a href="/how-to-practise-singing-quietly-at-home/">How to practise quietly at home</a> · <a href="/building-a-weekly-practice-plan-for-music-students/">Building a weekly practice plan</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-practise-singing-quietly-at-home/">كيف تتدرّب بهدوء في البيت</a> · <a href="/ar/building-a-weekly-practice-plan-for-music-students/">بناء خطة تدريب أسبوعية</a> · <a href="/ar/blog/">كل المقالات</a></p>')}
_pw17=_HW2.write
class _Cap17:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write17(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw17(s,t)
    cap=_Cap17(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw17(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s5=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s5 in _REL17:
        _en,_ar=_REL17[_s5]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s5 in ("singing-lessons-for-teens","online-ear-training-lessons"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    if _s5=="singing-lessons":
        if _a:
            out=out.replace('<a href="/ar/vocal-coach/">مدرب صوت في القاهرة وأونلاين</a>','<a href="/ar/singing-lessons-for-teens/">دروس غناء للمراهقين</a>')
        else:
            out=out.replace('<a href="/vocal-coach/">Vocal coach in Cairo and online</a>','<a href="/singing-lessons-for-teens/">Singing lessons for teens</a>')
    return s.f.write(out)
_HW2.write=_write17

# --- Depth edit 18: singing-lessons + online-lessons get real sections (2026-12-03) ---
_DEEP18={
"singing-lessons":{
 "en":[("h2","What private singing lessons are for"),
  ("p","People come for three different reasons, and the lessons look different for each. Some want to sing the songs they love without feeling embarrassed. Some want range, control and a tone they can rely on. Some have a date: an audition, a wedding, a recording or a first gig."),
  ("p","The first lesson is used to find out which of those you are, and to hear what the voice is doing now. Nothing is promised in advance, because the voice in the room sets the plan."),
  ("h2","What a lesson contains"),
  ("p","Every lesson has the same shape: a short warm-up, one piece of technique, and then songs. The technique is chosen for what you need that week, not from a fixed curriculum."),
  ("p","The song is where the technique has to survive. If a phrase collapses in the song, the lesson goes back to that phrase, not back to the exercise."),
  ("p","Lessons are one-to-one, in Arabic or English, online or in person in Cairo by arrangement, and they run every day of the week."),
  ("h2","Practice between lessons"),
  ("p","The most useful thing you can do between lessons is short and daily: ten to twenty minutes with one specific aim, rather than an hour of singing along to recordings."),
  ("p","If you only have five minutes, warm up and work on the phrase you cannot sing yet. Leave the songs you already sing well for the days when you have more time.")],
 "ar":[("h2","لماذا تُؤخذ دروس الغناء الخاصة"),
  ("p","يأتي الناس لثلاثة أسباب مختلفة، ويختلف شكل الدرس مع كل سبب. بعضهم يريد أن يغنّي الأغاني التي يحبها دون إحراج. وبعضهم يريد مساحة وتحكماً ونبرة يمكن الاعتماد عليها. وبعضهم لديه موعد: اختبار أداء أو فرح أو تسجيل أو أول حفلة."),
  ("p","يُستخدم الدرس الأول لمعرفة أي هؤلاء أنت، ولسماع ما يفعله الصوت الآن. لا شيء يُوعَد به مسبقاً، لأن الصوت الحاضر هو الذي يحدد الخطة."),
  ("h2","ماذا يحتوي الدرس"),
  ("p","كل درس له الشكل نفسه: إحماء قصير، ثم فكرة تقنية واحدة، ثم أغانٍ. والفكرة تُختار لما تحتاجه هذا الأسبوع، لا من منهج ثابت."),
  ("p","الأغنية هي المكان الذي يجب أن تصمد فيه التقنية. وإذا انهارت جملة في الأغنية، يعود الدرس إلى تلك الجملة، لا إلى التمرين."),
  ("p","الدروس فردية، بالعربية أو الإنجليزية، أونلاين أو حضورياً في القاهرة بالاتفاق، وتُقدَّم طوال أيام الأسبوع."),
  ("h2","التدريب بين الدروس"),
  ("p","أنفع ما تفعله بين الدروس قصير ويومي: من عشر إلى عشرين دقيقة بهدف واحد محدد، لا ساعة من الغناء مع التسجيلات."),
  ("p","إذا كان لديك خمس دقائق فقط، فأحمِ صوتك واعمل على الجملة التي لا تستطيع غناءها بعد. واترك الأغاني التي تجيدها بالفعل للأيام التي فيها وقت أطول.")]},
"online-lessons":{
 "en":[("h2","How online lessons work"),
  ("p","A lesson is a video call, one-to-one, with nothing recorded unless you record it yourself. You need a phone or a laptop with a camera, headphones, and a room where you can be heard without an audience."),
  ("p","For instrument lessons the camera has to see your hands; for singing it has to see your posture and your mouth. Setting that up takes a minute and is worth doing once, properly."),
  ("h2","What to have ready before the first lesson"),
  ("p","For singing: a song you want to work on, and water. For piano or guitar: the instrument in tune. For oud: the oud tuned and the plectrum to hand. For theory: a notebook."),
  ("p","Tell him your level and what you want to be able to do at the end. A lesson built on a real goal moves faster than one built on a general wish to improve."),
  ("h2","Scheduling and time zones"),
  ("p","Lessons are scheduled in Cairo time and run every day of the week, so students in the Gulf, Europe and further east can be placed at an hour that works for them."),
  ("p","If a lesson has to move, a message on WhatsApp is enough; there is no booking system to fight with.")],
 "ar":[("h2","كيف تسير الدروس أونلاين"),
  ("p","الدرس مكالمة فيديو فردية، ولا يُسجَّل شيء إلا إذا سجّلته أنت بنفسك. تحتاج هاتفاً أو لابتوب بكاميرا وسماعات وغرفة يمكنك أن تُسمَع فيها دون جمهور."),
  ("p","في دروس الآلات يجب أن ترى الكاميرا يديك، وفي الغناء يجب أن ترى وضعية جسمك وفمك. ضبط ذلك يأخذ دقيقة ويستحق أن يُفعل مرة واحدة بشكل صحيح."),
  ("h2","ماذا تجهّز قبل الدرس الأول"),
  ("p","للغناء: أغنية تريد العمل عليها وماء. للبيانو أو الجيتار: آلة مضبوطة. للعود: عود مضبوط وريشة في متناول اليد. للنظريات: دفتر."),
  ("p","اذكر مستواك وما تريد أن تكون قادراً عليه في النهاية. الدرس المبني على هدف حقيقي يتقدم أسرع من درس مبني على رغبة عامة في التحسن."),
  ("h2","المواعيد وفروق التوقيت"),
  ("p","تُحدد المواعيد بتوقيت القاهرة وتُقدَّم طوال أيام الأسبوع، فيمكن وضع موعد مناسب للطلاب في الخليج وأوروبا وما هو أبعد شرقاً."),
  ("p","وإذا لزم تغيير موعد، فرسالة على واتساب تكفي؛ لا يوجد نظام حجز معقّد.")]}}
_pw18=_HW2.write
class _Cap18:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write18(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw18(s,t)
    cap=_Cap18(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw18(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s6=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s6 in _DEEP18 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP18[_s6]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write18

# --- Batch 19: online kids piano + online maqam lessons + voice-cracking guide (2026-12-03) ---
P["online-piano-lessons-for-kids"]=("Online Piano Lessons for Kids: First Notes at Home","دروس بيانو أونلاين للأطفال: أولى النغمات في البيت","Online piano lessons for kids","دروس بيانو أونلاين للأطفال",
 "Online piano lessons for children with Moha: the first notes, hand position, counting rhythm and short songs, one-to-one over video in Arabic or English.",
 "دروس بيانو أونلاين للأطفال مع محمد ناصر: النغمات الأولى ووضع اليد وعدّ الإيقاع وأغانٍ قصيرة، فردياً بالفيديو بالعربية أو الإنجليزية.",
 ["Moha teaches piano to children online, one-to-one over video, in Arabic or English, and in person in Cairo by arrangement.",
  "Young beginners start with the keyboard itself: where middle C is, how to sit at the right height, how to curve the hand without gripping, and how to press a key without locking the wrist.",
  "Reading comes alongside playing rather than before it. A child learns a note, plays it, and then sees it on the page, so the symbol attaches to a sound and a finger instead of a memorised letter.",
  "Lessons are short and built on songs the child recognises. Rhythm is counted out loud and clapped before it is played, which is the step children skip and the reason playing can sound unsure.",
  "For an online lesson you need a keyboard or piano, a seat at the right height, and a camera angle that shows both the keys and the child's hands. A parent nearby for the first lesson helps with the set-up.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the child's age and whether they have played before."],
 ["يدرّس محمد ناصر البيانو للأطفال أونلاين، فردياً بالفيديو، بالعربية أو الإنجليزية، وحضورياً في القاهرة بالاتفاق.",
  "المبتدئون الصغار يبدأون من الكيبورد نفسه: أين دو الوسطى، وكيف تجلس على الارتفاع المناسب، وكيف تقوّس اليد دون قبض، وكيف تضغط المفتاح دون أن يقفل الرسغ.",
  "تُؤخذ القراءة مع العزف لا قبله. يتعلم الطفل النغمة ويعزفها ثم يراها على الورقة، فيرتبط الرمز بصوت وأصبع بدل حرف محفوظ.",
  "الدروس قصيرة ومبنية على أغانٍ يعرفها الطفل. يُعدّ الإيقاع بصوت عالٍ ويُصفَّق قبل أن يُعزف، وهذه هي الخطوة التي يتخطاها الأطفال والسبب في أن العزف قد يبدو غير واثق.",
  "للدرس أونلاين تحتاج كيبورداً أو بيانو ومقعداً بالارتفاع المناسب وزاوية كاميرا تُظهر المفاتيح ويدَي الطفل. ووجود أحد الوالدين في الدرس الأول يساعد في التجهيز.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر عمر الطفل وهل عزف من قبل."])
P["online-maqam-lessons"]=("Online Maqam Lessons: Learn Arabic Maqam by Ear","دروس مقامات أونلاين: تعلّم المقام العربي بالسمع","Online maqam lessons","دروس مقامات أونلاين",
 "Online maqam lessons with Moha: Rast, Bayati, Hijaz, Nahawand and Kurd learned by ear, then used in phrases and taqsim, one-to-one in Arabic or English.",
 "دروس مقامات أونلاين مع محمد ناصر: راست وبياتي وحجاز ونهاوند وكرد بالسمع، ثم استخدامها في جُمل وتقاسيم، فردياً بالعربية أو الإنجليزية.",
 ["Maqam is not a scale played up and down. It is a set of intervals with a character, a habitual path and a way of coming to rest, and that is what the lessons work on.",
  "Moha teaches maqam online, one-to-one, in Arabic or English, to singers and to players of melodic instruments such as oud or violin, and to anyone who wants to improvise in Arabic music instead of copying a recording note for note.",
  "Work usually begins with the maqamat that carry most of the repertoire: Rast, Bayati, Hijaz, Nahawand and Kurd. Each one is learned by ear first, sung or played slowly, and then used in a short phrase.",
  "Taqsim comes once the intervals are in the ear: a short improvisation that visits the notes of the maqam in an order that sounds like the maqam rather than like a scale.",
  "Everything is done with the voice or the instrument and the theory follows the sound. Students who already read Western notation learn where the two systems meet and where they genuinely do not.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He also teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with your instrument, your level and the maqamat you already recognise."],
 ["المقام ليس سلّماً يُعزف صعوداً ونزولاً. هو مجموعة مسافات لها طابع ومسار معتاد وطريقة في الوصول إلى القرار، وهذا ما تعمل عليه الدروس.",
  "يدرّس محمد ناصر المقامات أونلاين، فردياً، بالعربية أو الإنجليزية، للمغنين وعازفي الآلات اللحنية مثل العود أو الكمان، ولكل من يريد أن يرتجل في الموسيقى العربية بدل نسخ تسجيل نغمة بنغمة.",
  "يبدأ العمل عادة بالمقامات التي تحمل معظم الريبرتوار: راست وبياتي وحجاز ونهاوند وكرد. كل مقام يُتعلَّم بالسمع أولاً، غناءً أو عزفاً بطيئاً، ثم يُستخدم في جملة قصيرة.",
  "يأتي التقاسيم بعد أن تستقر المسافات في الأذن: ارتجال قصير يزور نغمات المقام بترتيب يشبه المقام لا السلّم.",
  "كل شيء يُؤدّى بالصوت أو بالآلة والنظرية تتبع الصوت. والطلاب الذين يقرأون النوتة الغربية يتعلمون أين تلتقي المنظومتان وأين لا تلتقيان فعلاً.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس أيضاً حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر آلتك ومستواك والمقامات التي تميزها بالفعل."])
ART["how-to-deal-with-a-cracking-voice-while-singing"]=("Why Your Voice Cracks When You Sing","لماذا ينكسر الصوت أثناء الغناء","Why your voice cracks when you sing","لماذا ينكسر الصوت أثناء الغناء",
 "Why the voice cracks on a high note or a leap: what happens at the register change, why pushing makes it worse, and the exercises that smooth it out.",
 "لماذا ينكسر الصوت عند النغمة العالية أو القفزة: ماذا يحدث عند تغيّر المنطقة، ولماذا يزيد الدفع الأمر سوءاً، والتمارين التي تُنعّم الانتقال.",
 ["A crack is not a sign that the voice is broken. It is what happens when breath pressure and the adjustment of the vocal folds disagree at the moment of a register change, usually on a leap or on the note just above a comfortable range.",
  "The usual cause is pushing. The note sits above where the voice wants to change gear, and instead of letting it shift, the singer keeps the same weight and adds air. The folds cannot hold it, and the note breaks.",
  "The fix is to practise the change quietly. Sing the two notes either side of the break on a soft, connected tone, slowly, and let the voice shift where it wants to rather than where you have decided it should.",
  "Descending exercises work better than ascending ones here. Start above the break, come down through it on a hum or a lip trill, and repeat until the change stops feeling like an event.",
  "Vowel choice matters too. A wide-open vowel at the top pulls weight into the throat; narrowing the vowel slightly as you rise keeps the note lighter and easier to connect.",
  "If the crack only appears when you are tired, nervous, or after a long day of talking, the cause is usually fatigue or tension rather than technique, and the answer is rest and a proper warm-up rather than more practice.",
  "If the voice cracks constantly, hurts, or has been hoarse for more than two weeks, that is a reason to see a doctor rather than a singing teacher."],
 ["الانكسار ليس دليلاً على أن الصوت تالف. هو ما يحدث عندما يختلف ضغط النفس مع تعديل الحبال الصوتية في لحظة تغيّر المنطقة، وغالباً عند قفزة أو عند النغمة التي تعلو المساحة المريحة مباشرة.",
  "السبب المعتاد هو الدفع. تكون النغمة أعلى من الموضع الذي يريد الصوت أن يغيّر فيه سرعته، وبدل أن يدعه ينتقل يحتفظ المغني بالثقل نفسه ويزيد الهواء، فلا تستطيع الحبال ثباته فينكسر الصوت.",
  "الحل أن تتدرّب على الانتقال بهدوء. غنِّ النغمتين على جانبي موضع الانكسار بنبرة ناعمة متصلة، ببطء، ودع الصوت ينتقل حيث يريد لا حيث قررت أنت.",
  "التمارين الهابطة أنفع هنا من الصاعدة. ابدأ أعلى من موضع الانكسار وانزل عبره بالطنين أو بتمرين الشفاه، وكرّر حتى يتوقف الانتقال عن أن يكون حدثاً.",
  "اختيار حرف العلة مهم أيضاً. حرف العلة المفتوح في الأعلى يسحب ثقلاً إلى الحلق، وتضييق الحرف قليلاً مع الصعود يُبقي النغمة أخف وأسهل في الوصل.",
  "إذا كان الانكسار يظهر فقط عند التعب أو التوتر أو بعد يوم طويل من الكلام، فالسبب عادة إجهاد أو شدّ لا تقنية، والحل راحة وإحماء صحيح لا مزيد من التدريب.",
  "وإذا كان الصوت ينكسر باستمرار أو يؤلم أو بقي أجش أكثر من أسبوعين، فهذا سبب لزيارة طبيب لا مدرّس غناء."])
P["how-to-deal-with-a-cracking-voice-while-singing"]=ART["how-to-deal-with-a-cracking-voice-while-singing"]
_LB_SLUGS|={"online-piano-lessons-for-kids","online-maqam-lessons"}
_REL19={
"online-piano-lessons-for-kids":('<p>Related: <a href="/piano-lessons/">Piano lessons</a> · <a href="/kids-piano-lessons-cairo/">Kids piano lessons in Cairo</a> · <a href="/piano-hand-independence-and-voicing/">Hand independence on piano</a></p>','<p>صفحات ذات صلة: <a href="/ar/piano-lessons/">دروس البيانو</a> · <a href="/ar/kids-piano-lessons-cairo/">دروس بيانو للأطفال في القاهرة</a> · <a href="/ar/piano-hand-independence-and-voicing/">استقلال اليدين على البيانو</a></p>'),
"online-maqam-lessons":('<p>Related: <a href="/maqam-basics-for-beginners/">Maqam basics</a> · <a href="/arabic-vocal-coach/">Arabic vocal coach</a> · <a href="/rast-and-bayati-for-singers-and-oud-players/">Rast and Bayati</a></p>','<p>صفحات ذات صلة: <a href="/ar/maqam-basics-for-beginners/">أساسيات المقام</a> · <a href="/ar/arabic-vocal-coach/">مدرب صوت عربي</a> · <a href="/ar/rast-and-bayati-for-singers-and-oud-players/">راست وبياتي</a></p>'),
"how-to-deal-with-a-cracking-voice-while-singing":('<p>Related: <a href="/mixed-voice-and-register-transitions/">Register transitions</a> · <a href="/pitch-accuracy-exercises-for-singers/">Pitch accuracy exercises</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/mixed-voice-and-register-transitions/">الانتقال بين مناطق الصوت</a> · <a href="/ar/pitch-accuracy-exercises-for-singers/">تمارين دقة النغمة</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"piano-lessons":('<p>Related: <a href="/online-piano-lessons-for-kids/">Online piano lessons for kids</a> · <a href="/piano-lessons-for-adults/">Piano lessons for adults</a> · <a href="/piano-teacher-cairo/">Piano teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-piano-lessons-for-kids/">دروس بيانو أونلاين للأطفال</a> · <a href="/ar/piano-lessons-for-adults/">دروس بيانو للكبار</a> · <a href="/ar/piano-teacher-cairo/">مدرس بيانو في القاهرة</a></p>'),
"maqam-basics-for-beginners":('<p>Related: <a href="/online-maqam-lessons/">Online maqam lessons</a> · <a href="/rast-and-bayati-for-singers-and-oud-players/">Rast and Bayati</a> · <a href="/arabic-vocal-coach/">Arabic vocal coach</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-maqam-lessons/">دروس مقامات أونلاين</a> · <a href="/ar/rast-and-bayati-for-singers-and-oud-players/">راست وبياتي</a> · <a href="/ar/arabic-vocal-coach/">مدرب صوت عربي</a></p>'),
"mixed-voice-and-register-transitions":('<p>Related: <a href="/how-to-deal-with-a-cracking-voice-while-singing/">Why the voice cracks</a> · <a href="/vocal-warm-up-routine-for-intermediate-singers/">Vocal warm-up routine</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-deal-with-a-cracking-voice-while-singing/">لماذا ينكسر الصوت</a> · <a href="/ar/vocal-warm-up-routine-for-intermediate-singers/">روتين إحماء الصوت</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"pitch-accuracy-exercises-for-singers":('<p>Related: <a href="/how-to-deal-with-a-cracking-voice-while-singing/">Why the voice cracks</a> · <a href="/online-ear-training-lessons/">Online ear training lessons</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-deal-with-a-cracking-voice-while-singing/">لماذا ينكسر الصوت</a> · <a href="/ar/online-ear-training-lessons/">دروس تدريب الأذن أونلاين</a> · <a href="/ar/blog/">كل المقالات</a></p>')}
_pw19=_HW2.write
class _Cap19:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write19(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw19(s,t)
    cap=_Cap19(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw19(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s7=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s7 in _REL19:
        _en,_ar=_REL19[_s7]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s7 in ("online-piano-lessons-for-kids","online-maqam-lessons"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write19

# --- Depth edit 20: oud-lessons + music-theory get real sections (2026-12-03) ---
_DEEP20={
"oud-lessons":{
 "en":[("h2","Starting the oud"),
  ("p","The oud has no frets, so the first job is not speed but finding a note reliably. Beginners learn to tune by ear against a reference, to hold the instrument without clamping the soundboard, and to place the left hand by listening rather than by looking."),
  ("p","The risha comes next: how it is held, how much of it touches the strings, and how the same note changes when the angle of the pick changes. Most of what sounds unpolished in a beginner's playing is in the right hand, not the left."),
  ("h2","Maqam on the oud"),
  ("p","Arabic repertoire is built on maqam rather than on a Western scale, and the oud is where that becomes physical. The quarter-tone positions are found by ear and by muscle memory, and they are learned inside phrases rather than as isolated intervals."),
  ("p","Work usually starts with Rast, Bayati and Hijaz, then moves to Nahawand and Kurd, and to the modulations between them that make a taqsim sound like Arabic music rather than a scale study."),
  ("h2","Playing with other people"),
  ("p","Once a few pieces are steady, the oud is used for what it does best: accompanying a singer, following a maqam, and filling the space between phrases. That is a separate skill from playing solo, and it is practised against a singer's line rather than alone."),
  ("p","Lessons are one-to-one, online or in person in Cairo by arrangement, in Arabic or English, for children and adults.")],
 "ar":[("h2","البداية على العود"),
  ("p","العود بلا دساتين، لذلك المهمة الأولى ليست السرعة بل الوصول إلى النغمة بثقة. يتعلم المبتدئ ضبط العود بالسمع على نغمة مرجعية، ومسك الآلة دون كتم صندوق الصوت، ووضع اليد اليسرى بالسماع لا بالنظر."),
  ("p","تأتي الريشة بعد ذلك: كيف تُمسك، وكم تلامس من الأوتار، وكيف تتغير النغمة نفسها عندما تتغير زاوية الريشة. معظم ما يبدو غير مصقول في عزف المبتدئ في اليد اليمنى لا اليسرى."),
  ("h2","المقام على العود"),
  ("p","الريبرتوار العربي مبني على المقام لا على السلّم الغربي، والعود هو المكان الذي يصبح فيه ذلك جسدياً. مواضع ربع التون تُوجد بالسمع وبالذاكرة العضلية، وتُتعلَّم داخل الجُمل لا كمسافات منفصلة."),
  ("p","يبدأ العمل عادة براست وبياتي وحجاز، ثم ينتقل إلى نهاوند وكرد، وإلى التحويل بينها وهو ما يجعل التقاسيم تبدو موسيقى عربية لا دراسة سلالم."),
  ("h2","العزف مع الآخرين"),
  ("p","بعد أن تستقر بعض المقطوعات، يُستخدم العود لما يجيده: مصاحبة مغنٍّ، واتباع مقام، وملء المسافة بين الجُمل. وهذه مهارة منفصلة عن العزف المنفرد، وتُتدرَّب على خط غناء لا وحدها."),
  ("p","الدروس فردية، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، للأطفال والكبار.")]},
"music-theory":{
 "en":[("h2","What theory is for"),
  ("p","Theory is not a separate subject from playing. It is the naming system that lets you hear a chord change, recognise why a phrase sounds finished, and talk to other musicians without pointing at the keyboard."),
  ("p","It is also what makes learning by ear faster: once you can name what you are hearing, you can remember it and find it again."),
  ("h2","Where lessons start"),
  ("p","The starting point is your instrument, not a textbook page. A pianist usually starts from intervals and chord function, a guitarist from the same intervals laid out on the neck, a singer from scales and key and where the voice sits, and an oud player from maqam and the ajnas inside it."),
  ("p","Reading is taught when it is needed for what you actually want to do: a school exam, a choir, a band, or a piece you cannot learn by ear."),
  ("h2","How it connects to the other lessons"),
  ("p","Students who take theory alongside instrument or singing lessons usually move faster, because the same idea is met twice in one week, once at the instrument and once on paper."),
  ("p","Theory lessons are one-to-one, online, in Arabic or English, and they can be short: twenty to thirty minutes is enough for one clear idea and its exercise.")],
 "ar":[("h2","لماذا تُدرس النظرية"),
  ("p","النظرية ليست مادة منفصلة عن العزف. هي نظام التسمية الذي يتيح لك أن تسمع تغيّر الكورد، وتعرف لماذا تبدو الجملة منتهية، وتتكلم مع موسيقيين آخرين دون أن تشير إلى الكيبورد."),
  ("p","وهي أيضاً ما يجعل التعلم بالسمع أسرع: عندما تستطيع تسمية ما تسمعه تستطيع تذكّره وإيجاده مرة أخرى."),
  ("h2","من أين تبدأ الدروس"),
  ("p","نقطة البداية آلتك لا صفحة في كتاب. عازف البيانو يبدأ عادة من المسافات ووظيفة الكورد، وعازف الجيتار من المسافات نفسها موزعة على الرقبة، والمغني من السلالم والمقام وأين يجلس صوته، وعازف العود من المقام والأجناس داخله."),
  ("p","تُدرّس القراءة عندما تحتاجها لما تريد فعله فعلاً: امتحان مدرسي أو كورال أو فرقة أو مقطوعة لا تستطيع تعلمها بالسمع."),
  ("h2","كيف تتصل ببقية الدروس"),
  ("p","الطلاب الذين يأخذون النظرية مع دروس الآلة أو الغناء يتقدمون أسرع عادة، لأن الفكرة نفسها تُقابَل مرتين في الأسبوع: مرة على الآلة ومرة على الورق."),
  ("p","دروس النظرية فردية وأونلاين بالعربية أو الإنجليزية، ويمكن أن تكون قصيرة: من عشرين إلى ثلاثين دقيقة تكفي لفكرة واحدة واضحة وتمرينها.")]}}
_pw20=_HW2.write
class _Cap20:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write20(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw20(s,t)
    cap=_Cap20(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw20(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s8=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s8 in _DEEP20 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP20[_s8]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write20

# --- Batch 21: choir singers + online kids guitar + singing-with-a-cold guide (2026-12-03) ---
P["vocal-coach-for-choir-singers"]=("Vocal Coaching for Choir Singers","تدريب صوتي لمن يغنّون في الكورال","Vocal coaching for choir singers","تدريب صوتي لمن يغنّون في الكورال",
 "Vocal coaching for choir singers with Moha: blend and intonation, breathing at the conductor's tempo, holding your own part, and keeping the voice healthy through long rehearsals.",
 "تدريب صوتي لمن يغنّون في الكورال مع محمد ناصر: الاندماج وضبط النغمة، والتنفس على سرعة القائد، والثبات على صوتك، وحفظ صحة الصوت في التدريبات الطويلة.",
 ["Choir singing asks for something different from solo singing: a sound that blends, an ear that holds its own line while other people sing something else, and a voice that survives a long rehearsal without strain.",
  "Moha coaches choir singers one-to-one, online or in person in Cairo by arrangement, in Arabic or English. The work is individual even though the goal is a section that sounds like one voice.",
  "Typical work covers intonation in the middle of a chord rather than alone, breath that lasts a whole phrase at the conductor's tempo, vowels matched to the rest of the section, and the difference between singing quietly and singing without support.",
  "Holding a part is a separate skill and it is trained separately: singing your line against a recorded other part until the other part stops pulling you off it.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with your voice part, your choir and what you find hardest."],
 ["الغناء في الكورال يطلب شيئاً مختلفاً عن الغناء المنفرد: صوتاً يندمج، وأذناً تحتفظ بخطها بينما يغني غيرك شيئاً آخر، وصوتاً يصمد في تدريب طويل دون إجهاد.",
  "يدرّب محمد ناصر من يغنّون في الكورال فردياً، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية. العمل فردي وإن كان الهدف قسمًا يبدو كصوت واحد.",
  "يشمل العمل عادة ضبط النغمة في وسط الكورد لا منفردة، ونفساً يكفي جملة كاملة على سرعة القائد، وحروف علة مطابقة لبقية القسم، والفرق بين الغناء بهدوء والغناء بلا دعم.",
  "الثبات على صوتك مهارة منفصلة وتُدرَّب منفصلة: أن تغني خطك مقابل خط آخر مسجّل حتى يتوقف الخط الآخر عن سحبك إليه.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر صوتك في الكورال والكورال الذي تغني فيه وما يصعب عليك."])
P["online-guitar-lessons-for-kids"]=("Online Guitar Lessons for Kids","دروس جيتار أونلاين للأطفال","Online guitar lessons for kids","دروس جيتار أونلاين للأطفال",
 "Online guitar lessons for children with Moha: the right-sized instrument, the first chords and clean changes, strumming and songs they know, one-to-one over video.",
 "دروس جيتار أونلاين للأطفال مع محمد ناصر: آلة بالمقاس المناسب، وأول الكوردات وتغييراتها النظيفة، والسترَمينج وأغانٍ يعرفونها، فردياً بالفيديو.",
 ["Moha teaches guitar to children online, one-to-one over video, in Arabic or English, and in person in Cairo by arrangement.",
  "The first practical question is the instrument. A full-size guitar is too big for most young children, and a guitar that hurts to hold is the fastest way to lose interest; a smaller body or a shorter scale with light strings makes the first months much easier.",
  "Beginners start with one chord, then a second, then the change between them. The change is practised in the air first and then with a single strum, so the hand learns the movement before it has to keep time.",
  "Strumming is taught with the right hand on muted strings, so rhythm can be learned without waiting for the left hand to catch up.",
  "Songs are chosen from what the child already listens to, transposed into a key whose chords they can play now rather than in a year.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the child's age and what guitar they have."],
 ["يدرّس محمد ناصر الجيتار للأطفال أونلاين، فردياً بالفيديو، بالعربية أو الإنجليزية، وحضورياً في القاهرة بالاتفاق.",
  "أول سؤال عملي هو الآلة. الجيتار بالمقاس الكامل كبير على معظم الأطفال الصغار، والجيتار الذي يؤلم عند حمله أسرع طريق لفقدان الاهتمام؛ فالجسم الأصغر أو المقاس الأقصر مع أوتار خفيفة يجعل الأشهر الأولى أسهل بكثير.",
  "يبدأ المبتدئ بكورد واحد ثم ثانٍ ثم التغيير بينهما. يُتدرَّب على التغيير في الهواء أولاً ثم بضربة واحدة، حتى تتعلم اليد الحركة قبل أن تُطلب منها المحافظة على الإيقاع.",
  "يُدرَّس السترَمينج باليد اليمنى على أوتار مكتومة، حتى يتعلم الطفل الإيقاع دون انتظار اليد اليسرى.",
  "تُختار الأغاني من الذي يسمعه الطفل بالفعل، وتُنقل إلى مقام كورداته في متناوله الآن لا بعد سنة.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر عمر الطفل ونوع الجيتار لديه."])
ART["how-to-sing-with-a-cold"]=("How to Sing With a Cold (and When Not To)","كيف تغني وأنت مصاب بالبرد (ومتى لا تغني)","How to sing with a cold","كيف تغني وأنت مصاب بالبرد",
 "What to do when you have to sing with a cold: what changes in the voice, how to warm up gently, what to avoid, and when cancelling is the right decision.",
 "ما تفعله إذا اضطررت للغناء وأنت مصاب بالبرد: ما يتغير في الصوت، وكيف تُحمّي بهدوء، وما تتجنبه، ومتى يكون الإلغاء القرار الصحيح.",
 ["A cold changes the instrument. Swelling in the throat and sinuses makes the folds heavier, the resonance different and the pitch harder to control, so the voice you have this week is not the voice you practised with.",
  "The first decision is whether to sing at all. If the voice is hoarse, if speaking is an effort, or if there is pain, singing will not clear it and can make the recovery longer.",
  "If you do have to sing, reduce the range before you reduce the volume. Take the song down a tone or two, drop the highest phrases, and keep the middle of the voice where it takes the least effort.",
  "Warm up gently and briefly: humming, lip trills and a few slides, no more. A long warm-up on a tired voice spends the voice you need for the performance itself.",
  "Avoid the things that make it worse: whispering, hard throat-clearing, very cold drinks, and singing over a room that is louder than you are.",
  "Water helps more than any home remedy, and steam can ease the feeling of dryness without fixing anything underneath it.",
  "Afterwards, rest the voice properly. Most of the damage from singing on a cold happens in the days after, when the voice goes back to normal use while it is still recovering."],
 ["البرد يغيّر الآلة. التورم في الحلق والجيوب يجعل الحبال أثقل والرنين مختلفاً والنغمة أصعب في التحكم، فالصوت الذي لديك هذا الأسبوع ليس الصوت الذي تدرّبت به.",
  "القرار الأول هو هل تغني أصلاً. إذا كان الصوت أجش، أو كان الكلام مجهوداً، أو كان هناك ألم، فالغناء لن ينظّف الصوت وقد يطيل فترة التعافي.",
  "إذا اضطررت للغناء، قلّل المساحة قبل أن تقلل الصوت. انزل بالأغنية توناً أو تونين، واحذف أعلى الجُمل، وأبقِ وسط الصوت حيث الجهد الأقل.",
  "أحمِ صوتك بهدوء وقصيراً: طنين وتمرين شفاه وبعض الانزلاقات، لا أكثر. الإحماء الطويل على صوت متعب يستهلك الصوت الذي تحتاجه للأداء نفسه.",
  "تجنّب ما يزيد الأمر سوءاً: الهمس، وتنظيف الحلق بقوة، والمشروبات شديدة البرودة، والغناء فوق غرفة أعلى من صوتك.",
  "الماء يفيد أكثر من أي علاج منزلي، والبخار يخفف الإحساس بالجفاف دون أن يصلح ما تحته.",
  "بعد ذلك أرِح الصوت فعلاً. معظم الضرر من الغناء مع البرد يحدث في الأيام التالية، عندما يعود الصوت إلى استخدامه الطبيعي وهو ما زال يتعافى."])
P["how-to-sing-with-a-cold"]=ART["how-to-sing-with-a-cold"]
_LB_SLUGS|={"vocal-coach-for-choir-singers","online-guitar-lessons-for-kids"}
_REL21={
"vocal-coach-for-choir-singers":('<p>Related: <a href="/singing-lessons/">Singing lessons</a> · <a href="/pitch-accuracy-exercises-for-singers/">Pitch accuracy exercises</a> · <a href="/vocal-coach/">Vocal coach in Cairo and online</a></p>','<p>صفحات ذات صلة: <a href="/ar/singing-lessons/">دروس الغناء</a> · <a href="/ar/pitch-accuracy-exercises-for-singers/">تمارين دقة النغمة</a> · <a href="/ar/vocal-coach/">مدرب صوت في القاهرة وأونلاين</a></p>'),
"online-guitar-lessons-for-kids":('<p>Related: <a href="/guitar-lessons/">Guitar lessons</a> · <a href="/online-guitar-lessons/">Online guitar lessons</a> · <a href="/guitar-clean-chord-changes-and-barre-chords/">Clean chord changes</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-lessons/">دروس الجيتار</a> · <a href="/ar/online-guitar-lessons/">دروس جيتار أونلاين</a> · <a href="/ar/guitar-clean-chord-changes-and-barre-chords/">تغييرات الكوردات النظيفة</a></p>'),
"how-to-sing-with-a-cold":('<p>Related: <a href="/vocal-health-tips-for-singers/">Vocal health tips</a> · <a href="/voice-care-for-singers/">Voice care</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/vocal-health-tips-for-singers/">نصائح لصحة الصوت</a> · <a href="/ar/voice-care-for-singers/">العناية بالصوت</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"vocal-coaching":('<p>Related: <a href="/vocal-coach-for-choir-singers/">Coaching for choir singers</a> · <a href="/voice-training/">Voice training</a> · <a href="/singing-lessons/">Singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/vocal-coach-for-choir-singers/">تدريب لمن يغنّون في الكورال</a> · <a href="/ar/voice-training/">تدريب الصوت</a> · <a href="/ar/singing-lessons/">دروس الغناء</a></p>'),
"guitar-lessons":('<p>Related: <a href="/online-guitar-lessons-for-kids/">Online guitar lessons for kids</a> · <a href="/online-guitar-lessons/">Online guitar lessons</a> · <a href="/guitar-for-beginners/">Guitar for beginners</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-guitar-lessons-for-kids/">دروس جيتار أونلاين للأطفال</a> · <a href="/ar/online-guitar-lessons/">دروس جيتار أونلاين</a> · <a href="/ar/guitar-for-beginners/">الجيتار للمبتدئين</a></p>'),
"music-lessons-for-children":('<p>Related: <a href="/online-guitar-lessons-for-kids/">Online guitar lessons for kids</a> · <a href="/online-piano-lessons-for-kids/">Online piano lessons for kids</a> · <a href="/kids-singing-lessons-cairo/">Kids singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-guitar-lessons-for-kids/">دروس جيتار أونلاين للأطفال</a> · <a href="/ar/online-piano-lessons-for-kids/">دروس بيانو أونلاين للأطفال</a> · <a href="/ar/kids-singing-lessons-cairo/">دروس غناء للأطفال</a></p>'),
"vocal-health-tips-for-singers":('<p>Related: <a href="/how-to-sing-with-a-cold/">How to sing with a cold</a> · <a href="/voice-care-for-singers/">Voice care</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-with-a-cold/">كيف تغني وأنت مصاب بالبرد</a> · <a href="/ar/voice-care-for-singers/">العناية بالصوت</a> · <a href="/ar/blog/">كل المقالات</a></p>')}
_pw21=_HW2.write
class _Cap21:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write21(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw21(s,t)
    cap=_Cap21(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw21(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s9=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s9 in _REL21:
        _en,_ar=_REL21[_s9]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s9 in ("vocal-coach-for-choir-singers","online-guitar-lessons-for-kids"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write21

# --- Depth edit 22: drums-lessons + guitar-lessons get real sections (2026-12-03) ---
_DEEP22={
"drums-lessons":{
 "en":[("h2","The first things a drummer learns"),
  ("p","Before any groove: how to hold the stick, where to strike the drum, how to use the wrist rather than the whole arm, and how to keep the hi-hat foot steady while the hands do something else."),
  ("p","Coordination is the real beginner problem, not speed. Each limb gets one job, then two are joined, then the third, and the tempo stays slow until the movement is automatic."),
  ("h2","Reading, playing by ear, or both"),
  ("p","Some students want to read charts and play in a school band or a church group; others want to play along with songs they love. Both are workable, and the choice changes the order of the material, not the standard."),
  ("p","Rudiments are introduced as tools rather than as homework: a single stroke roll, a double stroke, a paradiddle, each one used inside a groove in the same week it is learned."),
  ("h2","Practising without a kit"),
  ("p","Most people practising at home cannot play at full volume. A practice pad covers the hands, and the feet can be trained on the floor with a metronome, so a week without a kit is not a lost week."),
  ("p","Lessons are one-to-one, online or in person in Cairo by arrangement, in Arabic or English, for children and adults.")],
 "ar":[("h2","أول ما يتعلمه عازف الدرامز"),
  ("p","قبل أي جروف: كيف يُمسك العصا، وأين يُضرب الطبل، وكيف تُستخدم الرسغ بدل الذراع كلها، وكيف تبقى قدم الهاي هات ثابتة بينما تفعل اليدان شيئاً آخر."),
  ("p","التناسق هو مشكلة المبتدئ الحقيقية لا السرعة. كل طرف يأخذ مهمة واحدة، ثم تُجمع اثنتان، ثم الثالثة، ويبقى الإيقاع بطيئاً حتى تصبح الحركة تلقائية."),
  ("h2","القراءة أم العزف بالسمع"),
  ("p","بعض الطلاب يريدون قراءة النوتة والعزف في فرقة مدرسية أو مجموعة؛ وآخرون يريدون العزف مع أغانٍ يحبونها. الاثنان ممكنان، والاختيار يغيّر ترتيب المادة لا مستواها."),
  ("p","تُقدَّم التمارين الأساسية كأدوات لا كواجب: الرول البسيط، والرول المزدوج، والباراديدل، وكل واحد يُستخدم داخل جروف في الأسبوع نفسه الذي يُتعلم فيه."),
  ("h2","التدريب بلا طقم درامز"),
  ("p","معظم من يتدربون في البيت لا يستطيعون العزف بالصوت الكامل. الوسادة التدريبية تغطي اليدين، ويمكن تدريب القدمين على الأرض مع مترونوم، فأسبوع بلا طقم ليس أسبوعاً ضائعاً."),
  ("p","الدروس فردية، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، للأطفال والكبار.")]},
"guitar-lessons":{
 "en":[("h2","Where guitar lessons start"),
  ("p","Beginners start with the two things that make everything else possible: a clean chord, and a change you can land without stopping. Speed and songs come after that, not before."),
  ("p","The first weeks are deliberately narrow: a few open chords, one strumming pattern, and one song that uses them. A student who can play one song from start to finish keeps going; a student with twenty half-learned songs usually does not."),
  ("h2","Right hand, left hand"),
  ("p","Most of what sounds wrong in a beginner's playing is in the right hand: too much attack, uneven strumming, or a pick held so tightly that the strings choke. The left hand usually gets the blame."),
  ("p","Both hands are trained separately and then together, which is why a practice plan has a strumming exercise and a chord exercise, not only songs."),
  ("h2","Where it goes next"),
  ("p","After the open chords come barre chords, which need a different kind of pressure and a guitar that is set up properly; then scales and the first improvisation; then fingerstyle, if that is the direction you want."),
  ("p","Lessons are one-to-one, online or in person in Cairo by arrangement, in Arabic or English, for children and adults.")],
 "ar":[("h2","من أين تبدأ دروس الجيتار"),
  ("p","يبدأ المبتدئ بالأمرين اللذين يجعلان كل شيء آخر ممكناً: كورد نظيف، وتغيير تصل إليه دون توقف. السرعة والأغاني تأتي بعد ذلك لا قبله."),
  ("p","الأسابيع الأولى ضيقة بقصد: بعض الكوردات المفتوحة، ونمط سترَمينج واحد، وأغنية واحدة تستخدمها. الطالب الذي يعزف أغنية كاملة من أولها إلى آخرها يكمل؛ والطالب الذي لديه عشرون أغنية نصف متعلمة عادة لا يكمل."),
  ("h2","اليد اليمنى واليد اليسرى"),
  ("p","معظم ما يبدو خطأً في عزف المبتدئ في اليد اليمنى: هجوم زائد، أو سترَمينج غير منتظم، أو ريشة ممسوكة بشدة تخنق الأوتار. واليد اليسرى هي التي تُلام عادة."),
  ("p","تُدرَّب اليدان منفصلتين ثم معاً، ولهذا تحتوي خطة التدريب على تمرين سترَمينج وتمرين كوردات لا على أغانٍ فقط."),
  ("h2","إلى أين يتجه بعد ذلك"),
  ("p","بعد الكوردات المفتوحة تأتي كوردات البار، وهي تحتاج نوعاً مختلفاً من الضغط وجيتاراً مضبوطاً جيداً؛ ثم السلالم وأول ارتجال؛ ثم أسلوب الأصابع إن كان هذا هو الاتجاه الذي تريده."),
  ("p","الدروس فردية، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، للأطفال والكبار.")]}}
_pw22=_HW2.write
class _Cap22:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write22(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw22(s,t)
    cap=_Cap22(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw22(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s10=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s10 in _DEEP22 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP22[_s10]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write22

# --- Batch 23: drums for kids + piano for singers + first-lesson guide (2026-12-03) ---
P["drum-lessons-for-kids"]=("Drum Lessons for Kids","دروس درامز للأطفال","Drum lessons for kids in Cairo and online","دروس درامز للأطفال في القاهرة وأونلاين",
 "Drum lessons for children with Moha: a kit that fits the child, the first groove, coordination before speed, and how to practise at home without filling the flat with noise.",
 "دروس درامز للأطفال مع محمد ناصر: طقم يناسب الطفل، وأول جروف، والتنسيق قبل السرعة، وكيف يتدرب في البيت دون أن يمتلئ الشقة بالصوت.",
 ["Moha teaches drums to children, online over video or in person in Cairo by arrangement, in Arabic or English.",
  "The kit matters more than parents expect. A child sitting on an adult throne with the pedals out of reach learns to play around the kit instead of on it, so the first thing to fix is height: throne up, snare and hi-hat at the right level, pedals where the feet actually land.",
  "The first lesson is usually one groove, hi-hat in eighths with kick and snare in the middle, played slowly with a metronome until the child can keep it going while talking. Being able to talk over a groove is the honest test of whether it has been learned.",
  "Speed comes from coordination, not from effort. Hands are trained separately from feet first and then together, and the tempo only goes up when the pattern survives at the tempo it is already at.",
  "Noise is the usual worry at home. A practice pad covers the hands and the feet can be practised on the floor with a metronome, so a week without a full kit is not a lost week. Muted cymbals or a small electronic kit are worth looking at before a full acoustic kit goes into a flat.",
  "Children are taught both reading and playing by ear: simple charts so they can learn from a page, and songs they know so the ear develops alongside the hands.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the child's age and what they have to practise on."],
 ["يدرّس محمد ناصر الدرامز للأطفال، أونلاين بالفيديو أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية.",
  "الطقم أهم مما يتوقع الأهل. الطفل الجالس على كرسي بمقاس الكبار والبدالات بعيدة عن قدميه يتعلم العزف حول الطقم لا عليه، فأول ما يُضبط هو الارتفاع: الكرسي أعلى، والسنير والهاي هات في المستوى الصحيح، والبدالات حيث تصل القدم فعلاً.",
  "الدرس الأول عادة جروف واحد: هاي هات على الأثمن مع الكيك والسنير في المنتصف، يُعزف ببطء مع مترونوم حتى يستطيع الطفل إبقاءه وهو يتكلم. القدرة على الكلام فوق الجروف هي الاختبار الصادق لتعلمه.",
  "السرعة تأتي من التنسيق لا من المجهود. تُدرَّب اليدان منفصلتين عن القدمين أولاً ثم معاً، ولا ترتفع السرعة إلا حين يصمد النمط على السرعة التي هو عليها.",
  "الصوت هو القلق المعتاد في البيت. الوسادة التدريبية تغطي اليدين، والقدمان يمكن تدريبهما على الأرض مع مترونوم، فأسبوع بلا طقم كامل ليس أسبوعاً ضائعاً. والصنجات المكتومة أو الطقم الإلكتروني الصغير جديران بالنظر قبل إدخال طقم أكوستيك كامل في شقة.",
  "يتعلم الطفل القراءة والسمع معاً: تدوينات بسيطة ليتعلم من الصفحة، وأغانٍ يعرفها لتنمو الأذن مع اليدين.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر عمر الطفل وما لديه للتدريب عليه."])
P["piano-for-singers"]=("Piano for Singers","البيانو للمغنين","Piano for singers: accompanying yourself","البيانو للمغنين: مصاحبة نفسك",
 "Piano lessons for singers who want to accompany themselves: chords from the vocal line, simple patterns that survive while you sing, and playing a song in the key you actually sing it in.",
 "دروس بيانو للمغنين الذين يريدون مصاحبة أنفسهم: كوردات من خط الغناء، وأنماط بسيطة تصمد أثناء الغناء، والعزف في المقام الذي تغني به فعلاً.",
 ["Moha teaches piano to singers, online or in person in Cairo by arrangement, in Arabic or English. The aim is not to make a pianist out of a singer; it is to make a singer who can sit at a piano and accompany themselves.",
  "A singer learning piano does not need the pianist's route. The work starts from chords and from the vocal line rather than from scales and pieces, and it moves in the direction the songs need.",
  "The first useful skill is finding the key. Singers often learn a song in the key it was recorded in, which may sit badly on their voice, and being able to move a song into a comfortable key is the most practical thing the piano gives a singer.",
  "Accompaniment patterns stay simple: a bass note, a chord, and a rhythm the right hand can keep while the mouth is busy. Simple and steady sounds better under a voice than busy and shaky, and it is what an audience hears.",
  "Singing and playing at once is trained in order: the pattern first, until it needs no attention, then the voice one phrase at a time, starting with the phrase that is easiest to sing rather than the first one in the song.",
  "Singers who already read a little work on voicing, so the accompaniment stays under the melody instead of competing with it, and on pedal, which is the difference between a muddy accompaniment and a clear one.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with a song you want to accompany yourself on."],
 ["يدرّس محمد ناصر البيانو للمغنين، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية. الهدف ليس صناعة عازف بيانو من مغنٍّ، بل مغنٍّ يستطيع الجلوس إلى البيانو ومصاحبة نفسه.",
  "المغني الذي يتعلم البيانو لا يحتاج طريق عازف البيانو. يبدأ العمل من الكوردات ومن خط الغناء لا من السلالم والقطع، ويتحرك في الاتجاه الذي تحتاجه الأغاني.",
  "أول مهارة مفيدة هي إيجاد المقام. كثيراً ما يتعلم المغني الأغنية في المقام الذي سُجلت به، وقد لا يناسب صوته، والقدرة على نقل الأغنية إلى مقام مريح هي أنفع ما يمنحه البيانو للمغني.",
  "أنماط المصاحبة تبقى بسيطة: نغمة باس وكورد وإيقاع تستطيع اليد اليمنى إبقاءه والفم مشغول. البسيط والثابت يبدو تحت الصوت أفضل من المزدحم والمهتز، وهو ما يسمعه الجمهور.",
  "الغناء والعزف معاً يُدرَّبان بالترتيب: النمط أولاً حتى لا يحتاج انتباهاً، ثم الصوت جملة جملة، بدءاً بالجملة الأسهل في الغناء لا الأولى في الأغنية.",
  "من يقرأ قليلاً بالفعل يعمل على إبراز اللحن، حتى تبقى المصاحبة تحت اللحن لا تنافسه، وعلى الدواسة، وهي الفرق بين مصاحبة عكرة ومصاحبة واضحة.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر أغنية تريد أن تصاحب نفسك عليها."])
ART["how-to-prepare-for-your-first-singing-lesson"]=("How to Prepare for Your First Singing Lesson","كيف تستعد لأول درس غناء","How to prepare for your first singing lesson","كيف تستعد لأول درس غناء",
 "What to bring, what to sing and what actually happens in a first singing lesson, so the hour goes on your voice instead of on deciding what to do.",
 "ما تحضره، وما تغنيه، وما يحدث فعلاً في أول درس غناء، حتى تذهب الساعة إلى صوتك لا إلى اختيار ما نفعله.",
 ["A first lesson needs less preparation than people think, but a little of it changes what the hour can do.",
  "Bring a song you already sing. Not the hardest one, and not one picked to impress: something you know well enough to sing without reading the words. It gives the teacher a real starting point, and it shows habits that a scale cannot.",
  "Bring a second song in a different style if you have one. A ballad and an upbeat song, or something in Arabic and something in English, show two different uses of the same voice and usually make the first diagnosis faster.",
  "You do not need to know your vocal range or your voice type. Part of the first lesson is finding out, and a label guessed in advance only gets in the way. What helps is knowing roughly where singing starts to feel tight, and saying so.",
  "Say what you actually want out of it, in plain words: to sing in tune, to stop losing your voice after a long night, to prepare one song for an audition, or to be able to sing in front of people without your throat closing. The answer changes what gets worked on first.",
  "Expect to sing, and expect to be corrected. A first lesson is usually some singing, some listening and one or two things to work on, not a performance. Singing badly in the first lesson is normal and is the reason the lesson exists.",
  "Bring water at room temperature, and avoid a heavy meal or a lot of coffee right before. Neither will ruin a lesson, but both make singing less comfortable than it needs to be.",
  "If the lesson is online, test the setup beforehand: headphones, a room with some soft furnishing, and the device somewhere you can stand up and move away from."],
 ["أول درس يحتاج استعداداً أقل مما يتصور الناس، لكن القليل منه يغيّر ما يمكن أن تفعله الساعة.",
  "أحضر أغنية تغنيها بالفعل. ليست الأصعب، وليست المختارة للإبهار: شيء تعرفه جيداً بما يكفي لتغنيه دون قراءة الكلمات. يعطي المدرّب نقطة بداية حقيقية، ويكشف عادات لا يكشفها أي تمرين.",
  "أحضر أغنية ثانية بأسلوب مختلف إن كانت لديك. أغنية هادئة وأخرى سريعة، أو واحدة بالعربية وواحدة بالإنجليزية، تُظهر استخدامين مختلفين للصوت نفسه وتجعل التشخيص الأول أسرع عادة.",
  "لا تحتاج أن تعرف مساحتك الصوتية أو نوع صوتك. جزء من الدرس الأول هو اكتشاف ذلك، والتصنيف المُخمَّن مسبقاً يعطّل العمل. المفيد أن تعرف تقريباً أين يبدأ الصوت في الشدّ، وأن تقول ذلك.",
  "قل ما تريده فعلاً بكلمات بسيطة: أن تغني بنغمة صحيحة، أو أن تتوقف عن فقدان صوتك بعد سهرة طويلة، أو أن تحضّر أغنية واحدة لاختبار، أو أن تغني أمام الناس دون أن ينغلق حلقك. الجواب يغيّر ما نعمل عليه أولاً.",
  "توقّع أن تغني وأن تُصحَّح. الدرس الأول عادة غناء واستماع وشيئان للعمل عليهما، لا أداء. الغناء السيئ في الدرس الأول طبيعي وهو سبب وجود الدرس.",
  "أحضر ماءً بدرجة حرارة الغرفة، وتجنّب وجبة ثقيلة أو كثيراً من القهوة قبل الدرس مباشرة. لا شيء من هذا يفسد الدرس، لكنهما يجعلان الغناء أقل راحة مما يجب.",
  "إن كان الدرس أونلاين، اختبر التجهيز مسبقاً: سماعات، وغرفة فيها بعض الأثاث الناعم، والجهاز في مكان تستطيع الوقوف فيه والابتعاد عنه."])
P["how-to-prepare-for-your-first-singing-lesson"]=ART["how-to-prepare-for-your-first-singing-lesson"]
_LB_SLUGS|={"drum-lessons-for-kids","piano-for-singers"}
_REL23={
"drum-lessons-for-kids":('<p>Related: <a href="/drums-lessons/">Drum lessons</a> · <a href="/online-drum-lessons/">Online drum lessons</a> · <a href="/drum-rudiments-and-groove-practice/">Rudiments and groove practice</a></p>','<p>صفحات ذات صلة: <a href="/ar/drums-lessons/">دروس الدرامز</a> · <a href="/ar/online-drum-lessons/">دروس درامز أونلاين</a> · <a href="/ar/drum-rudiments-and-groove-practice/">الرودمنتس والجروف</a></p>'),
"piano-for-singers":('<p>Related: <a href="/piano-lessons/">Piano lessons</a> · <a href="/singing-while-playing-guitar-or-piano/">Singing while playing</a> · <a href="/piano-hand-independence-and-voicing/">Hand independence and voicing</a></p>','<p>صفحات ذات صلة: <a href="/ar/piano-lessons/">دروس البيانو</a> · <a href="/ar/singing-while-playing-guitar-or-piano/">الغناء مع العزف</a> · <a href="/ar/piano-hand-independence-and-voicing/">استقلال اليدين وإبراز اللحن</a></p>'),
"how-to-prepare-for-your-first-singing-lesson":('<p>Related: <a href="/singing-lessons-for-beginners/">Singing lessons for beginners</a> · <a href="/how-to-warm-up-your-voice/">How to warm up your voice</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/singing-lessons-for-beginners/">دروس غناء للمبتدئين</a> · <a href="/ar/how-to-warm-up-your-voice/">كيف تحمي صوتك</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"drums-lessons":('<p>Related: <a href="/drum-lessons-for-kids/">Drum lessons for kids</a> · <a href="/online-drum-lessons/">Online drum lessons</a> · <a href="/drums-teacher-cairo/">Drums teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/drum-lessons-for-kids/">دروس درامز للأطفال</a> · <a href="/ar/online-drum-lessons/">دروس درامز أونلاين</a> · <a href="/ar/drums-teacher-cairo/">مدرّس درامز في القاهرة</a></p>'),
"piano-hand-independence-and-voicing":('<p>Related: <a href="/piano-for-singers/">Piano for singers</a> · <a href="/piano-lessons/">Piano lessons</a> · <a href="/piano-teacher-cairo/">Piano teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/piano-for-singers/">البيانو للمغنين</a> · <a href="/ar/piano-lessons/">دروس البيانو</a> · <a href="/ar/piano-teacher-cairo/">مدرّس بيانو في القاهرة</a></p>'),
"music-lessons-for-kids-how-to-start":('<p>Related: <a href="/drum-lessons-for-kids/">Drum lessons for kids</a> · <a href="/music-lessons-for-children/">Music lessons for children</a> · <a href="/kids-singing-lessons-cairo/">Kids singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/drum-lessons-for-kids/">دروس درامز للأطفال</a> · <a href="/ar/music-lessons-for-children/">دروس موسيقى للأطفال</a> · <a href="/ar/kids-singing-lessons-cairo/">دروس غناء للأطفال</a></p>'),
"how-to-warm-up-your-voice":('<p>Related: <a href="/how-to-prepare-for-your-first-singing-lesson/">Preparing for a first lesson</a> · <a href="/vocal-warm-up-routine-for-intermediate-singers/">Warm-up routine for intermediate singers</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-prepare-for-your-first-singing-lesson/">الاستعداد لأول درس</a> · <a href="/ar/vocal-warm-up-routine-for-intermediate-singers/">روتين إحماء للمستوى المتوسط</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"set-up-for-online-music-lessons":('<p>Related: <a href="/how-to-prepare-for-your-first-singing-lesson/">Preparing for a first lesson</a> · <a href="/online-lessons/">Online lessons</a> · <a href="/online-vocal-coach/">Online vocal coach</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-prepare-for-your-first-singing-lesson/">الاستعداد لأول درس</a> · <a href="/ar/online-lessons/">الدروس الأونلاين</a> · <a href="/ar/online-vocal-coach/">مدرب صوت أونلاين</a></p>')}
_pw23=_HW2.write
class _Cap23:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write23(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw23(s,t)
    cap=_Cap23(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw23(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s11=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s11 in _REL23 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL23[_s11]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s11 in ("drum-lessons-for-kids","piano-for-singers"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write23


# --- Depth edit 24: piano-for-beginners + reading-sheet-music get real sections (2026-12-03) ---
_DEEP24={
"how-to-practice-piano-for-beginners":{
 "en":[("h2","How long, and how often"),
  ("p","Fifteen to twenty minutes a day does more than an hour twice a week, because the hands learn between sessions rather than inside them. Two short sessions, one in the morning and one in the evening, work better than one long one for most beginners."),
  ("p","Hands separately first is not a beginner habit to grow out of; it is how a new piece is read. Right hand alone until the notes and the fingering are settled, then left hand alone, then together at a tempo slow enough that neither hand has to guess."),
  ("h2","What to do in what order"),
  ("p","Start with a few minutes of the thing you already find hard, while attention is fresh, not with the piece you enjoy most. Then the new bars. Then play something you know well at the end, because a practice session that ends on a fluent piece is a session you will repeat tomorrow."),
  ("p","Keep one slow piece and one faster piece going at the same time. The slow one is where the reading and the hand shape are built; the faster one is where the rhythm and the confidence live."),
  ("h2","The habit that costs the most time"),
  ("p","Playing from the top and stopping at the same bar every time. The bar is not the problem; the join before it is. Practise the two bars either side of the join on their own, slowly, until the join stops being an event."),
  ("h2","When a piece is finished"),
  ("p","A piece is learned when you can start from any bar in it, not only from the beginning, and when you can play it once through without stopping even if a note goes wrong. Stopping to correct every slip trains the stopping, not the piece."),
  ("p","Beginners are also taught to read from the page rather than from memory, so the reading improves while the pieces do.")],
 "ar":[("h2","كم من الوقت وكم مرة"),
  ("p","خمس عشرة إلى عشرين دقيقة يومياً تفعل أكثر من ساعة مرتين في الأسبوع، لأن اليدين تتعلمان بين الجلسات لا داخلها. وجلستان قصيرتان، واحدة صباحاً وأخرى مساءً، أفضل لمعظم المبتدئين من جلسة واحدة طويلة."),
  ("p","اليدان منفصلتان أولاً ليست عادة مبتدئ يتخلص منها؛ بل هي طريقة قراءة أي قطعة جديدة. اليد اليمنى وحدها حتى تستقر النغمات والأصابع، ثم اليسرى وحدها، ثم معاً على سرعة بطيئة بما يكفي ألا تحتاج أي يد إلى التخمين."),
  ("h2","ما تفعله وبأي ترتيب"),
  ("p","ابدأ بدقائق في الشيء الصعب عليك فعلاً وأنت منتبه، لا بالقطعة التي تحبها أكثر. ثم المقاطع الجديدة. ثم اعزف شيئاً تعرفه جيداً في النهاية، لأن جلسة تنتهي بقطعة سلسة جلسة ستكررها غداً."),
  ("p","أبقِ قطعة بطيئة وقطعة أسرع تعمل عليهما معاً. البطيئة هي حيث تُبنى القراءة وشكل اليد؛ والأسرع هي حيث يعيش الإيقاع والثقة."),
  ("h2","العادة التي تستهلك أكبر وقت"),
  ("p","العزف من البداية والتوقف عند المازورة نفسها في كل مرة. المازورة ليست المشكلة؛ الوصلة قبلها هي المشكلة. تدرّب على المازورتين على جانبي الوصلة منفردتين، ببطء، حتى تكف الوصلة عن أن تكون حدثاً."),
  ("h2","متى تكون القطعة منتهية"),
  ("p","القطعة تتعلم عندما تستطيع البدء من أي مازورة فيها لا من أولها فقط، وعندما تستطيع عزفها مرة كاملة دون توقف وإن أخطأت نغمة. التوقف لتصحيح كل زلة يدرّب التوقف لا القطعة."),
  ("p","يتعلم المبتدئ أيضاً القراءة من الصفحة لا من الذاكرة، فتحسّن القراءة مع تحسّن القطع.")]},
"reading-sheet-music-faster-intermediate":{
 "en":[("h2","Read the distance, not the letter"),
  ("p","Slow readers name every note and then find it on the instrument, which is two steps for every note. Faster readers see the distance from the note before it and move by interval: a third, a fifth, an octave. Reading by interval is what makes a line look like a shape instead of a row of letters."),
  ("p","Landmark notes anchor the rest: the ones you can find without counting, so the eye only has to measure a short distance from the nearest landmark rather than from the start of the staff."),
  ("h2","Look ahead, not down"),
  ("p","The eyes have to be a bar ahead of the hands, and the way to get there is to read the rhythm out loud first, tapping, so the rhythm stops needing attention. When the rhythm is settled, the eye has somewhere to go."),
  ("p","Looking at the hands is the other half of the problem. A player who watches the fingers cannot read ahead, so the difficult jumps are practised with the eyes closed or on the page until the hand knows the distance."),
  ("h2","See the patterns you already know"),
  ("p","Most music is made of things already practised: scales, arpeggios, broken chords, cadences, the same three or four shapes in a new order. Reading them as one shape rather than four notes is most of the speed gain at intermediate level."),
  ("h2","A short daily routine"),
  ("p","One unfamiliar piece a day, two or three lines only, at a tempo slow enough to keep going. Never stop to fix a wrong note; mark it and come back. The habit being trained is continuity, because stopping to correct is the thing that makes sight-reading feel impossible."),
  ("p","Count the mistakes instead of avoiding them: a number per session gives something to beat next week, and it makes progress visible when the pieces themselves get harder.")],
 "ar":[("h2","اقرأ المسافة لا الحرف"),
  ("p","القارئ البطيء يسمّي كل نغمة ثم يبحث عنها على الآلة، وهما خطوتان لكل نغمة. القارئ الأسرع يرى المسافة من النغمة السابقة وينتقل بالمسافة: ثالثة، خامسة، أوكتاف. القراءة بالمسافات هي ما يجعل السطر يبدو شكلاً لا صفاً من الحروف."),
  ("p","النغمات العلامات تثبّت الباقي: التي تجدها دون عدّ، فيكتفي العين بقياس مسافة قصيرة من أقرب علامة لا من أول المدرج."),
  ("h2","انظر إلى الأمام لا إلى الأسفل"),
  ("p","يجب أن تسبق العين اليدين بمازورة، والطريق إلى ذلك أن تُقرأ الإيقاع بصوت مسموع أولاً مع النقر، حتى يكف الإيقاع عن طلب الانتباه. وعندما يستقر الإيقاع تجد العين مكاناً تذهب إليه."),
  ("p","النظر إلى اليدين هو النصف الآخر من المشكلة. من يراقب أصابعه لا يستطيع القراءة مسبقاً، فتُدرَّب القفزات الصعبة بالعين مغمضة أو على الصفحة حتى تعرف اليد المسافة."),
  ("h2","اقرأ الأنماط التي تعرفها بالفعل"),
  ("p","معظم الموسيقى مبنية من أشياء تدربت عليها: سلالم وأربيجات وكوردات مكسورة وكوادنز، الأشكال نفسها بترتيب جديد. قراءتها كشكل واحد لا كأربع نغمات هي معظم المكسب في السرعة في المستوى المتوسط."),
  ("h2","روتين يومي قصير"),
  ("p","قطعة غير مألوفة كل يوم، سطرين أو ثلاثة فقط، على سرعة بطيئة تكفي للمتابعة. لا تتوقف لتصحيح نغمة خاطئة؛ علّمها وعُد إليها. العادة التي تُدرَّب هي الاستمرارية، لأن التوقف للتصحيح هو ما يجعل القراءة من النوتة تبدو مستحيلة."),
  ("p","عُدّ الأخطاء بدل تجنبها: رقم في كل جلسة يعطيك ما تتغلب عليه الأسبوع القادم، ويجعل التقدم مرئياً حين تصعب القطع نفسها.")]}}
_pw24=_HW2.write
class _Cap24:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write24(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw24(s,t)
    cap=_Cap24(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw24(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s12=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s12 in _DEEP24 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP24[_s12]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write24


# --- Batch 25: voice coaching for teachers + kids music theory + practice-without-a-teacher guide (2026-12-03) ---
P["voice-coaching-for-teachers"]=("Voice Coaching for Teachers","تدريب صوتي للمدرّسين","Voice coaching for teachers: keep your voice through the school day","تدريب صوتي للمدرّسين: احفظ صوتك خلال يوم الدراسة",
 "Voice coaching for teachers with Moha: projection without shouting, recovering between classes, and a voice that survives six hours of talking.",
 "تدريب صوتي للمدرّسين مع محمد ناصر: إسقاط الصوت دون صراخ، والتعافي بين الحصص، وصوت يصمد لست ساعات من الكلام.",
 ["Moha coaches teachers on how they use their voice, online or in person in Cairo by arrangement, in Arabic or English. He has taught in international schools himself, so a classroom day is not an abstraction to him.",
  "Teaching is one of the hardest vocal jobs there is: hours of talking over noise, in rooms with hard walls, with no interval and no microphone. Most teachers who lose their voice every term are not doing anything dramatic. They are pushing from the throat instead of supporting from the breath.",
  "The work starts with how the voice is produced: breath that carries a sentence without squeezing, resonance in the face rather than pressure in the throat, and a pitch that cuts through a room. A voice placed well reaches the back row without being louder at the front.",
  "Then the practical parts of the day: how to get a class quiet without raising your voice, how to give instructions across a noisy room, what to do in the ten minutes between lessons, and how to finish the day without the rasp.",
  "Recovery counts as much as technique. Water, steam, some silence in the break, and not whispering, which strains the voice more than quiet speech does.",
  "Teachers who already have a voice problem are worked with carefully: the load is reduced while the technique is rebuilt, because a voice used six hours a day cannot recover if it is never given a lighter day.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with what your teaching day looks like."],
 ["يدرّب محمد ناصر المدرّسين على طريقة استخدام صوتهم، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية. وقد درّس بنفسه في مدارس دولية، فيوم الدراسة ليس شيئاً نظرياً عنده.",
  "التدريس من أصعب المهن على الصوت: ساعات من الكلام فوق الضجيج، في غرف بجدران صلبة، بلا فاصل وبلا ميكروفون. ومعظم من يفقدون أصواتهم كل فصل لا يفعلون شيئاً عنيفاً، بل يدفعون الصوت من الحلق بدل أن يسندوه بالنفس.",
  "يبدأ العمل من كيفية إنتاج الصوت: نفس يحمل جملة دون انقباض، ورنين في الوجه لا ضغط في الحلق، وطبقة تنفذ في الغرفة. الصوت الموضوع جيداً يصل إلى الصف الأخير دون أن يكون أعلى في الصف الأول.",
  "ثم الجوانب العملية في اليوم: كيف تُسكِت فصلاً دون رفع الصوت، وكيف تُعطي تعليمات في غرفة صاخبة، وما تفعله في عشر دقائق بين الحصص، وكيف تنهي اليوم دون بحة.",
  "التعافي لا يقل أهمية عن التقنية: ماء وبخار وشيء من الصمت في الفاصل، وعدم الهمس، فهو يُجهد الصوت أكثر من الكلام الهادئ.",
  "ومن لديه مشكلة صوتية بالفعل يُعمل معه بحذر: يُخفَّف الحمل أثناء إعادة بناء التقنية، لأن صوتاً يعمل ست ساعات يومياً لا يتعافى إن لم يحصل على يوم أخف.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر كيف يبدو يوم تدريسك."])
P["kids-music-theory-lessons"]=("Music Theory for Children","النظريات الموسيقية للأطفال","Music theory lessons for children","دروس نظريات موسيقية للأطفال",
 "Music theory for children with Moha: rhythm by clapping, notes found on their own instrument, and reading taught only once the sound already makes sense.",
 "النظريات الموسيقية للأطفال مع محمد ناصر: الإيقاع بالتصفيق، والنغمات على آلتهم نفسها، والقراءة بعد أن يصبح الصوت مفهوماً.",
 ["Moha teaches music theory to children, online or in person in Cairo by arrangement, in Arabic or English.",
  "Theory for a child is not a textbook. It starts with rhythm the child can clap and count out loud, moves to notes they can find on their own instrument, and only then goes onto a page.",
  "The order matters: sound first, name second, symbol third. A child who can clap a rhythm and hear the difference between a major and a minor chord learns to write it down quickly. A child who starts with the symbols is memorising a code with nothing behind it.",
  "Lessons are short and built around games: clapping a rhythm back, naming an interval by ear, finding a note on the staff, spotting the same chord in two different songs.",
  "Theory is tied to whatever instrument the child is learning, so a piano student reads treble and bass clefs and a guitar or oud student works from chords as well as notation.",
  "Parents are told what to do between lessons, and it is small on purpose: five minutes, one game, and no worksheets unless the child asks for them.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the child's age and instrument."],
 ["يدرّس محمد ناصر النظريات الموسيقية للأطفال، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية.",
  "النظريات للطفل ليست كتاباً. تبدأ بإيقاع يستطيع الطفل تصفيقه وعدّه بصوت مسموع، ثم نغمات يجدها على آلته، وبعدها فقط تأتي الصفحة.",
  "الترتيب مهم: الصوت أولاً، ثم الاسم، ثم الرمز. الطفل الذي يصفّق إيقاعاً ويسمع الفرق بين كورد كبير وآخر صغير يتعلم كتابته بسرعة. أما من يبدأ بالرموز فيحفظ شيفرة لا شيء خلفها.",
  "الدروس قصيرة ومبنية على الألعاب: تصفيق إيقاع مردود، وتسمية مسافة بالسمع، وإيجاد نغمة على المدرج، واكتشاف الكورد نفسه في أغنيتين مختلفتين.",
  "تُربط النظريات بالآلة التي يتعلمها الطفل، فيقرأ طالب البيانو مفتاحي الصول والفا، ويعمل طالب الجيتار أو العود من الكوردات ومن التدوين معاً.",
  "يُقال للأهل ما يفعلونه بين الدروس، وهو صغير بقصد: خمس دقائق، ولعبة واحدة، وبلا أوراق عمل إلا إذا طلبها الطفل.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر عمر الطفل وآلته."])
ART["how-to-practise-singing-without-a-teacher"]=("How to Practise Singing Without a Teacher","كيف تتدرب على الغناء بلا مدرّب","How to practise singing without a teacher","كيف تتدرب على الغناء بلا مدرّب",
 "How to practise singing on your own: what to record, what to listen for, and the habits that make practice work when nobody is correcting you.",
 "كيف تتدرب على الغناء وحدك: ماذا تسجل، وإلى ماذا تستمع، والعادات التي تجعل التدريب مفيداً حين لا يصحح لك أحد.",
 ["Most singing practice happens without a teacher, and the difference between progress and a year of singing the same three songs is what happens in those sessions.",
  "Record yourself once a week on the same song. Not to judge how you sound, but to compare: the recording from three weeks ago is the most honest teacher you have, and it does not flatter you.",
  "Warm up first, briefly. Humming, lip trills, a few slides up and down. Five minutes of warm-up makes the next twenty worth more, and it is the part most people skip when they are in a hurry.",
  "Practise one thing at a time. If the aim is breath, sing phrases and listen only for whether the phrase ends with air still in reserve. If the aim is pitch, sing slowly against a held note or an instrument and stop at the note that drifts instead of carrying on through it.",
  "Sing quietly enough to hear yourself, and not so quietly that you stop supporting. A practice volume of about seventy per cent of performance volume is where most work gets done, because it is loud enough to be real and quiet enough to listen to.",
  "Keep a short list of what you cannot do yet: the phrase that runs out of air, the note that goes thin, the line where the words go. Practise the item at the top of that list for five minutes before you sing anything you enjoy.",
  "Sing in a room with some soft furnishing rather than a tiled bathroom. The bathroom flatters everything and teaches you nothing about how the voice actually carries.",
  "Know the limits of working alone. Some things need someone listening in real time: a register break that appears every time you go above a certain note, a strain that comes back in the same place, a voice that goes after twenty minutes. Recordings show you the problem; they do not tell you what is causing it."],
 ["معظم التدريب على الغناء يحدث بلا مدرّب، والفرق بين التقدم وسنة كاملة في ثلاث أغانٍ هو ما يحدث في تلك الجلسات.",
  "سجّل نفسك مرة كل أسبوع على الأغنية نفسها. لا لتحكم على صوتك، بل لتقارن: تسجيل ما قبل ثلاثة أسابيع هو أصدق مدرّب لديك، وهو لا يجامل.",
  "أحمِ صوتك أولاً وباختصار: طنين، وتمرين شفاه، وبعض الانزلاقات صعوداً وهبوطاً. خمس دقائق إحماء تجعل العشرين دقيقة التالية أنفع، وهي الجزء الذي يتخطاه معظم الناس حين يستعجلون.",
  "تدرّب على شيء واحد في المرة. إن كان الهدف النفس، فغنِّ جملاً واستمع فقط: هل تنتهي الجملة وبقي نفس في الاحتياط؟ وإن كان الهدف النغمة، فغنِّ ببطء مع نغمة ثابتة أو آلة وتوقف عند النغمة التي تنزلق بدل أن تكمل فوقها.",
  "غنِّ بهدوء يكفي لسماع نفسك، وبلا هدوء يجعلك تتوقف عن الإسناد. مستوى التدريب نحو سبعين في المئة من صوت الأداء هو حيث يحدث معظم العمل، لأنه عالٍ بما يكفي ليكون حقيقياً وهادئ بما يكفي للاستماع.",
  "احتفظ بقائمة قصيرة لما لا تستطيعه بعد: الجملة التي ينفد منها النفس، والنغمة التي ترقّ، والسطر الذي تضيع فيه الكلمات. تدرّب على أول القائمة خمس دقائق قبل أن تغني أي شيء تحبه.",
  "غنِّ في غرفة فيها بعض الأثاث الناعم لا في حمام مبلّط. الحمام يجمل كل شيء ولا يعلّمك شيئاً عن كيفية انتقال الصوت فعلاً.",
  "اعرف حدود العمل وحدك. بعض الأشياء تحتاج من يستمع في اللحظة: انقطاع بين المناطق الصوتية يظهر كلما تجاوزت نغمة معينة، أو شدّ يعود في الموضع نفسه، أو صوت ينتهي بعد عشرين دقيقة. التسجيلات تُظهر المشكلة ولا تقول سببها."])
P["how-to-practise-singing-without-a-teacher"]=ART["how-to-practise-singing-without-a-teacher"]
_LB_SLUGS|={"voice-coaching-for-teachers","kids-music-theory-lessons"}
_REL25={
"voice-coaching-for-teachers":('<p>Related: <a href="/public-speaking-voice-coach/">Public speaking voice coach</a> · <a href="/voice-care-for-singers/">Voice care</a> · <a href="/vocal-coach/">Vocal coach in Cairo and online</a></p>','<p>صفحات ذات صلة: <a href="/ar/public-speaking-voice-coach/">مدرب صوت للخطابة</a> · <a href="/ar/voice-care-for-singers/">العناية بالصوت</a> · <a href="/ar/vocal-coach/">مدرب صوت في القاهرة وأونلاين</a></p>'),
"kids-music-theory-lessons":('<p>Related: <a href="/music-theory-basics/">Music theory basics</a> · <a href="/online-music-theory-lessons/">Online music theory lessons</a> · <a href="/music-theory/">Music theory lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/music-theory-basics/">أساسيات النظريات</a> · <a href="/ar/online-music-theory-lessons/">نظريات أونلاين</a> · <a href="/ar/music-theory/">دروس النظريات</a></p>'),
"how-to-practise-singing-without-a-teacher":('<p>Related: <a href="/how-to-practice-singing-every-day/">Practising every day</a> · <a href="/how-to-warm-up-your-voice/">How to warm up your voice</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-practice-singing-every-day/">التدريب كل يوم</a> · <a href="/ar/how-to-warm-up-your-voice/">كيف تحمي صوتك</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"music-theory-basics":('<p>Related: <a href="/kids-music-theory-lessons/">Music theory for children</a> · <a href="/music-theory/">Music theory lessons</a> · <a href="/online-music-theory-lessons/">Online music theory lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/kids-music-theory-lessons/">النظريات للأطفال</a> · <a href="/ar/music-theory/">دروس النظريات</a> · <a href="/ar/online-music-theory-lessons/">نظريات أونلاين</a></p>'),
"international-school-music-teacher":('<p>Related: <a href="/voice-coaching-for-teachers/">Voice coaching for teachers</a> · <a href="/music-education/">Music education</a> · <a href="/teaching-and-credentials/">Teaching and credentials</a></p>','<p>صفحات ذات صلة: <a href="/ar/voice-coaching-for-teachers/">تدريب صوتي للمدرّسين</a> · <a href="/ar/music-education/">التربية الموسيقية</a> · <a href="/ar/teaching-and-credentials/">التدريس والخبرة</a></p>'),
"teaching-and-credentials":('<p>Related: <a href="/voice-coaching-for-teachers/">Voice coaching for teachers</a> · <a href="/international-school-music-teacher/">International school music teacher</a> · <a href="/about/">About Moha</a></p>','<p>صفحات ذات صلة: <a href="/ar/voice-coaching-for-teachers/">تدريب صوتي للمدرّسين</a> · <a href="/ar/international-school-music-teacher/">مدرّس موسيقى في مدارس دولية</a> · <a href="/ar/about/">عن محمد ناصر</a></p>'),
"breathing-techniques-for-singers":('<p>Related: <a href="/how-to-practise-singing-without-a-teacher/">Practising without a teacher</a> · <a href="/voice-care-for-singers/">Voice care</a> · <a href="/singing-lessons/">Singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-practise-singing-without-a-teacher/">التدريب بلا مدرّب</a> · <a href="/ar/voice-care-for-singers/">العناية بالصوت</a> · <a href="/ar/singing-lessons/">دروس الغناء</a></p>')}
_pw25=_HW2.write
class _Cap25:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write25(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw25(s,t)
    cap=_Cap25(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw25(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s13=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s13 in _REL25 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL25[_s13]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s13 in ("voice-coaching-for-teachers","kids-music-theory-lessons"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write25


# --- Depth edit 26: set-up-for-online-music-lessons + breathing-techniques get real sections (2026-12-03) ---
_DEEP26={
"set-up-for-online-music-lessons":{
 "en":[("h2","Sound matters more than picture"),
  ("p","A lesson lives or dies on what the teacher can hear. Headphones on both ends remove the echo that makes a room sound like a bathroom, and a wired connection is steadier than wifi for the twenty minutes that matter."),
  ("p","A phone on a stand at chest height is enough to start. A separate microphone helps, but only after the echo is gone; a good microphone in an echoing room is still an echoing room."),
  ("h2","Camera angle depends on the instrument"),
  ("p","Singers: stand back far enough that the whole torso is in frame, because posture and breath are most of what is being taught. Piano: a side angle that shows the hands and the seat height. Guitar and oud: the neck and the right hand, which is where most beginner problems are."),
  ("h2","Delay does not stop a lesson"),
  ("p","There is always a small delay, so playing together is not the point and never will be. The lesson works by demonstration and answer: the teacher plays or sings a phrase, you play it back, and the correction is spoken rather than played along with."),
  ("p","A metronome or a backing track runs on your side, not through the call. Send the track to the teacher beforehand so both of you are working from the same recording."),
  ("h2","What to have ready"),
  ("p","Instrument tuned before the lesson starts, water within reach, the piece open on the stand, and a notebook for the two or three things to work on during the week. Tuning is not lesson time."),
  ("h2","The usual problems, and the usual fixes"),
  ("p","Echo: headphones. Dropouts: sit closer to the router, or use a cable. A picture that is dark or blown out: put the light in front of you, not behind. A lesson that keeps freezing: close everything else on the device, because video calls lose to a background download.")],
 "ar":[("h2","الصوت أهم من الصورة"),
  ("p","الدرس يقف أو يسقط على ما يسمعه المدرّب. السماعات على الطرفين تُذهب الصدى الذي يجعل الغرفة تبدو كحمام، والاتصال السلكي أثبت من الواي فاي في العشرين دقيقة المهمة."),
  ("p","هاتف على حامل في مستوى الصدر يكفي للبداية. والميكروفون المنفصل يفيد، لكن بعد أن يزول الصدى؛ فميكروفون جيد في غرفة ذات صدى يبقى غرفة ذات صدى."),
  ("h2","زاوية الكاميرا تتبع الآلة"),
  ("p","للمغنين: قف بعيداً بما يكفي ليظهر الجذع كله، لأن الوقفة والنفس هما معظم ما يُدرَّس. للبيانو: زاوية جانبية تُظهر اليدين وارتفاع الكرسي. للجيتار والعود: الرقبة واليد اليمنى، وهي موضع معظم مشاكل المبتدئين."),
  ("h2","التأخير لا يوقف الدرس"),
  ("p","هناك دائماً تأخير بسيط، فالعزف معاً ليس الهدف ولن يكون. الدرس يعمل بالعرض والرد: يعزف المدرّب جملة أو يغنيها، فتعزفها أنت، ويأتي التصحيح كلاماً لا عزفاً مصاحباً."),
  ("p","المترونوم أو الموسيقى المصاحبة تعمل عندك لا عبر المكالمة. أرسل المقطع للمدرّب قبل الدرس حتى يعمل الاثنان من التسجيل نفسه."),
  ("h2","ما تجهزه"),
  ("p","الآلة مضبوطة قبل بدء الدرس، وماء في المتناول، والقطعة مفتوحة على الحامل، ودفتر لتدوين الشيئين أو الثلاثة التي ستعمل عليها خلال الأسبوع. الضبط ليس وقت درس."),
  ("h2","المشاكل المعتادة وحلولها"),
  ("p","صدى: سماعات. انقطاع: اقترب من الراوتر أو استخدم كابلاً. صورة معتمة أو محروقة: ضع الإضاءة أمامك لا خلفك. درس يتجمد باستمرار: أغلق كل شيء آخر على الجهاز، لأن مكالمات الفيديو تخسر أمام تنزيل في الخلفية.")]},
"breathing-techniques-for-singers":{
 "en":[("h2","Support is not pushing"),
  ("p","The old instruction to push the belly out teaches the wrong feeling. Support is the ribs staying open while the air leaves slowly, and the sensation sits around the sides and the back rather than at the front. A singer who pushes the stomach usually pushes air out faster, not slower."),
  ("p","The test is not how much air you can take. It is how little you need for a phrase, and whether the phrase ends with air still in reserve. Singers who run out are usually taking too much air, not too little."),
  ("h2","Two exercises that show the difference"),
  ("p","Hiss: take a comfortable breath and hiss on a steady stream for as long as it lasts, keeping the ribs wide. If the hiss starts strong and dies, the air is being pushed. If it stays even, it is being supported."),
  ("p","Counting: sing one phrase and count the numbers out loud on the same breath, in the same volume. Counting shows whether the breath is being spent evenly, because a pushed breath cannot keep a number steady."),
  ("h2","Breath and phrase length"),
  ("p","Mark the breaths in the song before singing it. Decide where you breathe, write it on the page, and keep it the same every time; a singer who breathes wherever the air runs out is improvising the one thing that should be planned."),
  ("p","Do not top up in the middle of a phrase. A small snatched breath in the middle of a line is audible and breaks the line; a planned breath at a comma is not."),
  ("h2","What goes wrong under pressure"),
  ("p","Shoulders lift, the neck tightens, the first note gets pushed, and the breath that was fine in practice becomes shallow on stage. The fix is practising the breath while standing and while nervous, not only lying on the floor in a quiet room."),
  ("h2","When breath is not the problem"),
  ("p","A phrase that keeps going thin at the same note, or a break that appears at the same pitch, is usually registration or placement rather than air. More breath makes those worse, not better, which is why the diagnosis matters before the exercise.")],
 "ar":[("h2","الإسناد ليس الدفع"),
  ("p","التعليم القديم بدفع البطن إلى الخارج يُعلّم الإحساس الخطأ. الإسناد هو أن تبقى الأضلاع مفتوحة بينما يخرج الهواء ببطء، والإحساس يكون في الجانبين والظهر لا في المقدمة. ومن يدفع معدته يدفع الهواء أسرع لا أبطأ عادة."),
  ("p","الاختبار ليس كم من الهواء تستطيع أخذه. بل كم تحتاج للجملة، وهل تنتهي الجملة وبقي هواء في الاحتياط. ومن ينفد نفسهم يأخذون هواءً أكثر لا أقل في الغالب."),
  ("h2","تمرينان يُظهران الفرق"),
  ("p","الصفير بالهاء: خذ نفساً مريحاً واصفرّ بتيار ثابت أطول مدة ممكنة مع إبقاء الأضلاع مفتوحة. إن بدأ الصفير قوياً ثم مات فالهواء مدفوع. وإن بقي متساوياً فهو مسنود."),
  ("p","العدّ: غنِّ جملة واعدد الأرقام بصوت مسموع على النفس نفسه وبالصوت نفسه. العدّ يكشف هل يُصرف النفس بالتساوي، لأن نفساً مدفوعاً لا يحفظ رقماً ثابتاً."),
  ("h2","النفس وطول الجملة"),
  ("p","علّم مواضع النفس في الأغنية قبل أن تغنيها. قرر أين تتنفس، واكتبه على الصفحة، وحافظ عليه في كل مرة؛ فمن يتنفس حيث ينفد الهواء يرتجل الشيء الذي يجب أن يُخطط له."),
  ("p","لا تتزود في وسط الجملة. النفس المختلس في منتصف السطر مسموع ويقطع السطر؛ أما النفس المخطط عند فاصلة فليس كذلك."),
  ("h2","ما يحدث تحت الضغط"),
  ("p","ترتفع الأكتاف، ويشد العنق، وتُدفع النغمة الأولى، ويصبح النفس الذي كان جيداً في التدريب سطحياً على المسرح. والعلاج تدريب النفس واقفاً وأثناء التوتر، لا مستلقياً في غرفة هادئة فقط."),
  ("h2","حين لا يكون النفس هو المشكلة"),
  ("p","جملة تظل ترقّ عند النغمة نفسها، أو انقطاع يظهر عند الطبقة نفسها، هو عادةً تسجيل صوتي أو وضع للصوت لا هواء. والمزيد من الهواء يزيدها سوءاً لا يصلحها، ولذلك يهم التشخيص قبل التمرين.")]}}
_pw26=_HW2.write
class _Cap26:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write26(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw26(s,t)
    cap=_Cap26(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw26(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s14=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s14 in _DEEP26 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP26[_s14]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write26


# --- Batch 27: online piano + online oud + singing-with-expression guide (2026-12-03) ---
P["online-piano-lessons"]=("Online Piano Lessons","دروس بيانو أونلاين","Online piano lessons for adults and children","دروس بيانو أونلاين للكبار والأطفال",
 "Online piano lessons with Moha: how a piano lesson works over video, the camera angle that shows the hands and the seat, and what to prepare before the first one.",
 "دروس بيانو أونلاين مع محمد ناصر: كيف يعمل درس البيانو بالفيديو، وزاوية الكاميرا التي تُظهر اليدين والكرسي، وما تجهزه قبل الدرس الأول.",
 ["Moha teaches piano online, one-to-one over video, in Arabic or English, to children and adults.",
  "Piano works well online because the instrument does not move: the keyboard is in the same place in every room. What has to be solved is the picture, not the sound.",
  "The camera goes to the side of the player at about the height of the keys, so both the hands and the seat height are in view. Posture and hand shape are most of what a beginner needs corrected, and neither is visible from above.",
  "The lesson runs by demonstration: the student plays, the teacher listens and plays it back, and the student copies. The small delay in a video call means nobody plays along with anybody, which changes nothing about learning a passage.",
  "Beginners start with five-finger patterns in both hands, short pieces in two or three keys, and reading from the first weeks. Adults who played years ago start by finding out what survived, which is usually more than they expect.",
  "What to have ready: a piano or a keyboard with weighted or semi-weighted keys if possible, a stand or table at the right height, a metronome app, and the book or the sheets. A keyboard on a bed or a lap is the one setup that makes online lessons much harder than they need to be.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with what you play on and what you want to play."],
 ["يدرّس محمد ناصر البيانو أونلاين، فردياً بالفيديو، بالعربية أو الإنجليزية، للأطفال والكبار.",
  "البيانو يناسب التدريس أونلاين لأن الآلة لا تتحرك: لوحة المفاتيح في المكان نفسه في كل غرفة. ما يجب حله هو الصورة لا الصوت.",
  "الكاميرا تُوضع إلى جانب العازف في مستوى المفاتيح تقريباً، فيظهر اليدان وارتفاع الكرسي معاً. الوقفة وشكل اليد هما معظم ما يحتاج المبتدئ تصحيحه، ولا يظهر أي منهما من الأعلى.",
  "الدرس يعمل بالعرض: يعزف الطالب، ويستمع المدرّب ويعيد، فيقلّد الطالب. التأخير البسيط في مكالمة الفيديو يعني ألا يعزف أحد مع الآخر، وهذا لا يغيّر شيئاً في تعلّم مقطع.",
  "يبدأ المبتدئ بأنماط الخمسة أصابع في اليدين، وقطع قصيرة في مقامين أو ثلاثة، والقراءة من الأسابيع الأولى. ومن عزف قبل سنوات يبدأ بمعرفة ما بقي، وهو عادة أكثر مما يتوقع.",
  "ما تجهزه: بيانو أو كيبورد بمفاتيح موزونة أو نصف موزونة إن أمكن، وحامل أو طاولة بالارتفاع الصحيح، وتطبيق مترونوم، والكتاب أو النوتة. الكيبورد على سرير أو على الحِجر هو التجهيز الوحيد الذي يجعل الدروس أونلاين أصعب بكثير مما يجب.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر على ماذا تعزف وما تريد أن تعزفه."])
P["online-oud-lessons"]=("Online Oud Lessons","دروس عود أونلاين","Online oud lessons: maqam, risha and tuning by ear","دروس عود أونلاين: المقام والريشة والضبط بالسمع",
 "Online oud lessons with Moha: tuning by ear over video, the risha and pick angle, and maqam learned inside phrases rather than as scales.",
 "دروس عود أونلاين مع محمد ناصر: الضبط بالسمع عبر الفيديو، والريشة وزاويتها، والمقام داخل الجُمل لا كسلالم.",
 ["Moha teaches oud online, one-to-one over video, in Arabic or English, to beginners and to players who already play.",
  "The oud is a quiet instrument, so the microphone matters more than the camera. A phone on a stand close enough to the soundboard, in a room without much echo, is enough to hear a risha and to hear a quarter tone.",
  "Tuning is taught by ear from the first lesson. Over video the teacher plays the reference pitch and the student tunes to it, which is slower than a tuner and worth it, because the ear is the instrument being trained.",
  "Maqam is taught inside phrases rather than as a scale to memorise: a taqsim begins, moves and comes back, and the student learns where each maqam wants to settle and which notes it leans on.",
  "Right-hand work, the risha, its angle and its distance from the bridge, is shown close to the camera and copied back, which is how it is taught in person as well.",
  "Beginners work from short phrases and a small number of maqamat until the hand knows them. Players who already play bring a taqsim or a song and work on the places that are not landing.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with your level and what you want to play."],
 ["يدرّس محمد ناصر العود أونلاين، فردياً بالفيديو، بالعربية أو الإنجليزية، للمبتدئين ولمن يعزف بالفعل.",
  "العود آلة هادئة، فالميكروفون أهم من الكاميرا. هاتف على حامل قريب بما يكفي من صندوق الصوت، في غرفة بلا صدى كثير، يكفي لسماع ريشة وسماع ربع تون.",
  "يُدرَّس الضبط بالسمع من الدرس الأول. عبر الفيديو يعزف المدرّب النغمة المرجعية ويضبط الطالب عليها، وهو أبطأ من الضابط الإلكتروني وأفضل، لأن الأذن هي الآلة التي تُدرَّب.",
  "يُدرَّس المقام داخل الجُمل لا كسلم يُحفظ: التقاسيم تبدأ وتتحرك وتعود، ويتعلم الطالب أين يستقر كل مقام وعلى أي نغمة يتكئ.",
  "عمل اليد اليمنى، الريشة وزاويتها وبعدها عن الفرس، يُعرض قريباً من الكاميرا ويُقلَّد، وهكذا يُدرَّس حضورياً أيضاً.",
  "يبدأ المبتدئ بجُمل قصيرة وعدد قليل من المقامات حتى تعرفها اليد. ومن يعزف بالفعل يحضر تقسيماً أو أغنية ويعمل على المواضع التي لا تستقر.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر مستواك وما تريد عزفه."])
ART["how-to-sing-with-expression"]=("How to Sing With Expression","كيف تغني بتعبير","How to sing with expression","كيف تغني بتعبير",
 "How to sing with expression: dynamics, consonants, phrasing and the restraint that makes a performance land, practised on one song.",
 "كيف تغني بتعبير: الديناميكية والحروف والصياغة والضبط الذي يجعل الأداء يصل، على أغنية واحدة.",
 ["Expression is not a feeling added at the end. It is a set of decisions about volume, timing, diction and where a phrase is going, and decisions can be practised.",
  "Start with the shape of the whole song: decide where the loudest moment is, and make sure there is only one. A song sung at one level from start to finish has nowhere to go, and listeners stop paying attention at the point where the singer stopped choosing.",
  "Then work the quiet end. Almost every singer can be loud; being quiet on purpose, with support, is the harder skill, and it is what makes the loud moment mean anything.",
  "Consonants carry the words and vowels carry the sound. A line with clear consonants and lazy vowels sounds like a beginner; a line with round vowels and crisp consonants sounds like someone who knows what the words say.",
  "Phrasing is timing: where you breathe, where you wait a fraction longer, where you deliberately do not. Sing the song once with no ornaments at all, straight and in time. If it does not move anyone like that, ornaments will not fix it.",
  "Do not add everything at once. Take one decision per practice session, such as a quieter second verse or a final line held back half a beat, and keep it the same every time, because an audience has to hear the same shape twice to trust it.",
  "Record it and note the two or three moments that actually moved you. There will be fewer than you expect, and those are the ones to keep while the rest is simplified."],
 ["التعبير ليس شعوراً يُضاف في النهاية. هو مجموعة قرارات في الصوت والتوقيت والحروف وإلى أين تمضي الجملة، والقرارات يمكن التدرب عليها.",
  "ابدأ بشكل الأغنية كلها: قرر أين أعلى لحظة، واحرص أن تكون واحدة فقط. الأغنية التي تُغنى على مستوى واحد من أولها إلى آخرها لا تملك إلى أين تذهب، ويصرف المستمع انتباهه عند النقطة التي توقف فيها المغني عن الاختيار.",
  "ثم اعمل على الطرف الهادئ. كل المغنين تقريباً يستطيعون أن يكونوا عالين؛ أما الهدوء المقصود مع الإسناد فهو المهارة الأصعب، وهو ما يجعل اللحظة العالية تعني شيئاً.",
  "الحروف الساكنة تحمل الكلمات، وحروف العلة تحمل الصوت. سطر بحروف ساكنة واضحة وعلل متراخية يبدو كمبتدئ؛ وسطر بعلل مستديرة وحروف ساكنة دقيقة يبدو كمن يعرف ماذا تقول الكلمات.",
  "الصياغة توقيت: أين تتنفس، وأين تنتظر جزءاً من الثانية أطول، وأين لا تنتظر بقصد. غنِّ الأغنية مرة بلا أي زخرفة، مستقيماً وفي الوقت. إن لم تحرّك أحداً هكذا، فالزخرفة لن تصلحها.",
  "لا تُضف كل شيء مرة واحدة. خذ قراراً واحداً في كل جلسة تدريب، مثل مقطع ثانٍ أهدأ أو سطر أخير مؤجل نصف نبضة، وحافظ عليه في كل مرة، لأن الجمهور يحتاج أن يسمع الشكل نفسه مرتين ليثق به.",
  "سجّل واستمع وسجّل اللحظتين أو الثلاث التي حرّكتك فعلاً. ستكون أقل مما تتوقع، وهي التي تُبقى والباقي يُبسَّط."])
P["how-to-sing-with-expression"]=ART["how-to-sing-with-expression"]
_LB_SLUGS|={"online-piano-lessons","online-oud-lessons"}
_REL27={
"online-piano-lessons":('<p>Related: <a href="/piano-lessons/">Piano lessons</a> · <a href="/piano-for-singers/">Piano for singers</a> · <a href="/piano-teacher-cairo/">Piano teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/piano-lessons/">دروس البيانو</a> · <a href="/ar/piano-for-singers/">البيانو للمغنين</a> · <a href="/ar/piano-teacher-cairo/">مدرّس بيانو في القاهرة</a></p>'),
"online-oud-lessons":('<p>Related: <a href="/oud-lessons/">Oud lessons</a> · <a href="/oud-for-beginners/">Oud for beginners</a> · <a href="/oud-teacher-cairo/">Oud teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/oud-lessons/">دروس العود</a> · <a href="/ar/oud-for-beginners/">العود للمبتدئين</a> · <a href="/ar/oud-teacher-cairo/">مدرّس عود في القاهرة</a></p>'),
"how-to-sing-with-expression":('<p>Related: <a href="/performance-preparation-for-singers/">Performance preparation</a> · <a href="/choosing-songs-that-fit-your-voice/">Choosing songs that fit your voice</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/performance-preparation-for-singers/">التحضير للأداء</a> · <a href="/ar/choosing-songs-that-fit-your-voice/">اختيار أغانٍ تناسب صوتك</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"learn-piano-online-for-beginners":('<p>Related: <a href="/online-piano-lessons/">Online piano lessons</a> · <a href="/piano-lessons/">Piano lessons</a> · <a href="/how-to-practice-piano-for-beginners/">How to practise piano as a beginner</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-piano-lessons/">دروس بيانو أونلاين</a> · <a href="/ar/piano-lessons/">دروس البيانو</a> · <a href="/ar/how-to-practice-piano-for-beginners/">التدريب على البيانو للمبتدئين</a></p>'),
"oud-for-beginners":('<p>Related: <a href="/online-oud-lessons/">Online oud lessons</a> · <a href="/oud-lessons/">Oud lessons</a> · <a href="/maqam-basics-for-beginners/">Maqam basics</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-oud-lessons/">دروس عود أونلاين</a> · <a href="/ar/oud-lessons/">دروس العود</a> · <a href="/ar/maqam-basics-for-beginners/">أساسيات المقام</a></p>'),
"vibrato-and-sustained-notes-for-singers":('<p>Related: <a href="/how-to-sing-with-expression/">Singing with expression</a> · <a href="/performance-preparation-for-singers/">Performance preparation</a> · <a href="/singing-lessons/">Singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-with-expression/">الغناء بتعبير</a> · <a href="/ar/performance-preparation-for-singers/">التحضير للأداء</a> · <a href="/ar/singing-lessons/">دروس الغناء</a></p>')}
_pw27=_HW2.write
class _Cap27:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write27(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw27(s,t)
    cap=_Cap27(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw27(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s15=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s15 in _REL27 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL27[_s15]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s15 in ("online-piano-lessons","online-oud-lessons"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write27


# --- Depth edit 28: music-education + international-school-music-teacher get real sections (2026-12-03) ---
_DEEP28={
"music-education":{
 "en":[("h2","What music education trains, beyond the instrument"),
  ("p","A music education is not only the ability to play pieces. It is an ear that notices when something is out of tune, a sense of rhythm that holds under pressure, the ability to read, and the memory that carries a piece from one week to the next. Those are what stay when the pieces themselves are forgotten."),
  ("h2","Classroom and one-to-one teach different things"),
  ("p","A classroom teaches a child to listen in a group, to wait for a beat, and to hold one part while somebody else sings another. A one-to-one lesson can do what a classroom cannot: hear one voice, find the single habit that is in the way, and fix it in ten minutes."),
  ("p","Moha has taught in both, in international schools and in private lessons, and the two feed each other. Classroom experience is why a lesson has a plan; private experience is why the plan changes when the student in front of you needs something else."),
  ("h2","The syllabus question"),
  ("p","Where a school has a curriculum, the work follows it. Where there is no syllabus, the order is built from the student: ear and rhythm first, reading alongside, and repertoire chosen to fit the voice or the hands rather than the page."),
  ("h2","Children who want to stop"),
  ("p","Most children ask to stop somewhere between six and eighteen months in, and it is usually a plateau rather than a loss of interest: the easy first progress is over and the work has become work. What helps is different material, a shorter session, or a goal close enough to see. A lecture about commitment does not."),
  ("h2","What parents can do"),
  ("p","Keep the instrument in sight and within reach, ask for five minutes rather than thirty, and let the child play the thing they like badly. A child who is allowed to play badly at home keeps playing; a child corrected at home stops.")],
 "ar":[("h2","ما تدرّبه التربية الموسيقية خارج الآلة"),
  ("p","التربية الموسيقية ليست القدرة على عزف قطع فقط. هي أذن تلاحظ النشاز، وإحساس إيقاعي يصمد تحت الضغط، وقدرة على القراءة، وذاكرة تحمل القطعة من أسبوع إلى أسبوع. هذه هي ما يبقى حين تُنسى القطع نفسها."),
  ("h2","الفصل والدرس الفردي يعلّمان شيئين مختلفين"),
  ("p","الفصل يعلّم الطفل الاستماع داخل مجموعة، وانتظار النبضة، والثبات على صوت بينما يغني غيره صوتاً آخر. والدرس الفردي يفعل ما لا يفعله الفصل: يسمع صوتاً واحداً، ويجد العادة الواحدة التي تعترض الطريق، ويصلحها في عشر دقائق."),
  ("p","درّس محمد ناصر في الاثنين، في مدارس دولية وفي دروس فردية، وكل منهما يغذي الآخر. خبرة الفصل هي سبب وجود خطة للدرس؛ وخبرة الفردي هي سبب تغيّر الخطة حين يحتاج الطالب أمامك شيئاً آخر."),
  ("h2","سؤال المنهج"),
  ("p","حيث يكون للمدرسة منهج، يسير العمل عليه. وحيث لا يوجد منهج، يُبنى الترتيب من الطالب: الأذن والإيقاع أولاً، والقراءة بالتوازي، والمادة المختارة لتناسب الصوت أو اليدين لا الصفحة."),
  ("h2","الأطفال الذين يريدون التوقف"),
  ("p","معظم الأطفال يطلبون التوقف بين ستة وثمانية عشر شهراً من البداية، وهو عادةً ثبات لا فقدان اهتمام: التقدم السهل الأول انتهى وصار العمل عملاً. ما يفيد هو مادة مختلفة، أو جلسة أقصر، أو هدف قريب بما يكفي ليراه. أما المحاضرة عن الالتزام فلا تفيد."),
  ("h2","ما يفعله الأهل"),
  ("p","أبقِ الآلة مرئية وفي المتناول، واطلب خمس دقائق لا ثلاثين، ودع الطفل يعزف ما يحبه ولو كان سيئاً. الطفل المسموح له بالعزف السيئ في البيت يستمر في العزف؛ والطفل الذي يُصحَّح في البيت يتوقف.")]},
"international-school-music-teacher":{
 "en":[("h2","What a school music department actually needs"),
  ("p","Planning that runs across year groups, resources that work with a mixed class, and reporting to parents in language they can use. A music teacher in an international school is judged on those as much as on the playing."),
  ("h2","Teaching in a second language"),
  ("p","Moha teaches in Arabic and in English, and has taught children whose first language is neither. The skill is the same in all three cases: give the instruction in the shortest sentence that works, then demonstrate it, then let the class do it while you watch."),
  ("h2","Classes with very different levels"),
  ("p","An international school class can hold a child who has played for four years next to a child who has never held the instrument. The workable answer is one task with different demands: the same rhythm, with the experienced child adding a part while the beginner keeps the pulse."),
  ("h2","Performances and assemblies"),
  ("p","A school performance is a different skill from a lesson. It means choosing repertoire a class can actually deliver in the time available, casting so that the strongest player is not carrying everything, and rehearsing the entrances and the ending rather than the middle."),
  ("h2","What carries into private lessons"),
  ("p","Structure, a written plan, and progress a parent can see. Parents who have read a school report know what a term of work should look like, and private lessons should be able to show the same thing.")],
 "ar":[("h2","ما يحتاجه قسم الموسيقى في المدرسة فعلاً"),
  ("p","تخطيط يعمل عبر الصفوف، وموارد تناسب فصلاً مختلط المستويات، وتقارير للأهل بلغة يفهمونها. مدرّس الموسيقى في مدرسة دولية يُقاس بهذه كما يُقاس بالعزف."),
  ("h2","التدريس بلغة ثانية"),
  ("p","يدرّس محمد ناصر بالعربية وبالإنجليزية، ودرّس أطفالاً ليست لغتهم الأولى أياً منهما. والمهارة واحدة في الحالات الثلاث: أعطِ التعليم في أقصر جملة تعمل، ثم اعرضه، ثم دع الفصل ينفذه وأنت تراقب."),
  ("h2","فصول بمستويات متباعدة جداً"),
  ("p","قد يضم الفصل في مدرسة دولية طفلاً عزف أربع سنوات بجانب طفل لم يحمل الآلة قط. والحل العملي مهمة واحدة بمطالب مختلفة: الإيقاع نفسه، والطفل الأكثر خبرة يضيف خطاً والمبتدئ يحفظ النبضة."),
  ("h2","العروض والطابور الصباحي"),
  ("p","العرض المدرسي مهارة مختلفة عن الدرس. يعني اختيار مادة يستطيع الفصل تقديمها فعلاً في الوقت المتاح، وتوزيع الأدوار بحيث لا يحمل الأقوى كل شيء، والتدريب على الدخولات والنهاية لا على الوسط."),
  ("h2","ما ينتقل إلى الدروس الفردية"),
  ("p","البنية، وخطة مكتوبة، وتقدم يراه الأهل. من قرأ تقرير مدرسة يعرف كيف يبدو فصل دراسي من العمل، والدروس الفردية يجب أن تُظهر الشيء نفسه.")]}}
_pw28=_HW2.write
class _Cap28:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write28(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw28(s,t)
    cap=_Cap28(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw28(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s16=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s16 in _DEEP28 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP28[_s16]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write28


# --- Batch 29: arabic diction + wedding singing + how-to-sing-high-notes guide (2026-12-03) ---
P["arabic-diction-for-singers"]=("Arabic Diction for Singers","النطق العربي للمغنين","Arabic diction coaching for singers","تدريب النطق العربي للمغنين",
 "Arabic diction coaching with Moha: the consonants that give away a non-native singer, the long vowels that carry the melody, and phrasing that sounds sung rather than read.",
 "تدريب النطق العربي للمغنين مع محمد ناصر: الحروف التي تكشف المغني غير العربي، وحروف العلة الطويلة التي تحمل اللحن، وصياغة تبدو مغنّاة لا مقروءة.",
 ["Moha coaches singers on Arabic diction, online or in person in Cairo by arrangement. He is a native Arabic speaker and works in Egyptian Arabic and in the formal pronunciation used in classical Arabic song.",
  "Arabic is hard to sing for two reasons. It has consonants that do not exist in European languages, and it has long vowels that carry the melody while the short ones barely register. A singer who treats both the same way sounds wrong even when every note is right.",
  "Work starts with the sounds that give a non-native singer away: the ayn and the ha from the throat without pressing, the qaf further back than a k, and the emphatic consonants that colour the vowel next to them.",
  "Then the vowels. In Arabic song the long vowels carry the note, and the short ones are written but hardly sounded. Giving every short vowel its own length is what makes a sung line sound like reading aloud.",
  "Then phrasing and the written word: where one word ends and the next begins, which consonant doubles, and where the melody is allowed to stretch a vowel rather than add a syllable.",
  "For singers whose Arabic is already fluent the work is different. It is usually one regional accent showing through, or a habit of singing the written form when the song wants the spoken one.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the song you are working on."],
 ["يدرّب محمد ناصر المغنين على النطق العربي، أونلاين أو حضورياً في القاهرة بالاتفاق. وهو ناطق أصلي بالعربية، ويعمل بالعامية المصرية وبالنطق الفصيح المستخدم في الأغنية العربية الكلاسيكية.",
  "العربية صعبة في الغناء لسببين: فيها حروف لا توجد في اللغات الأوروبية، وفيها حروف علة طويلة تحمل اللحن بينما القصيرة تكاد لا تُسمع. ومن يعامل الاثنين بالطريقة نفسها يبدو خطأً وإن كانت كل نغمة صحيحة.",
  "يبدأ العمل بالحروف التي تكشف المغني غير العربي: العين والحاء من الحلق دون ضغط، والقاف أبعد من الكاف، والحروف المفخمة التي تُلوّن العلة المجاورة لها.",
  "ثم العلل. في الأغنية العربية تحمل العلة الطويلة النغمة، والقصيرة مكتوبة لكنها لا تُنطق فعلياً. وإعطاء كل علة قصيرة زمنها هو ما يجعل السطر المغنى يبدو قراءة بصوت عالٍ.",
  "ثم الصياغة والكلمة المكتوبة: أين تنتهي الكلمة وتبدأ التالية، وأي حرف يُشدَّد، وأين يُسمح للحن بمدّ علة بدل إضافة مقطع.",
  "ولمن لغتهم العربية فصيحة بالفعل يختلف العمل: يكون عادةً لهجة إقليمية تظهر في الغناء، أو عادة نطق الشكل المكتوب حين تطلب الأغنية النطق العامي.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر الأغنية التي تعمل عليها."])
P["singing-for-weddings-and-events"]=("Singing for Weddings and Events","الغناء في الأعراس والمناسبات","Singing lessons for a wedding or an event","دروس غناء لمناسبة أو عرس",
 "Preparation for singing at a wedding or an event: a song in a key your voice can carry, the cut that keeps a room listening, and rehearsing the four moments that go wrong in front of people.",
 "التحضير للغناء في عرس أو مناسبة: أغنية في مقام يحمله صوتك، وقطع يجعل الغرفة تستمع، وتدريب على المواضع الأربعة التي تفسد أمام الناس.",
 ["Moha works with people preparing to sing at a wedding, an engagement, a graduation or a family event, online or in person in Cairo by arrangement, in Arabic or English.",
  "Most people arrive with a song chosen because they love it, in the key a professional recorded it in. The first job is usually moving it into a key the voice can carry for the whole song, not just the first verse.",
  "Then the cut. A three-minute recording is often a minute too long in front of a room, and deciding what to cut at the start is what makes the rehearsals useful.",
  "The moments that go wrong in front of people are specific and predictable: the first line, the entrance after the instrumental, the high note at the end, and the point where the room starts talking. Those are rehearsed on their own, standing, out loud.",
  "Rehearsing with the actual backing track, or the actual musician, matters more than rehearsing alone. Singing to a recording in headphones is a different skill from singing with a band in a room that is louder than you expected.",
  "Nerves are handled by preparation rather than by advice: knowing where you breathe, where you can look up at the room, and what you will do if a line goes missing.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with the song and the date."],
 ["يعمل محمد ناصر مع من يستعدون للغناء في عرس أو خطوبة أو تخرج أو مناسبة عائلية، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية.",
  "معظم الناس يأتون بأغنية اختاروها لأنهم يحبونها، في المقام الذي سجّلها به محترف. وأول عمل عادةً نقلها إلى مقام يستطيع الصوت حمله على طول الأغنية لا في المقطع الأول فقط.",
  "ثم القطع. أغنية مسجلة ثلاث دقائق تكون غالباً أطول بدقيقة مما تحتمله الغرفة، وتحديد ما يُحذف في البداية هو ما يجعل التدريب مفيداً.",
  "المواضع التي تفسد أمام الناس محددة ويمكن توقعها: السطر الأول، والدخول بعد الموسيقى، والنغمة العالية في النهاية، واللحظة التي تبدأ فيها الغرفة بالكلام. هذه تُدرَّب منفردة، واقفاً، وبصوت مسموع.",
  "التدريب مع الموسيقى الفعلية أو العازف الفعلي أهم من التدريب وحدك. الغناء على تسجيل في السماعات مهارة مختلفة عن الغناء مع فرقة في غرفة أعلى مما توقعت.",
  "التوتر يُعالَج بالتحضير لا بالنصيحة: أن تعرف أين تتنفس، وأين يمكنك أن ترفع نظرك إلى الغرفة، وماذا ستفعل إن ضاع سطر.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر الأغنية والتاريخ."])
ART["how-to-sing-high-notes"]=("How to Sing High Notes","كيف تغني النغمات العالية","How to sing high notes without straining","كيف تغني النغمات العالية دون إجهاد",
 "How to sing high notes: what actually changes as the voice rises, the vowel adjustments that make the top easier, and practice that builds range without pressing.",
 "كيف تغني النغمات العالية: ما يتغير فعلاً حين يرتفع الصوت، وتعديلات العلة التي تسهّل الطبقة العالية، وتدريب يبني المساحة دون ضغط.",
 ["High notes are not made by pushing harder. As the voice rises the folds stretch and thin, and the space above them has to change shape; pushing air at a note that is already thin is exactly what makes it crack or vanish.",
  "Start from a note you can already sing well. Most singers have a note above their comfortable range that works when they are relaxed and fails when they try. That is the edge of the working range, and it moves up with practice, not with will.",
  "Change the vowel as you go up. An open ah that is easy in the middle of the voice goes tight at the top, while narrowing towards uh or oo keeps the space without pressing. The word on the page stays the same; the vowel you actually sing does not.",
  "Keep the volume honest. A high note sung at full volume before the coordination exists is a shout. Practise it at medium volume until it is reliable, and let it grow afterwards.",
  "Practise in short slides rather than leaps: a five-note scale up and back on a narrow vowel, moved up a semitone at a time. Leaping at the top note from cold teaches fear, not range.",
  "Do not practise high notes on a tired voice, and stop at the first scratch. Range is built over weeks, and one strained session costs more than a week of good ones gains.",
  "A note that is always flat, always cracks, or always hurts at the same pitch is a coordination problem that needs someone listening, not more repetitions of the same attempt."],
 ["النغمات العالية لا تُصنع بدفع أقوى. حين يرتفع الصوت تتمدد الحبال وترقّ، ويجب أن يتغير شكل المساحة فوقها؛ ودفع الهواء في نغمة رقيقة بالفعل هو بالضبط ما يجعلها تنقطع أو تختفي.",
  "ابدأ من نغمة تغنيها جيداً بالفعل. لمعظم المغنين نغمة فوق مساحتهم المريحة تعمل حين يكونون مرتاحين وتفشل حين يحاولون. تلك هي حافة المساحة العاملة، وترتفع بالتدريب لا بالإرادة.",
  "غيّر العلة وأنت تصعد. الألف المفتوحة السهلة في وسط الصوت تصبح مشدودة في الأعلى، والتضييق نحو الضمة أو الواو يحفظ المساحة دون ضغط. الكلمة على الصفحة تبقى كما هي؛ والعلة التي تغنيها فعلاً تتغير.",
  "أبقِ الصوت صادقاً. النغمة العالية بصوت كامل قبل أن يوجد التنسيق هي صياح. تدرّب عليها بصوت متوسط حتى تصبح موثوقة، ثم دعها تكبر بعد ذلك.",
  "تدرّب بانزلاقات قصيرة لا بقفزات: سلم من خمس نغمات صعوداً وعودة على علة ضيقة، مرفوعاً نصف تون في كل مرة. القفز إلى النغمة العالية من البرد يعلّم الخوف لا المساحة.",
  "لا تتدرب على النغمات العالية بصوت متعب، وتوقف عند أول حكة. المساحة تُبنى على مدى أسابيع، وجلسة مجهدة واحدة تكلف أكثر مما تكسبه أسبوع من الجلسات الجيدة.",
  "النغمة التي تكون منخفضة دائماً أو تنقطع دائماً أو تؤلم دائماً عند الطبقة نفسها مشكلة تنسيق تحتاج من يستمع، لا تكراراً للمحاولة نفسها."])
P["how-to-sing-high-notes"]=ART["how-to-sing-high-notes"]
_LB_SLUGS|={"arabic-diction-for-singers","singing-for-weddings-and-events"}
_REL29={
"arabic-diction-for-singers":('<p>Related: <a href="/arabic-vocal-coach/">Arabic vocal coach</a> · <a href="/vocal-coach-egypt/">Vocal coach in Egypt</a> · <a href="/singing-lessons/">Singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/arabic-vocal-coach/">مدرب صوت عربي</a> · <a href="/ar/vocal-coach-egypt/">مدرب صوت في مصر</a> · <a href="/ar/singing-lessons/">دروس الغناء</a></p>'),
"singing-for-weddings-and-events":('<p>Related: <a href="/choosing-songs-that-fit-your-voice/">Choosing songs that fit your voice</a> · <a href="/performance-preparation-for-singers/">Performance preparation</a> · <a href="/how-to-sing-with-expression/">Singing with expression</a></p>','<p>صفحات ذات صلة: <a href="/ar/choosing-songs-that-fit-your-voice/">اختيار أغانٍ تناسب صوتك</a> · <a href="/ar/performance-preparation-for-singers/">التحضير للأداء</a> · <a href="/ar/how-to-sing-with-expression/">الغناء بتعبير</a></p>'),
"how-to-sing-high-notes":('<p>Related: <a href="/vocal-warm-up-routine-for-intermediate-singers/">Warm-up routine</a> · <a href="/pitch-accuracy-exercises-for-singers/">Pitch accuracy exercises</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/vocal-warm-up-routine-for-intermediate-singers/">روتين الإحماء</a> · <a href="/ar/pitch-accuracy-exercises-for-singers/">تمارين دقة النغمة</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"vocal-coach-egypt":('<p>Related: <a href="/arabic-diction-for-singers/">Arabic diction for singers</a> · <a href="/vocal-coach/">Vocal coach in Cairo and online</a> · <a href="/arabic-vocal-coach/">Arabic vocal coach</a></p>','<p>صفحات ذات صلة: <a href="/ar/arabic-diction-for-singers/">النطق العربي للمغنين</a> · <a href="/ar/vocal-coach/">مدرب صوت في القاهرة وأونلاين</a> · <a href="/ar/arabic-vocal-coach/">مدرب صوت عربي</a></p>'),
"online-vs-private-singing-lessons":('<p>Related: <a href="/singing-for-weddings-and-events/">Singing for a wedding or event</a> · <a href="/online-singing-lessons/">Online singing lessons</a> · <a href="/singing-lessons/">Singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/singing-for-weddings-and-events/">الغناء في عرس أو مناسبة</a> · <a href="/ar/online-singing-lessons/">دروس غناء أونلاين</a> · <a href="/ar/singing-lessons/">دروس الغناء</a></p>'),
"how-to-read-music-for-beginners":('<p>Related: <a href="/how-to-sing-high-notes/">How to sing high notes</a> · <a href="/how-to-find-your-vocal-range/">Finding your vocal range</a> · <a href="/singing-lessons/">Singing lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-high-notes/">كيف تغني النغمات العالية</a> · <a href="/ar/how-to-find-your-vocal-range/">إيجاد مساحتك الصوتية</a> · <a href="/ar/singing-lessons/">دروس الغناء</a></p>'),
"vocal-warm-up-routine-for-intermediate-singers":('<p>Related: <a href="/how-to-sing-high-notes/">How to sing high notes</a> · <a href="/pitch-accuracy-exercises-for-singers/">Pitch accuracy exercises</a> · <a href="/how-to-warm-up-your-voice/">How to warm up your voice</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-high-notes/">كيف تغني النغمات العالية</a> · <a href="/ar/pitch-accuracy-exercises-for-singers/">تمارين دقة النغمة</a> · <a href="/ar/how-to-warm-up-your-voice/">كيف تحمي صوتك</a></p>')}
_pw29=_HW2.write
class _Cap29:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write29(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw29(s,t)
    cap=_Cap29(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw29(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s17=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s17 in _REL29 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL29[_s17]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s17 in ("arabic-diction-for-singers","singing-for-weddings-and-events"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write29


# --- Depth edit 30: guitar-for-beginners + maqam-basics get real sections (2026-12-03) ---
_DEEP30={
"guitar-for-beginners":{
 "en":[("h2","The first two weeks"),
  ("p","The first two weeks are one chord, one strum, and one change. Everything else waits. A beginner who leaves the first fortnight able to move between two chords in time can learn the rest; a beginner who leaves with ten chords half-learned usually stops."),
  ("p","Sore fingertips are normal and pass in about ten days. They are not a sign of doing it wrong, and they are the reason short daily practice beats one long session a week: the skin adapts to frequency, not to duration."),
  ("h2","How to press a string"),
  ("p","Press just behind the fret, not on it and not in the middle of the space, with the fingertip rather than the pad. The thumb sits behind the neck, roughly opposite the second finger, and the wrist stays straight rather than bent up towards the body."),
  ("p","A note that buzzes is almost always one of three things: the finger is too far from the fret, another finger is touching the string by accident, or the string is being pressed with the flat of the finger."),
  ("h2","Strum before the chords work"),
  ("p","The right hand can learn rhythm on muted strings, with the left hand resting lightly across them. That way a beginner can keep time and strum evenly for weeks before the chord changes are fast enough, instead of stopping every bar to move a finger."),
  ("h2","Choosing the instrument"),
  ("p","A first guitar has to stay in tune and be comfortable to hold. Action that is too high makes every chord hurt and every barre impossible; strings that are too heavy do the same. A moderately priced guitar with light strings and a setup is a better first instrument than a cheap one that fights back, and a smaller body helps anyone with shorter arms."),
  ("h2","Practising with a song"),
  ("p","Pick songs with three or four chords in a key you can sing in, and transpose them if the recorded key does not fit. A song is not a reward for finishing the exercises; it is where the exercises have to survive, and it is what keeps the instrument in someone's hands.")],
 "ar":[("h2","أول أسبوعين"),
  ("p","أول أسبوعين: كورد واحد، وضربة واحدة، وتغيير واحد. وكل شيء آخر ينتظر. المبتدئ الذي يخرج من الأسبوعين قادراً على الانتقال بين كوردين في الوقت يتعلم الباقي؛ ومن يخرج بعشرة كوردات نصف متعلمة يتوقف عادة."),
  ("p","ألم أطراف الأصابع طبيعي ويزول في نحو عشرة أيام. وهو ليس علامة خطأ، وهو سبب تفوق التدريب اليومي القصير على جلسة طويلة أسبوعياً: الجلد يتكيف مع التكرار لا مع المدة."),
  ("h2","كيف تضغط الوتر"),
  ("p","اضغط خلف الفريت مباشرة، لا عليه ولا في منتصف المسافة، وبطرف الإصبع لا ببطانته. والإبهام خلف الرقبة في مواجهة الإصبع الثاني تقريباً، والرسغ يبقى مستقيماً لا منحنياً نحو الجسم."),
  ("p","الوتر الذي يطنّ يكون في ثلاث حالات تقريباً: الإصبع بعيد عن الفريت، أو إصبع آخر يلمس الوتر بالخطأ، أو الوتر يُضغط بباطن الإصبع."),
  ("h2","اضرب قبل أن تعمل الكوردات"),
  ("p","تستطيع اليد اليمنى تعلم الإيقاع على أوتار مكتومة، واليد اليسرى مستلقية عليها بخفة. فيحفظ المبتدئ الوقت ويضرب بانتظام أسابيع قبل أن تصبح التغييرات سريعة، بدل أن يتوقف في كل مازورة لتحريك إصبع."),
  ("h2","اختيار الآلة"),
  ("p","أول جيتار يجب أن يبقى مضبوطاً وأن يكون مريحاً في الحمل. المسافة العالية تجعل كل كورد مؤلماً وكل بار مستحيلاً؛ والأوتار الثقيلة تفعل الشيء نفسه. جيتار بسعر معقول مع أوتار خفيفة وضبط جيد أفضل من رخيص يقاومك، والجسم الأصغر يساعد من أذرعهم أقصر."),
  ("h2","التدريب بأغنية"),
  ("p","اختر أغاني بثلاثة أو أربعة كوردات في مقام تستطيع الغناء فيه، وانقلها إن لم يناسب المقام المسجل. الأغنية ليست مكافأة بعد التمارين؛ بل هي حيث يجب أن تصمد التمارين، وهي ما يبقي الآلة في يد صاحبها.")]},
"maqam-basics-for-beginners":{
 "en":[("h2","A maqam is not a scale"),
  ("p","A scale is a set of notes. A maqam is a set of notes plus a way of behaving: which note is home, which note the phrase settles on at the end of a line, which notes are leaned on, and how the melody is allowed to move between them."),
  ("p","That is why playing a maqam up and down as an exercise sounds like a scale and not like music. The scale is the raw material; the phrases are the maqam."),
  ("h2","The intervals that define it"),
  ("p","What separates one maqam from another is usually one or two intervals, not the whole set of notes. The most distinctive of them are the neutral ones, the seconds and thirds that sit between the small and the large interval of Western music, and which are the reason a maqam can sound neither major nor minor to an ear trained on European music."),
  ("p","They are not out of tune. A singer or player who flattens a neutral interval towards the nearest Western note removes the thing that identifies the maqam."),
  ("h2","Four to start with"),
  ("p","Rast and Bayati are the two most useful starting points for a singer: Rast is close to a major scale with one altered note and is the easier of the two to hold in tune, and Bayati has a distinctive second degree that teaches the ear what a neutral interval feels like."),
  ("p","Hijaz is the one most people recognise without knowing its name, and Nahawand is the closest to a Western minor. Learning those four gives a singer or an oud player enough to hear the difference between families of maqamat, which is the real beginner goal."),
  ("h2","How to learn one"),
  ("p","Listen to a taqsim or a song in the maqam before playing a single note of it. Then sing the home note until it is boring. Then learn one phrase, by ear, and stop. Then move that phrase to another starting note, which is how the ear learns the shape rather than the fingering."),
  ("h2","The usual beginner mistakes"),
  ("p","Playing the scale instead of the phrases. Treating the neutral intervals as mistakes and correcting them towards Western notes. Modulating to a second maqam before the first one is secure. And learning maqamat by name on paper without ever hearing one played slowly enough to copy.")],
 "ar":[("h2","المقام ليس سلماً"),
  ("p","السلم مجموعة نغمات. والمقام مجموعة نغمات مع سلوك: أي نغمة هي البيت، وعلى أي نغمة تستقر الجملة في نهاية السطر، وأي النغمات يُتكأ عليها، وكيف يُسمح للحن بالتحرك بينها."),
  ("p","ولهذا يبدو عزف المقام صعوداً وهبوطاً كتمرين سلماً لا موسيقى. السلم هو المادة الخام؛ والجُمل هي المقام."),
  ("h2","المسافات التي تعرّفه"),
  ("p","ما يفصل مقاماً عن آخر عادةً مسافة أو مسافتان لا مجموعة النغمات كلها. وأكثرها تمييزاً المسافات المحايدة، الثانية والثالثة التي تقع بين المسافة الصغيرة والكبيرة في الموسيقى الغربية، وهي سبب أن المقام قد يبدو لا كبيراً ولا صغيراً لأذن تعوّدت الموسيقى الأوروبية."),
  ("p","وهي ليست نشازاً. من يخفض مسافة محايدة نحو أقرب نغمة غربية يزيل ما يعرّف المقام."),
  ("h2","أربعة للبداية"),
  ("p","راست وبياتي أنفع بدايتين للمغني: الراست قريب من سلم كبير بنغمة واحدة مغيّرة وهو أسهل في الثبات على النغمة، والبياتي فيه درجة ثانية مميزة تعلّم الأذن كيف يكون الإحساس بالمسافة المحايدة."),
  ("p","حجاز هو المقام الذي يعرفه معظم الناس دون أن يعرفوا اسمه، ونهاوند أقرب إلى الصغير الغربي. وتعلم هذه الأربعة يعطي المغني أو عازف العود ما يكفي لسماع الفرق بين عائلات المقامات، وهو هدف المبتدئ الحقيقي."),
  ("h2","كيف تتعلم مقاماً"),
  ("p","استمع إلى تقاسيم أو أغنية في المقام قبل أن تعزف نغمة واحدة منه. ثم غنِّ نغمة البيت حتى تملّ. ثم تعلّم جملة واحدة بالسمع وتوقف. ثم انقل تلك الجملة إلى نغمة بداية أخرى، وهكذا تتعلم الأذن الشكل لا الأصابع."),
  ("h2","أخطاء المبتدئ المعتادة"),
  ("p","عزف السلم بدل الجُمل. ومعاملة المسافات المحايدة كأخطاء وتصحيحها نحو نغمات غربية. والانتقال إلى مقام ثانٍ قبل أن يستقر الأول. وتعلم المقامات بالاسم على الورق دون سماع أحدها معزوفاً ببطء يكفي للتقليد.")]}}
_pw30=_HW2.write
class _Cap30:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write30(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw30(s,t)
    cap=_Cap30(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw30(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s18=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s18 in _DEEP30 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP30[_s18]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write30


# --- Batch 31: oud for singers + adults who think they cannot sing + tuning-an-oud guide (2026-12-03) ---
P["oud-for-singers"]=("Oud for Singers","العود للمغنين","Oud for singers: accompanying yourself in Arabic song","العود للمغنين: مصاحبة صوتك في الأغنية العربية",
 "Oud lessons for singers: accompanying your own voice, leaving space for the melody, and the patterns that hold a song steady while you sing.",
 "دروس عود للمغنين: مصاحبة صوتك، وإفساح المجال للحن، وأنماط تحفظ الأغنية ثابتة وأنت تغني.",
 ["Moha teaches oud to singers who want to accompany themselves, online or in person in Cairo by arrangement, in Arabic or English.",
  "Accompanying a voice is a different job from playing a solo. The oud has to leave space, follow the singer's breath, and stay out of the way of the melody, which is why a player who sounds beautiful alone can still be difficult to sing with.",
  "Work starts with the basic patterns: a bass note and a strum, the same rhythm kept steady, and the fills placed where the voice is not. Nothing decorative until the voice can sit on top comfortably.",
  "Then the maqam. Most singers sing in two or three, so the oud work is to know those well enough to find the home note quickly and to know which notes to lean on when the voice holds a long one.",
  "Transposing matters more here than it does for a solo player. A key that is comfortable for the voice may sit awkwardly on the oud, and the practical answer is to learn the same song in two positions rather than push the voice somewhere it does not want to go.",
  "Singing and playing together is trained in order: the pattern first until it needs no attention, then the voice phrase by phrase, starting with the phrase that is easiest to sing rather than the first one in the song.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with a song you want to accompany yourself on."],
 ["يدرّس محمد ناصر العود للمغنين الذين يريدون مصاحبة أنفسهم، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية.",
  "مصاحبة الصوت عمل مختلف عن العزف المنفرد. على العود أن يفسح المجال، ويتابع نفس المغني، ويبتعد عن طريق اللحن، ولهذا قد يكون عازف جميل وحده صعباً في الغناء معه.",
  "يبدأ العمل بالأنماط الأساسية: نغمة باس وضربة، والإيقاع نفسه ثابتاً، والحشو في المواضع التي لا يوجد فيها صوت. ولا زخرفة قبل أن يستقر الصوت فوقها بارتياح.",
  "ثم المقام. معظم المغنين يغنون في مقامين أو ثلاثة، فعمل العود أن يعرفها جيداً بما يكفي لإيجاد نغمة البيت بسرعة، ولمعرفة النغمات التي يُتكأ عليها حين يمدّ الصوت نغمة طويلة.",
  "النقل بين المقامات أهم هنا من العزف المنفرد. المقام المريح للصوت قد يكون صعباً على العود، والحل العملي أن تتعلم الأغنية نفسها في وضعين بدل دفع الصوت إلى مكان لا يريده.",
  "الغناء والعزف معاً يُدرَّبان بالترتيب: النمط أولاً حتى لا يحتاج انتباهاً، ثم الصوت جملة جملة، بدءاً بالجملة الأسهل في الغناء لا الأولى في الأغنية.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر أغنية تريد أن تصاحب نفسك عليها."])
P["singing-lessons-for-adults-who-cannot-sing"]=("Singing Lessons for Adults Who Think They Cannot Sing","دروس غناء للكبار الذين يظنون أنهم لا يستطيعون الغناء","Singing lessons for adults who think they cannot sing","دروس غناء للكبار الذين يظنون أنهم لا يستطيعون الغناء",
 "Singing lessons for adults who believe they cannot sing: what being tone deaf usually means, how pitch matching is learned, and what the first lessons actually do.",
 "دروس غناء للكبار الذين يظنون أنهم لا يستطيعون الغناء: ما يعنيه فقدان السمع الموسيقي عادةً، وكيف تُتعلم مطابقة النغمة، وما تفعله الدروس الأولى فعلاً.",
 ["Moha teaches adults who have decided they cannot sing, online or in person in Cairo by arrangement, in Arabic or English.",
  "Most people who call themselves tone deaf are not. Tone deafness in the clinical sense is rare. What is common is never having been taught to match a pitch, and having been told once, usually as a child, to just mouth the words.",
  "The first skill is matching one note. The teacher plays or sings a note, the student finds it, and the work is noticing whether the note came out above or below before correcting it. That one skill, learned slowly, changes everything after it.",
  "Then two notes, then a short phrase, then a song. The order is not negotiable, and it is why adults who start with a song they love often stall while adults who spend three weeks on one note usually do not.",
  "Volume and confidence are separate problems. A quiet voice that is accurate is far easier to work with than a loud one that is not, so nobody is asked to sing loudly in the first lessons, and nobody is asked to perform.",
  "What lessons cannot do is turn a voice into a different instrument. What they usually do is make a voice usable, in tune, and something the person is willing to be heard doing, which is what most adults actually wanted in the first place.",
  "He has 10 years of teaching experience and a Bachelor of Music Education from Helwan University (2020), and has taught in international schools. He teaches in person in Cairo at leading music academies and specialised venues across Egypt, and has worked as a voice coach at the opera. To book, send a message on WhatsApp or email mmohanaser@gmail.com with what you would like to be able to sing."],
 ["يدرّس محمد ناصر الكبار الذين قرروا أنهم لا يستطيعون الغناء، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية.",
  "معظم من يصفون أنفسهم بفقدان السمع الموسيقي ليسوا كذلك. فقدان السمع الموسيقي بالمعنى الطبي نادر. والشائع أن أحداً لم يعلّمهم مطابقة نغمة، وأن أحداً قال لهم مرة، في الطفولة عادة، أن يحركوا شفاههم فقط.",
  "أول مهارة هي مطابقة نغمة واحدة. يعزف المدرّب نغمة أو يغنيها، ويجدها الطالب، والعمل هو ملاحظة هل خرجت النغمة أعلى أم أقل قبل تصحيحها. هذه المهارة الواحدة، إذا تعلمت ببطء، تغيّر كل ما بعدها.",
  "ثم نغمتان، ثم جملة قصيرة، ثم أغنية. والترتيب غير قابل للتفاوض، ولهذا يتعثر الكبار الذين يبدأون بأغنية يحبونها، بينما من يقضون ثلاثة أسابيع على نغمة واحدة لا يتعثرون عادة.",
  "الصوت والثقة مشكلتان منفصلتان. الصوت الهادئ الدقيق أسهل بكثير في العمل من العالي غير الدقيق، فلا يُطلب من أحد أن يغني بصوت عالٍ في الدروس الأولى، ولا أن يؤدي أمام أحد.",
  "ما لا تفعله الدروس هو تحويل الصوت إلى آلة أخرى. وما تفعله عادةً أن تجعل الصوت صالحاً للاستخدام، ومضبوطاً، وشيئاً يقبل صاحبه أن يُسمع به، وهذا هو ما أراده معظم الكبار من البداية.",
  "لديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)، ودرّس في مدارس دولية. ويدرّس حضورياً في القاهرة في أكاديميات موسيقى كبرى وأماكن متخصصة في مصر، وقد عمل كمدرب صوت في الأوبرا. للحجز راسلنا على واتساب أو بالبريد mmohanaser@gmail.com واذكر ما تود أن تستطيع غناءه."])
ART["how-to-tune-an-oud"]=("How to Tune an Oud","كيف تضبط العود","How to tune an oud","كيف تضبط العود",
 "How to tune an oud: the courses and their intervals, tuning by ear against a reference, and why an oud goes out of tune in a warm room.",
 "كيف تضبط العود: الأوتار المزدوجة ومسافاتها، والضبط بالسمع على نغمة مرجعية، ولماذا يخرج العود من الضبط في غرفة دافئة.",
 ["An oud has courses of two strings tuned in unison, and the courses are tuned in fourths with one interval that changes depending on the tuning being used. That is why two oud players can honestly disagree about what standard tuning is.",
  "Learn to tune against a reference, not only with a tuner. Play the reference note, sing it, then find it on the instrument. The ear that can find a note is the same ear that will later keep a maqam in tune.",
  "Tune the lowest course first and work upwards, checking each course against the one below by playing the interval between them. Tuning every string to a device separately can leave an oud subtly out of tune with itself.",
  "New strings stretch and will not hold. Expect to retune constantly for the first week, and change one course at a time so the instrument keeps its shape and its sound.",
  "Heat and humidity move an oud more than most instruments. A warm room, a car in the sun, or an open window will put it out of tune, and a wooden instrument also shifts with the seasons. That is normal rather than a fault.",
  "The pegs are friction pegs, so tuning is a small push and a small turn rather than a twist. Pushing the peg in as you turn it is what stops it slipping afterwards.",
  "A course that will not stay in tune at all usually means a worn string or a slipping peg, not a bad ear. Change the string, seat the peg again, and only then start doubting the tuning."],
 ["العود أوتاره مزدوجة، كل وترين مضبوطان معاً، والأوتار مضبوطة بالمسافات الرابعة مع مسافة واحدة تتغير حسب الضبط المستخدم. ولهذا قد يختلف عازفان بصدق حول ما هو الضبط القياسي.",
  "تعلّم الضبط على نغمة مرجعية لا بالضابط الإلكتروني وحده. اعزف النغمة المرجعية، وغنِّها، ثم جدها على الآلة. الأذن التي تجد نغمة هي نفسها التي تحفظ المقام مضبوطاً لاحقاً.",
  "اضبط أدنى وتر أولاً واصعد، وتحقّق من كل وتر مقابل الذي تحته بعزف المسافة بينهما. ضبط كل وتر على جهاز منفصل قد يترك العود غير مضبوط مع نفسه.",
  "الأوتار الجديدة تتمدد ولا تثبت. توقّع إعادة الضبط باستمرار في الأسبوع الأول، وغيّر وتراً واحداً في المرة حتى تحفظ الآلة شكلها وصوتها.",
  "الحرارة والرطوبة تحرّك العود أكثر من معظم الآلات. غرفة دافئة أو سيارة في الشمس أو نافذة مفتوحة تخرجه من الضبط، والآلة الخشبية تتغير أيضاً مع الفصول. وهذا طبيعي لا عيب.",
  "المفاتيح احتكاكية، فالضبط دفعة صغيرة ولفة صغيرة لا ليّ. ودفع المفتاح إلى الداخل أثناء اللف هو ما يمنعه من الانزلاق بعد ذلك.",
  "الوتر الذي لا يثبت أبداً يعني عادةً وتراً متآكلاً أو مفتاحاً منزلقاً، لا أذناً سيئة. غيّر الوتر، وأعد تثبيت المفتاح، وبعدها فقط ابدأ بالشك في الضبط."])
P["how-to-tune-an-oud"]=ART["how-to-tune-an-oud"]
_LB_SLUGS|={"oud-for-singers","singing-lessons-for-adults-who-cannot-sing"}
_REL31={
"oud-for-singers":('<p>Related: <a href="/oud-lessons/">Oud lessons</a> · <a href="/online-oud-lessons/">Online oud lessons</a> · <a href="/oud-teacher-cairo/">Oud teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/oud-lessons/">دروس العود</a> · <a href="/ar/online-oud-lessons/">دروس عود أونلاين</a> · <a href="/ar/oud-teacher-cairo/">مدرّس عود في القاهرة</a></p>'),
"singing-lessons-for-adults-who-cannot-sing":('<p>Related: <a href="/vocal-coach-for-adults/">Vocal coaching for adults</a> · <a href="/singing-lessons-for-beginners/">Singing lessons for beginners</a> · <a href="/pitch-accuracy-exercises-for-singers/">Pitch accuracy exercises</a></p>','<p>صفحات ذات صلة: <a href="/ar/vocal-coach-for-adults/">تدريب صوتي للكبار</a> · <a href="/ar/singing-lessons-for-beginners/">دروس غناء للمبتدئين</a> · <a href="/ar/pitch-accuracy-exercises-for-singers/">تمارين دقة النغمة</a></p>'),
"how-to-tune-an-oud":('<p>Related: <a href="/how-to-choose-an-oud-for-beginners/">Choosing an oud</a> · <a href="/oud-for-beginners/">Oud for beginners</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-choose-an-oud-for-beginners/">اختيار العود</a> · <a href="/ar/oud-for-beginners/">العود للمبتدئين</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"oud-lessons":('<p>Related: <a href="/oud-for-singers/">Oud for singers</a> · <a href="/online-oud-lessons/">Online oud lessons</a> · <a href="/oud-teacher-cairo/">Oud teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/oud-for-singers/">العود للمغنين</a> · <a href="/ar/online-oud-lessons/">دروس عود أونلاين</a> · <a href="/ar/oud-teacher-cairo/">مدرّس عود في القاهرة</a></p>'),
"music-lessons-for-adults":('<p>Related: <a href="/singing-lessons-for-adults-who-cannot-sing/">Adults who think they cannot sing</a> · <a href="/vocal-coach-for-adults/">Vocal coaching for adults</a> · <a href="/music-lessons-for-children/">Music lessons for children</a></p>','<p>صفحات ذات صلة: <a href="/ar/singing-lessons-for-adults-who-cannot-sing/">الكبار الذين يظنون أنهم لا يستطيعون الغناء</a> · <a href="/ar/vocal-coach-for-adults/">تدريب صوتي للكبار</a> · <a href="/ar/music-lessons-for-children/">دروس موسيقى للأطفال</a></p>'),
"how-to-choose-an-oud-for-beginners":('<p>Related: <a href="/how-to-tune-an-oud/">How to tune an oud</a> · <a href="/oud-for-beginners/">Oud for beginners</a> · <a href="/oud-lessons/">Oud lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-tune-an-oud/">كيف تضبط العود</a> · <a href="/ar/oud-for-beginners/">العود للمبتدئين</a> · <a href="/ar/oud-lessons/">دروس العود</a></p>'),
"oud-teacher-cairo":('<p>Related: <a href="/oud-for-singers/">Oud for singers</a> · <a href="/how-to-tune-an-oud/">How to tune an oud</a> · <a href="/oud-lessons/">Oud lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/oud-for-singers/">العود للمغنين</a> · <a href="/ar/how-to-tune-an-oud/">كيف تضبط العود</a> · <a href="/ar/oud-lessons/">دروس العود</a></p>')}
_pw31=_HW2.write
class _Cap31:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write31(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw31(s,t)
    cap=_Cap31(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw31(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s19=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s19 in _REL31 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL31[_s19]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s19 in ("oud-for-singers","singing-lessons-for-adults-who-cannot-sing"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write31


# --- Depth edit 32: piano-lessons + music-lessons-for-adults + music-lessons-for-children get real sections (2026-12-03) ---
_DEEP32={
"piano-lessons":{
 "en":[("h2","What the first month actually covers"),
  ("p","Sitting height comes first, because almost every tension problem in a beginner starts there. The bench is high enough that the forearms are level with the keys, the feet reach the floor, and the wrists are not dropped below the hand. Five minutes fixing that saves months of correction."),
  ("p","Then five notes, one hand at a time, in a fixed position, with a named finger for each note. The first pieces are played from those five notes so that reading and hand shape are learned together rather than separately."),
  ("p","By the end of a first month most beginners can play a short piece with both hands, name the notes on the staff they have met, and keep a steady pulse with a metronome. That is a real month's work, not a slow one."),
  ("h2","Reading and playing by ear are not rivals"),
  ("p","Reading is what lets a pianist learn music without hearing it first, and it is the skill that makes someone independent of a teacher. The ear is what makes the result sound like music instead of a sequence of correct notes. Lessons build both, and a student who only reads tends to play mechanically, while a student who only copies recordings tends to stall at the first unfamiliar page."),
  ("h2","Online piano lessons: what you need"),
  ("p","An acoustic piano or a digital piano with weighted keys. A keyboard with unweighted keys will teach the notes but not the touch, and touch is most of what a pianist spends years refining, so it is worth knowing the difference from the start rather than discovering it two years in."),
  ("p","The camera angle matters more than the camera. A side view that shows the hands, the keys and the student's posture tells a teacher more in ten seconds than a face-on view does in a whole lesson, and it is the setup worth fixing before the first lesson."),
  ("p","A little latency does not prevent piano lessons. Technique, hand shape, reading and repertoire all work over video, because the work is done slowly and corrected in the moment. Playing duets together is the one thing that suffers, and it is a small part of a beginner's lesson."),
  ("h2","How practice is set"),
  ("p","Short and daily beats long and weekly. Fifteen to twenty minutes a day, split between a technique item, a reading item and the piece being learned, does more than two hours on a Saturday, because the hands consolidate overnight and the reading improves through frequency."),
  ("p","The piece being learned should be the part a student looks forward to, and the exercises should be the smallest part that makes the piece possible. Students who practise only exercises stop, and students who practise only pieces hit a wall in the second year."),
  ("h2","Adults returning after years away"),
  ("p","Returning players usually find that reading comes back within weeks and that the hands are less reliable than they remember. The instinct is to restart at the level they left, which is where the frustration comes from. Starting two levels below that for a month, with the old pieces as a reward rather than the main work, gets back to the old level faster."),
  ("p","Old habits come back with the old pieces, which is why a returning player benefits from a teacher sooner than a complete beginner does: the habits are already there, and some of them are the reason the player stopped.")],
 "ar":[("h2","ماذا يغطي الشهر الأول فعلاً"),
  ("p","ارتفاع الجلوس أولاً، لأن معظم مشاكل الشد عند المبتدئ تبدأ من هناك. المقعد عالٍ بما يكفي لتكون الساعدان في مستوى المفاتيح، والقدمان تصلان إلى الأرض، والرسغان لا يهبطان تحت اليد. خمس دقائق في تصحيح ذلك توفر شهوراً من التصحيح لاحقاً."),
  ("p","ثم خمس نغمات، بيد واحدة في المرة، في وضع ثابت، بإصبع مسمى لكل نغمة. والقطع الأولى تُعزف من تلك النغمات الخمس حتى تُتعلم القراءة وشكل اليد معاً لا منفصلين."),
  ("p","بنهاية الشهر الأول يستطيع معظم المبتدئين عزف قطعة قصيرة بكلتا اليدين، وتسمية النغمات التي تعرفوها على المدرج، والحفاظ على نبض منتظم مع المترونوم. هذا عمل شهر حقيقي لا شهر بطيء."),
  ("h2","القراءة والعزف بالسمع ليسا خصمين"),
  ("p","القراءة هي ما يجعل العازف يتعلم موسيقى دون سماعها أولاً، وهي المهارة التي تجعله مستقلاً عن المدرّس. والأذن هي ما يجعل النتيجة موسيقى لا سلسلة نغمات صحيحة. والدروس تبني الاثنتين، ومن يقرأ فقط يميل إلى العزف الآلي، ومن يقلّد التسجيلات فقط يتوقف عند أول صفحة غير مألوفة."),
  ("h2","دروس البيانو أونلاين: ما تحتاجه"),
  ("p","بيانو أكوستيك أو بيانو رقمي بمفاتيح مثقّلة. والكيبورد بمفاتيح غير مثقّلة يعلّم النغمات لا اللمسة، واللمسة معظم ما يصقله العازف سنوات، فالأفضل معرفة الفرق من البداية لا اكتشافه بعد سنتين."),
  ("p","زاوية الكاميرا أهم من الكاميرا. المنظر الجانبي الذي يُظهر اليدين والمفاتيح ووضع الجسم يعطي المدرّب في عشر ثوانٍ أكثر مما يعطيه منظر الوجه في درس كامل، وهو الوضع الذي يستحق التصحيح قبل الدرس الأول."),
  ("p","التأخير البسيط لا يمنع دروس البيانو. التقنية وشكل اليد والقراءة والريبرتوار كلها تعمل بالفيديو، لأن العمل يجري ببطء ويُصحح في اللحظة. العزف الثنائي المتزامن هو الشيء الوحيد الذي يتأثر، وهو جزء صغير من درس المبتدئ."),
  ("h2","كيف يُحدد التدريب"),
  ("p","القصير اليومي أفضل من الطويل الأسبوعي. خمس عشرة إلى عشرين دقيقة يومياً، موزعة بين بند تقني وبند قراءة والقطعة التي تُتعلم، تفعل أكثر من ساعتين يوم السبت، لأن اليدين تثبّتان ما تعلمتاه ليلاً والقراءة تتحسن بالتكرار."),
  ("p","القطعة التي تُتعلم يجب أن تكون الجزء الذي ينتظره الطالب، والتمارين أصغر جزء يجعل القطعة ممكنة. من يتدرب على التمارين فقط يتوقف، ومن يتدرب على القطع فقط يصطدم بحائط في السنة الثانية."),
  ("h2","الكبار العائدون بعد سنوات"),
  ("p","من يعود بعد انقطاع يجد عادةً أن القراءة تعود في أسابيع وأن اليدين أقل ثباتاً مما يتذكر. والغريزة أن يبدأ من المستوى الذي تركه، ومن هنا يأتي الإحباط. البدء بمستويين أقل لشهر، مع القطع القديمة كمكافأة لا كعمل أساسي، يوصل إلى المستوى القديم أسرع."),
  ("p","العادات القديمة تعود مع القطع القديمة، ولهذا يستفيد العائد من مدرّب أسرع مما يستفيد المبتدئ التام: العادات موجودة بالفعل، وبعضها هو سبب التوقف.")]},
"music-lessons-for-adults":{
 "en":[("h2","Choosing an instrument as an adult"),
  ("p","Voice and piano are the two easiest places for an adult to start, for opposite reasons. The voice needs no instrument and no practice space, and the piano shows the student exactly what is happening, which suits adults who like to understand the theory behind what they are doing."),
  ("p","Oud and guitar reward adults who want to accompany songs, and both are quicker to a first recognisable tune than piano. Drums are the one instrument adults most often assume they are too late for and are usually wrong about: coordination is learned, and adult beginners tend to keep time better than children because they count."),
  ("p","The instrument worth choosing is the one the student will actually touch on a Tuesday evening when nobody is watching. That is a better guide than which instrument is easiest."),
  ("h2","What adults worry about, and what is actually true"),
  ("p","The first worry is being judged. Lessons are private, nobody performs, and nobody is asked to sing or play in front of anyone else until they want to."),
  ("p","The second is being too old. There is no age at which a person cannot learn to read music, keep time, or sing in tune. What changes with age is speed of habit formation, not capacity, and adults usually compensate with better concentration and clearer goals."),
  ("p","The third is time. Adult progress comes from frequency rather than length, so twenty minutes four times a week works, and it fits around a job in a way that a two-hour weekly session does not."),
  ("h2","Working around a job and a family"),
  ("p","Lessons run in the evening and at weekends, in Cairo time, and online means no travel on either side. A lesson that requires a commute is the lesson that gets cancelled, which is why online suits working adults more than it suits anyone else."),
  ("p","Practice fits into gaps: ten minutes before work on the technique item, ten minutes after dinner on the piece. The mistake is planning a practice session that needs a free hour, then skipping it for a week and concluding there was no time."),
  ("h2","What progress looks like at adult pace"),
  ("p","In three months, an adult beginner on piano or guitar can usually play a simple piece or song in time, read the notes they have met, and hear when something is wrong. On voice, three months is usually enough to sing in tune more reliably, breathe better, and stop straining on high notes."),
  ("p","The milestones that matter are not exams. They are: playing or singing something all the way through without stopping, hearing a mistake and fixing it without being told, and being willing to be heard. Those are the three that change how someone feels about their own musicianship."),
  ("h2","Returning to music after a long break"),
  ("p","Adults who played as children are the largest group of adult beginners, and they arrive with a mixture of useful reflexes and habits worth losing. The first weeks are spent finding out which is which, and the pace is set by the hands rather than by memory."),
  ("p","Nothing learned as a child is wasted. Reading, pulse and the feel of an instrument all come back, usually faster than the student expects, once the repertoire is set at the right level.")],
 "ar":[("h2","اختيار آلة في سن الرشد"),
  ("p","الصوت والبيانو أسهل بدايتين للكبار لسببين متعاكسين. الصوت لا يحتاج آلة ولا مساحة تدريب، والبيانو يُظهر للطالب ما يحدث بالضبط، وهذا يناسب الكبار الذين يحبون فهم النظرية خلف ما يفعلونه."),
  ("p","العود والجيتار يكافئان من يريد مصاحبة الأغاني، وكلاهما أسرع إلى أول لحن يُعرف من البيانو. والدرامز هي الآلة التي يفترض الكبار أكثر من غيرها أنهم تأخروا عنها، ويخطئون عادةً: التنسيق يُتعلم، والمبتدئ الكبير يحفظ الوقت أفضل من الطفل لأنه يعدّ."),
  ("p","الآلة التي تستحق الاختيار هي التي سيلمسها الطالب فعلاً في مساء ثلاثاء حين لا يراه أحد. وهذا دليل أفضل من أي آلة هي الأسهل."),
  ("h2","ما يقلق الكبار، وما هو صحيح فعلاً"),
  ("p","القلق الأول أن يُحكم عليهم. الدروس خاصة، ولا أحد يؤدي أمام أحد، ولا يُطلب من أحد أن يغني أو يعزف أمام غيره حتى يريد هو."),
  ("p","الثاني أنهم كبار جداً. لا يوجد سن لا يستطيع فيه الإنسان تعلم قراءة الموسيقى أو حفظ الوقت أو الغناء المضبوط. ما يتغير مع السن سرعة تكوين العادة لا القدرة، والكبار يعوضون عادةً بتركيز أفضل وأهداف أوضح."),
  ("p","الثالث الوقت. تقدم الكبار يأتي من التكرار لا من الطول، فعشرون دقيقة أربع مرات أسبوعياً تكفي، وتناسب العمل بطريقة لا تناسبها جلسة ساعتين أسبوعياً."),
  ("h2","التوفيق بين العمل والأسرة"),
  ("p","الدروس تُعطى مساءً وفي نهاية الأسبوع بتوقيت القاهرة، والأونلاين يعني لا تنقلاً من أي طرف. والدرس الذي يحتاج مواصلات هو الذي يُلغى، ولهذا يناسب الأونلاين الموظفين أكثر من أي فئة."),
  ("p","التدريب يدخل في الفراغات: عشر دقائق قبل العمل للبند التقني، وعشر بعد العشاء للقطعة. والخطأ أن يخطط المرء لجلسة تحتاج ساعة فارغة، ثم يتخطاها أسبوعاً ويستنتج أنه لم يكن هناك وقت."),
  ("h2","كيف يبدو التقدم بوتيرة الكبار"),
  ("p","في ثلاثة أشهر يستطيع المبتدئ الكبير على البيانو أو الجيتار عادةً عزف قطعة أو أغنية بسيطة في الوقت، وقراءة النغمات التي تعرفها، وسماع الخطأ حين يحدث. وفي الغناء، ثلاثة أشهر تكفي عادةً للغناء المضبوط بثبات أكبر، وتنفس أفضل، والتوقف عن الشد في النغمات العالية."),
  ("p","المحطات المهمة ليست الامتحانات. هي: أن تغني أو تعزف شيئاً كاملاً دون توقف، وأن تسمع الخطأ وتصححه دون أن يُقال لك، وأن تقبل أن تُسمع. هذه الثلاث هي التي تغيّر إحساس الإنسان بموسيقاه."),
  ("h2","العودة إلى الموسيقى بعد انقطاع طويل"),
  ("p","من عزفوا في الطفولة هم أكبر مجموعة بين الكبار المبتدئين، ويصلون بخليط من ردود الفعل المفيدة وعادات تستحق التخلي عنها. والأسابيع الأولى تُقضى في معرفة أيها أي، والوتيرة تحددها اليدان لا الذاكرة."),
  ("p","لا شيء تعلمته في الطفولة يضيع. القراءة والنبض وإحساس الآلة كلها تعود، وأسرع مما يتوقع الطالب عادةً، حين يوضع الريبرتوار في المستوى الصحيح.")]},
"music-lessons-for-children":{
 "en":[("h2","Starting an instrument: what to look for"),
  ("p","The question worth asking is not which age a child should start, but whether the child can sit with one thing for fifteen minutes and whether the hands are big enough for the instrument. Attention span and hand size predict more than birthdays do."),
  ("p","Piano is the easiest first instrument for most children, because the notes are laid out in front of them and the connection between reading and sound is visible. Guitar and oud need more hand strength and a little more patience with sore fingertips. Drums need coordination and somewhere the noise is welcome."),
  ("p","Voice is different. Children's voices are still developing, so the work is pitch matching, breathing and singing in tune rather than range or volume, and it is the one instrument every child already owns."),
  ("h2","What a lesson looks like for a child"),
  ("p","Short, structured and ending while it is still going well. A lesson built around songs, clapping, copying and a game or two teaches pulse and pitch before notation, and a child who leaves a lesson humming something has had a good lesson."),
  ("p","Notation comes in gradually, usually as a game first: finding a note on the staff, naming it, playing it. Reading is a skill children take to well when it arrives as a small part of something they already enjoy, and badly when it arrives as the whole lesson."),
  ("h2","Practising at home with a child"),
  ("p","Five to ten minutes a day, at the same time of day, is the version that works. A parent sitting nearby for the first months helps more than a parent supervising, because the habit is being built rather than the notes being checked."),
  ("p","The reward for practising should be playing, not a screen or a treat. A child who is paid in stickers for practice learns that practice is the unpleasant part, which is the opposite of what will keep them playing at fifteen."),
  ("h2","Online lessons for children"),
  ("p","They work well when the setup is right: a device at the instrument, a parent within earshot for younger children, and a camera angle that shows the hands. The teacher needs to see the hands and hear the instrument, and a child needs someone nearby to help with the mute button and the connection."),
  ("p","A child on a video call will lose attention faster than an adult, which is why children's lessons are paced with changes of activity and why the teacher watches for the moment attention goes rather than pushing through it."),
  ("h2","When a child wants to stop"),
  ("p","There is a difference between frustration and disinterest. Frustration usually appears at a specific piece or skill and disappears when the work is made easier for a week; disinterest appears everywhere and survives easier work."),
  ("p","The first deserves a change of approach, not a decision to quit. The second is worth listening to. Neither is settled in one bad week, and neither is solved by forcing a child to finish a term they hate."),
  ("p","What is worth protecting is the child's belief that they are musical. A child who stops at eight but still sings is in a better place than a child who continues to fourteen and concludes they were never any good.")],
 "ar":[("h2","البدء بآلة: ما يجب النظر إليه"),
  ("p","السؤال الذي يستحق الطرح ليس في أي سن يبدأ الطفل، بل هل يستطيع الجلوس مع شيء واحد خمس عشرة دقيقة، وهل يداه كبيرتان بما يكفي للآلة. مدى الانتباه وحجم اليد يتوقعان أكثر من تاريخ الميلاد."),
  ("p","البيانو أسهل آلة أولى لمعظم الأطفال، لأن النغمات أمامهم والعلاقة بين القراءة والصوت مرئية. والجيتار والعود يحتاجان قوة يد أكبر وقليلاً من الصبر مع ألم أطراف الأصابع. والدرامز تحتاج تنسيقاً ومكاناً يرحّب بالصوت."),
  ("p","الصوت مختلف. أصوات الأطفال في طور النمو، فالعمل مطابقة النغمة والتنفس والغناء المضبوط لا المدى ولا الحجم، وهو الآلة الوحيدة التي يملكها كل طفل بالفعل."),
  ("h2","كيف يبدو الدرس للطفل"),
  ("p","قصير ومنظم وينتهي والعمل لا يزال جيداً. درس مبني على الأغاني والتصفيق والتقليد ولعبة أو لعبتين يعلّم النبض والنغمة قبل التدوين، والطفل الذي يخرج من الدرس يدندن شيئاً قد أخذ درساً جيداً."),
  ("p","التدوين يأتي تدريجياً، كلعبة أولاً عادةً: إيجاد نغمة على المدرج وتسميتها وعزفها. والقراءة يأخذها الأطفال جيداً حين تصل جزءاً صغيراً من شيء يستمتعون به، وسيئاً حين تصل الدرس كله."),
  ("h2","التدريب في البيت مع طفل"),
  ("p","خمس إلى عشر دقائق يومياً، في الوقت نفسه من اليوم، هي النسخة التي تنجح. جلوس أحد الوالدين قريباً في الشهور الأولى يساعد أكثر من الإشراف، لأن العادة هي التي تُبنى لا النغمات هي التي تُفحص."),
  ("p","مكافأة التدريب يجب أن تكون العزف نفسه، لا شاشة ولا حلوى. الطفل الذي يُكافأ بالملصقات على تدريبه يتعلم أن التدريب هو الجزء غير المحبوب، وهذا عكس ما يبقيه عازفاً في الخامسة عشرة."),
  ("h2","الدروس أونلاين للأطفال"),
  ("p","تنجح حين يكون الإعداد صحيحاً: جهاز عند الآلة، ووالد في مدى السمع للأطفال الأصغر، وزاوية كاميرا تُظهر اليدين. المدرّب يحتاج رؤية اليدين وسماع الآلة، والطفل يحتاج من يساعده في زر الكتم والاتصال."),
  ("p","الطفل في مكالمة فيديو يفقد انتباهه أسرع من الكبير، ولهذا تُبنى دروس الأطفال على تغيير النشاط، ولهذا يراقب المدرّب لحظة ذهاب الانتباه بدل المضي فيها."),
  ("h2","حين يريد الطفل التوقف"),
  ("p","هناك فرق بين الإحباط وعدم الاهتمام. الإحباط يظهر عند قطعة أو مهارة معينة ويزول حين يُسهّل العمل أسبوعاً؛ وعدم الاهتمام يظهر في كل شيء ويبقى بعد التسهيل."),
  ("p","الأول يستحق تغيير الطريقة لا قراراً بالتوقف. والثاني يستحق الإصغاء. ولا يُحسم أي منهما في أسبوع سيئ، ولا يُحل بإجبار طفل على إكمال فصل يكرهه."),
  ("p","ما يستحق الحماية هو إيمان الطفل بأنه موسيقي. طفل يتوقف في الثامنة لكنه ما زال يغني في مكان أفضل من طفل يستمر إلى الرابعة عشرة ويستنتج أنه لم يكن جيداً قط.")]}}
_pw32=_HW2.write
class _Cap32:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write32(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw32(s,t)
    cap=_Cap32(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw32(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s20=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s20 in _DEEP32 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP32[_s20]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write32


exec(open("gen4.py",encoding="utf-8").read())

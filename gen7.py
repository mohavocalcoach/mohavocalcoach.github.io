def _ins_once(out, chunk):
    """Insert a block once. A page can be written twice in one run (a later pass
    re-reads the built page and adds to it), so without this guard the same
    sections get emitted twice on those pages."""
    if not chunk or chunk in out:
        return out
    return out.replace('<p class="cta">', chunk + '<p class="cta">', 1)


# --- Batch 70: Arabic music lessons online, online piano lessons for adults, how to choose a first song to learn ---
P["arabic-music-lessons-online"]=("Arabic Music Lessons Online","دروس موسيقى عربية أونلاين","Arabic music lessons online: maqam, oud and Arabic singing","دروس موسيقى عربية أونلاين: المقام والعود والغناء العربي",
 "Arabic music lessons online: maqam, oud, taqsim, mawwal and Arabic singing with Moha, one-to-one, in Arabic or English, from anywhere.",
 "دروس موسيقى عربية أونلاين: المقام والعود والتقاسيم والموال والغناء العربي مع محمد ناصر، فردية، بالعربية أو الإنجليزية، من أي مكان.",
 ["Arabic music has its own scales, ornaments and rhythms, and they are best learned from someone who plays and sings them. Online lessons bring that teacher to you wherever you live.",
  "Moha teaches the oud, Arabic singing and the maqam system one-to-one online. Lessons cover the main maqamat, how a phrase moves inside one, taqsim and mawwal.",
  "Listening is part of every lesson. You hear a phrase, sing or play it back and learn the small steps between the notes that give each maqam its colour.",
  "Arabic is Moha's native language and his English is at C1 level. Lessons run in Arabic, English or a mix, and the terms are explained in whichever language suits you.",
  "Beginners are welcome, and so are Arab families living abroad who want their children to learn the music of home.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["للموسيقى العربية سلالمها وزخارفها وإيقاعاتها الخاصة، وأفضل تعلمها ممن يعزفها ويغنيها. والدروس أونلاين تجلب ذلك المدرّس إليك أينما تعيش.",
  "يدرّس محمد ناصر العود والغناء العربي ونظام المقام بشكل فردي أونلاين. تغطي الدروس أهم المقامات وكيف تتحرك العبارة داخل المقام والتقاسيم والموال.",
  "الاستماع جزء من كل درس. تسمع عبارة ثم تغنيها أو تعزفها وتتعلم الخطوات الصغيرة بين النغمات التي تمنح كل مقام لونه.",
  "العربية لغة محمد الأم وإنجليزيته بمستوى C1. تجري الدروس بالعربية أو الإنجليزية أو بمزيج منهما، وتُشرح المصطلحات باللغة التي تناسبك.",
  "المبتدئون مرحّب بهم، وكذلك الأسر العربية المقيمة في الخارج التي تريد أن يتعلم أبناؤها موسيقى الوطن.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
P["online-piano-lessons-for-adults"]=("Online Piano Lessons for Adults","دروس بيانو أونلاين للبالغين","Online piano lessons for adults: learn at your own pace","دروس بيانو أونلاين للبالغين: تعلّم بوتيرتك",
 "Online piano lessons for adults: one-to-one lessons for beginners and returners, reading, chords and songs you like, in Arabic or English.",
 "دروس بيانو أونلاين للبالغين: دروس فردية للمبتدئين والعائدين، وقراءة وأجواب وأغانٍ تحبها، بالعربية أو الإنجليزية.",
 ["Adults learn piano differently from children. You know what music you like, you have limited time and you want to see progress. Lessons are built around that.",
  "You choose the music. Moha picks arrangements at your level, whether you want classical pieces, pop songs or accompaniment for your own singing.",
  "Reading and chords are taught side by side. Reading notes helps with pieces, and chords help with songs, and both are introduced slowly with short exercises.",
  "Lessons are one-to-one and online, so there is no travel. A keyboard at home is enough, and a phone or laptop on a stand lets the teacher see your hands.",
  "Beginners and adults returning after years away are both welcome. You can set the pace with the teacher.",
  "Moha has 10 years of teaching experience. Lessons are in Arabic or English. Ask for availability and the current rate when you book."],
 ["يتعلم البالغون البيانو بشكل يختلف عن الأطفال. أنت تعرف الموسيقى التي تحبها ووقتك محدود وتريد أن ترى تقدماً. والدروس مبنية على ذلك.",
  "أنت تختار الموسيقى. يختار محمد توزيعات بمستواك، سواء أردت قطعاً كلاسيكية أو أغاني بوب أو مرافقة لغنائك.",
  "تُدرَّس القراءة والأجواب جنباً إلى جنب. قراءة النوتة تفيد في القطع والأجواب تفيد في الأغاني، وتُقدَّم ببطء بتمارين قصيرة.",
  "الدروس فردية وأونلاين، فلا تنقّل. لوحة مفاتيح في البيت تكفي، وهاتف أو حاسوب على حامل يتيح للمدرّس رؤية يديك.",
  "المبتدئون والبالغون العائدون بعد سنوات كلهم مرحّب بهم. وتحدد الوتيرة مع المدرّس.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. الدروس بالعربية أو الإنجليزية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
ART["how-to-choose-a-first-song-to-learn"]=("How to Choose a First Song to Learn","كيف تختار أول أغنية تتعلمها","How to choose a first song to learn","كيف تختار أول أغنية تتعلمها",
 "How to choose a first song to learn: pick one you love, keep the melody simple, check the key and range, and choose a short song.",
 "كيف تختار أول أغنية تتعلمها: اختر أغنية تحبها، بلحن بسيط، وتحقق من المقام والمدى، واختر أغنية قصيرة.",
 ["Your first song sets the mood for everything after it. A good choice makes you want to practise, and a bad one makes practice feel like work.",
  "Pick a song you love. You will hear it many times while learning, so it has to be one you do not get tired of.",
  "Keep the melody simple. Choose a song with a small range and mostly stepwise notes. Big leaps and fast words are better left for later.",
  "Check the key and your range. Sing along with the recording. If the highest or lowest notes are out of reach, find a version in another key or ask a teacher to help you move it.",
  "Choose a short song with a clear structure. A song with a verse and a chorus that repeat is easier to learn than one that keeps changing.",
  "If you play an instrument, look for simple chords or a slow tempo. Slow songs give you time to find each note.",
  "Ask your teacher. Moha helps beginners pick a first song that fits their voice or instrument, online or in person in Cairo by arrangement."],
 ["أول أغنية تحدد المزاج لكل ما بعدها. الاختيار الجيد يجعلك تريد أن تتدرب، والسيئ يجعل التدريب يبدو عملاً.",
  "اختر أغنية تحبها. ستسمعها مرات كثيرة أثناء التعلم، فلا بد أن تكون أغنية لا تمل منها.",
  "اجعل اللحن بسيطاً. اختر أغنية ذات مدى صغير ونغمات متدرجة في الغالب. القفزات الكبيرة والكلمات السريعة أفضل أن تؤجل.",
  "تحقق من المقام ومداك. غنِّ مع التسجيل. وإن كانت أعلى النغمات أو أخفضها بعيدة المنال فابحث عن نسخة بمقام آخر أو اطلب من مدرّس مساعدتك في نقلها.",
  "اختر أغنية قصيرة ببنية واضحة. الأغنية التي فيها مقطع وكوبليه يتكرران أسهل تعلماً من التي تتغير باستمرار.",
  "إن كنت تعزف آلة فابحث عن أجواب بسيطة أو إيقاع بطيء. الأغاني البطيئة تمنحك وقتاً لإيجاد كل نغمة.",
  "اسأل مدرّسك. ويساعد محمد ناصر المبتدئين في اختيار أول أغنية تناسب صوتهم أو آلتهم، أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-choose-a-first-song-to-learn"]=ART["how-to-choose-a-first-song-to-learn"]
_LB_SLUGS|={"arabic-music-lessons-online","online-piano-lessons-for-adults"}
_REL70={
"arabic-music-lessons-online":('<p>Related: <a href="/arabic-singing-lessons/">Arabic singing lessons</a> · <a href="/online-maqam-lessons/">Online maqam lessons</a> · <a href="/online-oud-lessons/">Online oud lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/arabic-singing-lessons/">دروس غناء عربي</a> · <a href="/ar/online-maqam-lessons/">دروس مقام أونلاين</a> · <a href="/ar/online-oud-lessons/">دروس عود أونلاين</a></p>'),
"online-piano-lessons-for-adults":('<p>Related: <a href="/piano-lessons-for-adults/">Piano lessons for adults</a> · <a href="/online-piano-lessons/">Online piano lessons</a> · <a href="/piano-lessons-for-busy-adults/">Piano lessons for busy adults</a></p>','<p>صفحات ذات صلة: <a href="/ar/piano-lessons-for-adults/">دروس بيانو للبالغين</a> · <a href="/ar/online-piano-lessons/">دروس بيانو أونلاين</a> · <a href="/ar/piano-lessons-for-busy-adults/">دروس بيانو للبالغين المشغولين</a></p>'),
"how-to-choose-a-first-song-to-learn":('<p>Related: <a href="/learning-songs-by-ear/">Learning songs by ear</a> · <a href="/how-to-learn-a-new-song-quickly/">How to learn a new song quickly</a> · <a href="/how-to-practice-singing-every-day/">How to practice singing every day</a></p>','<p>صفحات ذات صلة: <a href="/ar/learning-songs-by-ear/">تعلم الأغاني بالسماع</a> · <a href="/ar/how-to-learn-a-new-song-quickly/">كيف تتعلم أغنية جديدة بسرعة</a> · <a href="/ar/how-to-practice-singing-every-day/">كيف تتدرب على الغناء كل يوم</a></p>')}
_XL70={"online-maqam-lessons":(' · <a href="/arabic-music-lessons-online/">Arabic music lessons online</a>',' · <a href="/ar/arabic-music-lessons-online/">دروس موسيقى عربية أونلاين</a>',"arabic-music-lessons-online/"),
"online-piano-lessons":(' · <a href="/online-piano-lessons-for-adults/">Online piano lessons for adults</a>',' · <a href="/ar/online-piano-lessons-for-adults/">دروس بيانو أونلاين للبالغين</a>',"online-piano-lessons-for-adults/"),
"how-to-learn-a-new-song-quickly":(' · <a href="/how-to-choose-a-first-song-to-learn/">How to choose a first song to learn</a>',' · <a href="/ar/how-to-choose-a-first-song-to-learn/">كيف تختار أول أغنية تتعلمها</a>',"how-to-choose-a-first-song-to-learn/"),
"how-to-practice-singing-every-day":(' · <a href="/how-to-choose-a-first-song-to-learn/">How to choose a first song to learn</a>',' · <a href="/ar/how-to-choose-a-first-song-to-learn/">كيف تختار أول أغنية تتعلمها</a>',"how-to-choose-a-first-song-to-learn/")}
_pw70=_HW2.write
class _Cap70:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write70(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw70(s,t)
    cap=_Cap70(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw70(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s70=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s70 in _REL70 and not _has:
        _en,_ar=_REL70[_s70]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s70 in _XL70 and _has and _XL70[_s70][2] not in out:
        _x=_XL70[_s70][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s70 in ("arabic-music-lessons-online","online-piano-lessons-for-adults"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write70

# --- Depth edit 71: how to sing with a microphone + how to sing in a band ---
_DEEP71={
"how-to-sing-with-a-microphone":{
 "en":[("h2","Practise with the microphone you will use"),
  ("p","Handheld, headset and stand microphones feel different. Practise with the same type, held the same way, so the distance and angle become habit before the performance."),
  ("h2","A short check before you sing"),
  ("p","Say a few words, then sing the loudest and quietest lines of your song. Listen for popping, harshness and any change in volume as you move. Fix the distance first, then ask for changes to the sound."),
  ("h2","Hold it still"),
  ("p","Keep the microphone at the same distance from your mouth while you sing. Moving it up and down makes the volume jump. Move your body, not the microphone."),
  ("h2","Practise at home"),
  ("p","Record yourself on a phone held at a hand's width and listen back. Notice where consonants pop and where the voice gets thin, then adjust the angle and distance. Moha works on microphone technique with singers, online or in person in Cairo by arrangement.")],
 "ar":[("h2","تدرّب بالميكروفون الذي ستستخدمه"),
  ("p","الميكروفون اليدوي وميكروفون الرأس وميكروفون الحامل يختلف الإحساس بكل منها. تدرّب بالنوع نفسه وبالطريقة نفسها حتى تصبح المسافة والزاوية عادة قبل الحفل."),
  ("h2","فحص قصير قبل الغناء"),
  ("p","قل بضع كلمات، ثم غنِّ أعلى سطر وأهدأ سطر في أغنيتك. استمع إلى الفرقعة والحدّة وأي تغيّر في مستوى الصوت عند الحركة. أصلح المسافة أولاً، ثم اطلب تعديلات على الصوت."),
  ("h2","ثبّته في مكانه"),
  ("p","حافظ على المسافة نفسها بين الميكروفون وفمك أثناء الغناء. تحريكه لأعلى وأسفل يجعل مستوى الصوت يقفز. حرّك جسمك لا الميكروفون."),
  ("h2","تدرّب في البيت"),
  ("p","سجّل نفسك بهاتف على مسافة عرض كف واستمع. لاحظ أين تفرقع الحروف وأين يصبح الصوت رفيعاً، ثم عدّل الزاوية والمسافة. ويعمل محمد ناصر على تقنية الميكروفون مع المغنين، أونلاين أو حضورياً في القاهرة بالاتفاق.")]},
"how-to-sing-in-a-band":{
 "en":[("h2","Write down the setlist and keys"),
  ("p","Keep one shared document with the order of songs, the key of each and any changes agreed in rehearsal. When everyone reads from the same page, fewer things go wrong on stage."),
  ("h2","Rehearse the endings and the changes"),
  ("p","Bands often rehearse the start of a song and forget the end. Practise how each song finishes, who gives the cue and how you move from one song to the next."),
  ("h2","Listen as well as sing"),
  ("p","Hear the drums and bass first, since they set the time. If you can follow them, you can sit inside the band instead of on top of it."),
  ("h2","Look after your voice across a set"),
  ("p","Put the hardest song where your voice is warm but not tired, and leave room to rest. Drink water and warm up before you start. Moha works with singers on this, online or in person in Cairo by arrangement.")],
 "ar":[("h2","اكتب قائمة الأغاني والمفاتيح"),
  ("p","احتفظ بمستند واحد مشترك فيه ترتيب الأغاني ومفتاح كل أغنية وأي تغييرات اتُّفق عليها في البروفة. حين يقرأ الجميع من الصفحة نفسها يقلّ الخطأ على المسرح."),
  ("h2","تمرّن على النهايات والانتقالات"),
  ("p","كثيراً ما تتمرن الفرق على بداية الأغنية وتنسى نهايتها. تدرّب على كيفية إنهاء كل أغنية ومن يعطي الإشارة وكيف تنتقلون من أغنية إلى التي تليها."),
  ("h2","استمع كما تغني"),
  ("p","أصغِ إلى الطبول والباص أولاً لأنهما يحددان الإيقاع. إن استطعت متابعتهما فستكون داخل الفرقة لا فوقها."),
  ("h2","اعتنِ بصوتك طوال الفقرة"),
  ("p","ضع الأغنية الأصعب حيث يكون صوتك دافئاً وغير متعب، واترك وقتاً للراحة. اشرب الماء وسخّن صوتك قبل أن تبدأ. ويعمل محمد ناصر مع المغنين على ذلك، أونلاين أو حضورياً في القاهرة بالاتفاق.")]},
}
_pw71=_HW2.write
class _Cap71:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write71(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw71(s,t)
    cap=_Cap71(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw71(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s71=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s71 in _DEEP71 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP71[_s71]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write71

# --- Batch 72: online guitar lessons for adults, online oud lessons for adults, how to prepare for a singing competition ---
P["online-guitar-lessons-for-adults"]=("Online Guitar Lessons for Adults","دروس جيتار أونلاين للبالغين","Online guitar lessons for adults: start or restart at your pace","دروس جيتار أونلاين للبالغين: ابدأ أو عُد بوتيرتك",
 "Online guitar lessons for adults: one-to-one lessons for beginners and returners, chords, rhythm and songs you like, in Arabic or English.",
 "دروس جيتار أونلاين للبالغين: دروس فردية للمبتدئين والعائدين، وأجواب وإيقاع وأغانٍ تحبها، بالعربية أو الإنجليزية.",
 ["Adults often come to the guitar with a clear wish: to play a few songs, accompany their own singing or finally pick it up again. Lessons are built around that wish.",
  "You start with the chords and the strumming patterns that open the most songs, then add new ones as you go. Short exercises keep the fingers moving without long, tiring sessions.",
  "You choose the music. Moha picks versions at your level, whether you like pop, soul or something else.",
  "Lessons are one-to-one and online, so there is no travel. A guitar and a phone or laptop on a stand are enough for the teacher to see your hands.",
  "Beginners and adults returning after years away are both welcome. You set the pace with the teacher.",
  "Moha has 10 years of teaching experience. Lessons are in Arabic or English. Ask for availability and the current rate when you book."],
 ["غالباً يأتي البالغون إلى الجيتار برغبة واضحة: أن يعزفوا بضع أغانٍ أو يرافقوا غناءهم أو يعودوا إليه أخيراً. والدروس مبنية على هذه الرغبة.",
  "تبدأ بالأجواب وأنماط الضرب التي تفتح أكبر عدد من الأغاني، ثم تضيف غيرها تدريجياً. تمارين قصيرة تبقي الأصابع تتحرك دون جلسات طويلة مرهقة.",
  "أنت تختار الموسيقى. يختار محمد ناصر نسخاً بمستواك، سواء أحببت البوب أو السول أو غيرهما.",
  "الدروس فردية وأونلاين، فلا تنقّل. جيتار وهاتف أو حاسوب على حامل يكفيان ليرى المدرّس يديك.",
  "المبتدئون والبالغون العائدون بعد سنوات كلهم مرحّب بهم. وتحدد الوتيرة مع المدرّس.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. الدروس بالعربية أو الإنجليزية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
P["online-oud-lessons-for-adults"]=("Online Oud Lessons for Adults","دروس عود أونلاين للبالغين","Online oud lessons for adults: learn the oud at your pace","دروس عود أونلاين للبالغين: تعلّم العود بوتيرتك",
 "Online oud lessons for adults: one-to-one lessons for beginners and returners, technique, maqam and songs, in Arabic or English.",
 "دروس عود أونلاين للبالغين: دروس فردية للمبتدئين والعائدين، وتقنية ومقام وأغانٍ، بالعربية أو الإنجليزية.",
 ["Many adults want to learn the oud because they love the sound and the music it carries. Lessons start where you are and move at a pace that fits your week.",
  "The first lessons cover how to hold the oud, how to use the pick and how to tune. Then you learn simple maqam scales and short phrases, so you hear and play the music early.",
  "Songs you know come in early. Playing a melody you love keeps practice interesting and shows how the maqam works.",
  "Lessons are one-to-one and online, so there is no travel. An oud and a phone or laptop on a stand are enough for the teacher to see your hands.",
  "Beginners and adults who stopped years ago are both welcome. You set the pace with the teacher.",
  "Moha has 10 years of teaching experience. Lessons are in Arabic or English. Ask for availability and the current rate when you book."],
 ["يريد كثير من البالغين تعلم العود لأنهم يحبون صوته والموسيقى التي يحملها. تبدأ الدروس من حيث أنت وتسير بوتيرة تناسب أسبوعك.",
  "تغطي الدروس الأولى طريقة حمل العود واستخدام الريشة والدوزنة. ثم تتعلم سلالم مقامية بسيطة وعبارات قصيرة، فتسمع الموسيقى وتعزفها مبكراً.",
  "الأغاني التي تعرفها تدخل مبكراً. عزف لحن تحبه يُبقي التدريب ممتعاً ويُظهر كيف يعمل المقام.",
  "الدروس فردية وأونلاين، فلا تنقّل. عود وهاتف أو حاسوب على حامل يكفيان ليرى المدرّس يديك.",
  "المبتدئون والبالغون الذين توقفوا منذ سنوات كلهم مرحّب بهم. وتحدد الوتيرة مع المدرّس.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. الدروس بالعربية أو الإنجليزية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
ART["how-to-prepare-for-a-singing-competition"]=("How to Prepare for a Singing Competition","كيف تستعد لمسابقة غناء","How to prepare for a singing competition","كيف تستعد لمسابقة غناء",
 "How to prepare for a singing competition: choose the right song, know the rules, rehearse the performance, look after your voice and manage nerves.",
 "كيف تستعد لمسابقة غناء: اختر الأغنية المناسبة، واعرف القواعد، وتمرّن على الأداء، واعتنِ بصوتك، وتحكّم في التوتر.",
 ["A competition is a short performance under pressure, so preparation matters as much as talent. A clear plan makes the day calmer.",
  "Read the rules first. Check the time limit, whether you sing with a track or live accompaniment and what the judges look for. Choose your song after that, not before.",
  "Pick a song that shows your voice at its best, not the hardest song you know. A song you can sing well ten times in a row is a better choice than one you can sing well once.",
  "Rehearse the whole performance. Practise walking in, starting, singing the song at the right length and finishing. Record yourself and listen back.",
  "Sing it for people before the day. A family member or friend is enough. It shows you how the song feels when someone is watching.",
  "Look after your voice. Sleep, drink water and avoid pushing it in the days before. Warm up before you go on.",
  "Plan for nerves. Slow breathing before you start and a clear first line help you begin well. Moha works with singers on song choice, performance and voice care, online or in person in Cairo by arrangement."],
 ["المسابقة أداء قصير تحت الضغط، فالتحضير يهمّ بقدر الموهبة. والخطة الواضحة تجعل اليوم أهدأ.",
  "اقرأ القواعد أولاً. تحقق من الوقت المسموح وهل ستغني مع مسار جاهز أو عزف حي وما الذي ينظر إليه الحكّام. ثم اختر أغنيتك بعد ذلك لا قبله.",
  "اختر أغنية تُظهر صوتك في أحسن حالاته لا أصعب أغنية تعرفها. أغنية تستطيع أداءها جيداً عشر مرات متتالية أفضل من أغنية تؤديها جيداً مرة واحدة.",
  "تمرّن على الأداء كاملاً. تدرّب على الدخول والبداية وغناء الأغنية بالمدة المناسبة والنهاية. سجّل نفسك واستمع.",
  "غنِّ أمام الناس قبل اليوم المحدد. يكفي فرد من العائلة أو صديق. يُريك ذلك كيف تبدو الأغنية حين يراقبك أحد.",
  "اعتنِ بصوتك. نم جيداً واشرب الماء وتجنب إجهاده في الأيام السابقة. سخّن صوتك قبل أن تصعد.",
  "خطط للتوتر. التنفس البطيء قبل البدء وسطر أول واضح يساعدانك على بداية جيدة. ويعمل محمد ناصر مع المغنين على اختيار الأغنية والأداء والعناية بالصوت، أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-prepare-for-a-singing-competition"]=ART["how-to-prepare-for-a-singing-competition"]
_LB_SLUGS|={"online-guitar-lessons-for-adults","online-oud-lessons-for-adults"}
def _rl(items):
    en="<p>Related: "+" · ".join('<a href="/%s/">%s</a>'%(s,e) for s,e,a in items)+"</p>"
    ar="<p>صفحات ذات صلة: "+" · ".join('<a href="/ar/%s/">%s</a>'%(s,a) for s,e,a in items)+"</p>"
    return (en,ar)
_REL72={
"online-guitar-lessons-for-adults":_rl([("guitar-lessons-for-adults","Guitar lessons for adults","دروس الجيتار للكبار"),("online-guitar-lessons","Online guitar lessons","دروس جيتار أونلاين"),("guitar-lessons-for-busy-adults","Guitar lessons for busy adults","دروس جيتار للبالغين المشغولين")]),
"online-oud-lessons-for-adults":_rl([("oud-lessons-for-adults","Oud lessons for adults","دروس العود للكبار"),("online-oud-lessons","Online oud lessons","دروس عود أونلاين"),("oud-lessons-for-busy-adults","Oud lessons for busy adults","دروس عود للبالغين المشغولين")]),
"how-to-prepare-for-a-singing-competition":_rl([("how-to-choose-a-song-for-an-audition","How to choose a song for an audition","كيف تختار أغنية للاختبار"),("performance-preparation-for-singers","Performance preparation for singers","التحضير للأداء على المسرح للمغنين"),("how-to-warm-up-your-voice","How to warm up your voice","كيف تسخّن صوتك قبل الغناء")]),
}
_XL72={"online-guitar-lessons":(' · <a href="/online-guitar-lessons-for-adults/">Online guitar lessons for adults</a>',' · <a href="/ar/online-guitar-lessons-for-adults/">دروس جيتار أونلاين للبالغين</a>',"online-guitar-lessons-for-adults/"),
"online-oud-lessons":(' · <a href="/online-oud-lessons-for-adults/">Online oud lessons for adults</a>',' · <a href="/ar/online-oud-lessons-for-adults/">دروس عود أونلاين للبالغين</a>',"online-oud-lessons-for-adults/"),
"how-to-choose-a-song-for-an-audition":(' · <a href="/how-to-prepare-for-a-singing-competition/">How to prepare for a singing competition</a>',' · <a href="/ar/how-to-prepare-for-a-singing-competition/">كيف تستعد لمسابقة غناء</a>',"how-to-prepare-for-a-singing-competition/"),
"performance-preparation-for-singers":(' · <a href="/how-to-prepare-for-a-singing-competition/">How to prepare for a singing competition</a>',' · <a href="/ar/how-to-prepare-for-a-singing-competition/">كيف تستعد لمسابقة غناء</a>',"how-to-prepare-for-a-singing-competition/")}
_pw72=_HW2.write
class _Cap72:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write72(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw72(s,t)
    cap=_Cap72(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw72(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s72=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s72 in _REL72 and not _has:
        _en,_ar=_REL72[_s72]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s72 in _XL72 and _has and _XL72[_s72][2] not in out:
        _x=_XL72[_s72][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s72 in ("online-guitar-lessons-for-adults","online-oud-lessons-for-adults"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write72

# --- Depth edit 73: how to sing in tune + sing louder without strain ---
_DEEP73={
"how-to-sing-in-tune":{
 "en":[("h2","Hear the difference between sharp and flat"),
  ("p","A sharp note is slightly too high and a flat note slightly too low. Play a reference and sing a little above and a little below it on purpose. Hearing the wrong versions makes the right one easier to find."),
  ("h2","Think the note before you sing it"),
  ("p","Many pitch problems start before the first sound. Imagine the note, the vowel and the breath, then sing. A singer who guesses the start usually has to slide into the note."),
  ("h2","Vowels and pitch"),
  ("p","A tight or changing vowel can pull the pitch. Keep the vowel shape the same through the note and let the jaw stay loose."),
  ("h2","Intervals, not only single notes"),
  ("p","Once single notes are steady, practise the step between two notes, then a third, then a fifth. Singing intervals against a drone shows how each note sits against the ground note."),
  ("h2","Be patient with your ear"),
  ("p","The ear and the voice improve together, usually in small steps over weeks. Short daily practice with a reference works better than one long session. If a note keeps going flat or sharp in the same place, a teacher can help find the cause.")],
 "ar":[("h2","اسمع الفرق بين النغمة العالية والمنخفضة"),
  ("p","النغمة العالية أعلى قليلاً من المطلوب والمنخفضة أخفض قليلاً. شغّل نغمة مرجعية وغنِّ فوقها قليلاً وتحتها قليلاً عن قصد. سماع النسخ الخاطئة يجعل الصحيحة أسهل إيجاداً."),
  ("h2","فكّر في النغمة قبل أن تغنيها"),
  ("p","كثير من مشكلات الدرجة الصوتية تبدأ قبل أول صوت. تخيّل النغمة والحرف الصوتي والنفَس، ثم غنِّ. المغني الذي يخمّن البداية يضطر عادة إلى الانزلاق نحو النغمة."),
  ("h2","الحروف الصوتية والدرجة"),
  ("p","الحرف الصوتي المشدود أو المتغير قد يسحب الدرجة. حافظ على شكل الحرف نفسه طوال النغمة واترك الفك مرتخياً."),
  ("h2","المسافات الموسيقية لا النغمات المفردة فقط"),
  ("p","حين تثبت النغمات المفردة تدرّب على الخطوة بين نغمتين ثم الثالثة ثم الخامسة. غناء المسافات مع نغمة ثابتة يُظهر كيف تقف كل نغمة أمام نغمة الأساس."),
  ("h2","اصبر على أذنك"),
  ("p","تتحسن الأذن والصوت معاً، عادة بخطوات صغيرة على مدى أسابيع. التدريب اليومي القصير مع مرجع أفضل من جلسة واحدة طويلة. وإن ظلت نغمة تنخفض أو ترتفع في المكان نفسه فيمكن للمدرّس أن يساعد في إيجاد السبب.")]},
"how-to-sing-with-more-power-without-straining":{
 "en":[("h2","Power is not the same as volume"),
  ("p","A sound can be loud and still thin, or fairly quiet and still full. Aim for a sound that is full and easy first. Volume often follows."),
  ("h2","Vowels carry the sound"),
  ("p","Open vowels such as ah and oh carry more easily than closed ones. If a word feels stuck, check whether the vowel is wide enough and the jaw is loose."),
  ("h2","Do not push on high notes"),
  ("p","On a high note the instinct is to push harder. Try the opposite: stay light, keep the breath moving and let the sound grow over a few repeats."),
  ("h2","Rest is part of training"),
  ("p","Voices build strength like other muscles, with rest in between. Keep sessions short, stop if anything hurts and take a day off after a heavy one."),
  ("h2","Check with a recording"),
  ("p","Record the same phrase at medium and stronger levels and compare. If the stronger one sounds tight or sharp, go back a step. Moha works on this with singers, online or in person in Cairo by arrangement.")],
 "ar":[("h2","القوة ليست مثل مستوى الصوت"),
  ("p","قد يكون الصوت عالياً ورفيعاً، وقد يكون هادئاً وممتلئاً. اطلب صوتاً ممتلئاً وسهلاً أولاً. والعلو غالباً يأتي بعد ذلك."),
  ("h2","الحروف الصوتية تحمل الصوت"),
  ("p","الحروف المفتوحة مثل آ وأو تنتقل بسهولة أكبر من المغلقة. إن بدت كلمة عالقة فتحقق من أن الحرف واسع بما يكفي وأن الفك مرتخٍ."),
  ("h2","لا تدفع في النغمات العالية"),
  ("p","في النغمة العالية يكون الميل إلى الدفع أكثر. جرّب العكس: ابقَ خفيفاً واجعل النفَس يتحرك ودع الصوت ينمو عبر بضع تكرارات."),
  ("h2","الراحة جزء من التدريب"),
  ("p","يكتسب الصوت قوته كما تكتسبها العضلات، مع راحة بين الجلسات. اجعل الجلسات قصيرة وتوقف إن آلمك شيء وخذ يوم راحة بعد جلسة ثقيلة."),
  ("h2","تحقق بتسجيل"),
  ("p","سجّل العبارة نفسها بمستوى متوسط وبمستوى أقوى وقارن. إن بدا الأقوى مشدوداً أو حاداً فارجع خطوة. ويعمل محمد ناصر على ذلك مع المغنين، أونلاين أو حضورياً في القاهرة بالاتفاق.")]},
}
_pw73=_HW2.write
class _Cap73:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write73(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw73(s,t)
    cap=_Cap73(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw73(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s73=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s73 in _DEEP73 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP73[_s73]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write73

# --- Batch 74: online drum lessons for adults, online guitar lessons for teens, how to practice oud at home ---
P["online-drum-lessons-for-adults"]=("Online Drum Lessons for Adults","دروس درامز أونلاين للبالغين","Online drum lessons for adults: learn at your own pace","دروس درامز أونلاين للبالغين: تعلّم بوتيرتك",
 "Online drum lessons for adults: one-to-one lessons for beginners and returners, grooves, rhythm and songs you like, in Arabic or English.",
 "دروس درامز أونلاين للبالغين: دروس فردية للمبتدئين والعائدين، وإيقاعات وقراءة إيقاع وأغانٍ تحبها، بالعربية أو الإنجليزية.",
 ["Adults often start the drums to play along with music they love or to pick it up again after years. Lessons are built around that goal and around the time you have.",
  "You begin with posture, grip and a steady beat, then learn simple grooves and fills. Rhythm reading is introduced slowly, with short exercises you can repeat at home.",
  "You choose the music. Moha picks songs at your level, so practice stays interesting.",
  "Lessons are one-to-one and online, so there is no travel. A practice pad or a drum kit works, and a phone or laptop on a stand lets the teacher see your hands and feet.",
  "Beginners and adults returning after a break are both welcome. You set the pace with the teacher.",
  "Moha has 10 years of teaching experience. Lessons are in Arabic or English. Ask for availability and the current rate when you book."],
 ["يبدأ البالغون الدرامز غالباً ليعزفوا مع موسيقى يحبونها أو ليعودوا إليه بعد سنوات. والدروس مبنية على هذا الهدف وعلى الوقت المتاح لك.",
  "تبدأ بالجلسة والإمساك بالعصا وضربة ثابتة، ثم تتعلم إيقاعات وفواصل بسيطة. تُقدَّم قراءة الإيقاع ببطء مع تمارين قصيرة يمكنك تكرارها في البيت.",
  "أنت تختار الموسيقى. يختار محمد ناصر أغاني بمستواك فيبقى التدريب ممتعاً.",
  "الدروس فردية وأونلاين، فلا تنقّل. تصلح لوحة تدريب أو طقم درامز، وهاتف أو حاسوب على حامل يتيح للمدرّس رؤية يديك وقدميك.",
  "المبتدئون والبالغون العائدون بعد انقطاع كلهم مرحّب بهم. وتحدد الوتيرة مع المدرّس.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. الدروس بالعربية أو الإنجليزية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
P["online-guitar-lessons-for-teens"]=("Online Guitar Lessons for Teens","دروس جيتار أونلاين للمراهقين","Online guitar lessons for teens: play the songs you like","دروس جيتار أونلاين للمراهقين: اعزف الأغاني التي تحبها",
 "Online guitar lessons for teens: one-to-one lessons with chords, rhythm and songs teens like, in Arabic or English, from home.",
 "دروس جيتار أونلاين للمراهقين: دروس فردية مع أجواب وإيقاع وأغانٍ يحبها المراهقون، بالعربية أو الإنجليزية، من البيت.",
 ["Teens learn best when they are playing music they care about. Lessons start with a few chords and a simple strumming pattern so the first songs come quickly.",
  "Moha mixes songs the student picks with exercises for chord changes, rhythm and listening. Theory comes in small pieces, when it helps the song.",
  "Lessons are one-to-one and online, so a teen can learn from home without travel. A guitar and a phone or laptop on a stand are enough.",
  "Short, regular practice works better than one long session. The teacher gives a small task each week so progress is easy to see.",
  "Parents are welcome to sit in or ask for updates. Lessons are in Arabic or English.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["يتعلم المراهقون أفضل حين يعزفون موسيقى تهمهم. تبدأ الدروس ببضعة أجواب ونمط ضرب بسيط لتأتي الأغاني الأولى سريعاً.",
  "يمزج محمد ناصر بين أغانٍ يختارها الطالب وتمارين لتبديل الأجواب والإيقاع والاستماع. وتأتي النظرية قطعاً صغيرة حين تفيد الأغنية.",
  "الدروس فردية وأونلاين، فيتعلم المراهق من البيت دون تنقّل. جيتار وهاتف أو حاسوب على حامل يكفيان.",
  "التدريب القصير المنتظم أفضل من جلسة واحدة طويلة. يعطي المدرّس مهمة صغيرة كل أسبوع ليسهل رؤية التقدم.",
  "يُرحَّب بجلوس أولياء الأمور أو سؤالهم عن المستجدات. الدروس بالعربية أو الإنجليزية.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
ART["how-to-practice-oud-at-home"]=("How to Practice the Oud at Home","كيف تتدرب على العود في البيت","How to practice the oud at home","كيف تتدرب على العود في البيت",
 "How to practice the oud at home: set up a simple space, tune first, keep sessions short, work on the right hand and listen to recordings.",
 "كيف تتدرب على العود في البيت: جهّز مكاناً بسيطاً، وابدأ بالدوزنة، واجعل الجلسات قصيرة، واعمل على اليد اليمنى، واستمع إلى تسجيلات.",
 ["Practising the oud at home works best with a small routine you can repeat. A short session every day is better than a long one once a week.",
  "Set up a simple space. Sit comfortably with the oud resting well, keep the pick and a tuner or reference note nearby, and put the phone out of reach.",
  "Tune first. An out-of-tune oud trains the ear badly. Take a minute to tune before you play.",
  "Start with the right hand. Play an open string slowly with an even pick stroke, then add simple patterns. A steady right hand makes everything else easier.",
  "Work on one short phrase from a maqam. Play it slowly, listen to a recording of it, then play it again from memory.",
  "Keep a record. Note what you worked on and what felt hard, so the next session starts from there.",
  "A teacher can check your posture, pick grip and tuning. Moha teaches the oud online and in person in Cairo by arrangement."],
 ["التدرب على العود في البيت يعمل أفضل بروتين صغير يمكنك تكراره. جلسة قصيرة كل يوم أفضل من جلسة طويلة مرة في الأسبوع.",
  "جهّز مكاناً بسيطاً. اجلس براحة وليكن العود مستقراً، واجعل الريشة وجهاز الدوزنة أو نغمة مرجعية قريبة، وأبعد الهاتف عن متناولك.",
  "ابدأ بالدوزنة. العود غير المضبوط يدرّب الأذن تدريباً سيئاً. خذ دقيقة لتضبطه قبل العزف.",
  "ابدأ باليد اليمنى. اعزف وتراً مفتوحاً ببطء بضربة ريشة متساوية، ثم أضف أنماطاً بسيطة. اليد اليمنى الثابتة تسهّل كل شيء آخر.",
  "اعمل على عبارة قصيرة من مقام. اعزفها ببطء واستمع إلى تسجيل لها ثم اعزفها من الذاكرة.",
  "احتفظ بسجل. دوّن ما عملت عليه وما كان صعباً لتبدأ الجلسة التالية من هناك.",
  "يمكن للمدرّس أن يراجع جلستك وإمساكك للريشة ودوزنتك. ويدرّس محمد ناصر العود أونلاين وحضورياً في القاهرة بالاتفاق."])
P["how-to-practice-oud-at-home"]=ART["how-to-practice-oud-at-home"]
_LB_SLUGS|={"online-drum-lessons-for-adults","online-guitar-lessons-for-teens"}
_REL74={
"online-drum-lessons-for-adults":_rl([("drum-lessons-for-adults","Drum lessons for adults","دروس الدرامز للكبار"),("online-drum-lessons","Online drum lessons","دروس درامز أونلاين"),("drum-lessons-for-busy-adults","Drum lessons for busy adults","دروس درامز للبالغين المشغولين")]),
"online-guitar-lessons-for-teens":_rl([("guitar-lessons-for-teens","Guitar lessons for teens","دروس الجيتار للمراهقين"),("online-guitar-lessons","Online guitar lessons","دروس جيتار أونلاين"),("online-music-lessons-for-teens","Online music lessons for teens","دروس موسيقى أونلاين للمراهقين")]),
"how-to-practice-oud-at-home":_rl([("how-to-tune-an-oud","How to tune an oud","كيف تضبط العود"),("oud-practice-plan-maqam-and-taqsim","Oud practice plan: maqam and taqsim","خطة تدريب العود: المقام والتقسيم"),("oud-for-beginners","Oud for beginners","العود للمبتدئين")]),
}
_XL74={"online-drum-lessons":(' · <a href="/online-drum-lessons-for-adults/">Online drum lessons for adults</a>',' · <a href="/ar/online-drum-lessons-for-adults/">دروس درامز أونلاين للبالغين</a>',"online-drum-lessons-for-adults/"),
"guitar-lessons-for-teens":(' · <a href="/online-guitar-lessons-for-teens/">Online guitar lessons for teens</a>',' · <a href="/ar/online-guitar-lessons-for-teens/">دروس جيتار أونلاين للمراهقين</a>',"online-guitar-lessons-for-teens/"),
"how-to-tune-an-oud":(' · <a href="/how-to-practice-oud-at-home/">How to practice the oud at home</a>',' · <a href="/ar/how-to-practice-oud-at-home/">كيف تتدرب على العود في البيت</a>',"how-to-practice-oud-at-home/"),
"oud-for-beginners":(' · <a href="/how-to-practice-oud-at-home/">How to practice the oud at home</a>',' · <a href="/ar/how-to-practice-oud-at-home/">كيف تتدرب على العود في البيت</a>',"how-to-practice-oud-at-home/")}
_pw74=_HW2.write
class _Cap74:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write74(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw74(s,t)
    cap=_Cap74(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw74(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s74=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s74 in _REL74 and not _has:
        _en,_ar=_REL74[_s74]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s74 in _XL74 and _has and _XL74[_s74][2] not in out:
        _x=_XL74[_s74][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s74 in ("online-drum-lessons-for-adults","online-guitar-lessons-for-teens"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write74

# --- Depth edit 75: how to find your singing style + how to sing harmony ---
_DEEP75={
"how-to-find-your-singing-style":{
 "en":[("h2","Make a short list of songs you love"),
  ("p","Write down ten songs you could listen to on repeat. Look for what they share: the tempo, the mood, the language, the kind of voice. The pattern points toward your taste."),
  ("h2","Sing in more than one language and genre"),
  ("p","Try a song in Arabic, one in English, a ballad and an upbeat song. Your voice may sound different in each, and the contrast shows what feels natural."),
  ("h2","Notice how you shape words"),
  ("p","Style lives in small things: how you start a note, how you end a phrase, where you let a word breathe. Listen for these habits in your own recordings."),
  ("h2","Give it time"),
  ("p","A style is not fixed. It changes as your voice, skills and taste change. Revisit your recordings every few months and notice what has shifted.")],
 "ar":[("h2","اصنع قائمة قصيرة بأغانٍ تحبها"),
  ("p","اكتب عشر أغانٍ يمكنك سماعها مراراً. ابحث عما تشترك فيه: السرعة والمزاج واللغة ونوع الصوت. النمط يشير إلى ذوقك."),
  ("h2","غنِّ بأكثر من لغة ونوع"),
  ("p","جرّب أغنية بالعربية وأخرى بالإنجليزية وأغنية هادئة وأخرى سريعة. قد يبدو صوتك مختلفاً في كل منها، والتباين يُظهر ما هو طبيعي لك."),
  ("h2","لاحظ كيف تشكّل الكلمات"),
  ("p","الأسلوب يسكن التفاصيل الصغيرة: كيف تبدأ النغمة وكيف تنهي العبارة وأين تترك الكلمة تتنفس. استمع إلى هذه العادات في تسجيلاتك."),
  ("h2","امنح الأمر وقتاً"),
  ("p","الأسلوب ليس ثابتاً. يتغير مع تغير صوتك ومهاراتك وذوقك. عُد إلى تسجيلاتك كل بضعة أشهر ولاحظ ما تغيّر.")]},
"how-to-sing-harmony":{
 "en":[("h2","Hear the interval before you sing it"),
  ("p","Play the melody note and the harmony note together on a piano or app, then separately. Hum each one. When you can hear the gap between them, it is easier to place your voice."),
  ("h2","Use a drone or a track"),
  ("p","Hold a single steady note and sing your line against it. Then sing against a recorded melody. The drone shows you how your note sits, and the track trains you to stay on your own line."),
  ("h2","Match vowels and timing"),
  ("p","Harmony blends when both singers use the same vowel shapes and start and end together. Agree on the words and the breaths before you sing."),
  ("h2","Keep the volume balanced"),
  ("p","The harmony line should support the melody, not cover it. Sing slightly softer than the melody at first and adjust by listening."),
  ("h2","Harmony in Arabic music"),
  ("p","Much traditional Arabic music is sung in unison with the instrument rather than in chords, so harmony skills are often built on top of strong listening and pitch. Both help whatever style you sing.")],
 "ar":[("h2","اسمع المسافة قبل أن تغنيها"),
  ("p","شغّل نغمة اللحن ونغمة الهارموني معاً على البيانو أو تطبيق ثم كلاً على حدة. دندن بكل منهما. حين تسمع الفاصل بينهما يسهل وضع صوتك."),
  ("h2","استخدم نغمة ثابتة أو مساراً"),
  ("p","أمسك نغمة واحدة ثابتة وغنِّ سطرك فوقها. ثم غنِّ فوق لحن مسجل. النغمة الثابتة تُريك موضع نغمتك، والمسار يدرّبك على البقاء في سطرك."),
  ("h2","وحّد الحروف الصوتية والتوقيت"),
  ("p","يتمازج الهارموني حين يستخدم المغنيان أشكال الحروف نفسها ويبدآن وينتهيان معاً. اتفقا على الكلمات وأماكن التنفس قبل الغناء."),
  ("h2","وازن بين مستويي الصوت"),
  ("p","سطر الهارموني يدعم اللحن ولا يغطيه. غنِّ بصوت أخفض قليلاً من اللحن في البداية ثم عدّل بالاستماع."),
  ("h2","الهارموني في الموسيقى العربية"),
  ("p","كثير من الموسيقى العربية التقليدية يُغنّى بصوت واحد مع الآلة لا بأجواب، ولذلك تُبنى مهارات الهارموني غالباً على استماع قوي ودرجة صوتية سليمة. وكلاهما يفيد في أي نمط تغنيه.")]},
}
_pw75=_HW2.write
class _Cap75:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write75(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw75(s,t)
    cap=_Cap75(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw75(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s75=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s75 in _DEEP75 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP75[_s75]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write75

# --- Batch 76: online piano lessons for teens, online drum lessons for teens, how to sing in a choir ---
P["online-piano-lessons-for-teens"]=("Online Piano Lessons for Teens","دروس بيانو أونلاين للمراهقين","Online piano lessons for teens: play the music you like","دروس بيانو أونلاين للمراهقين: اعزف الموسيقى التي تحبها",
 "Online piano lessons for teens: one-to-one lessons with reading, chords and songs teens like, in Arabic or English, from home.",
 "دروس بيانو أونلاين للمراهقين: دروس فردية مع قراءة وأجواب وأغانٍ يحبها المراهقون، بالعربية أو الإنجليزية، من البيت.",
 ["Teens often want to play the songs they hear every day. Lessons start with simple versions of music they like, so motivation stays high while the basics are built.",
  "Reading notes and playing chords are taught side by side. Short exercises build finger strength and a steady rhythm without long, tiring sessions.",
  "Lessons are one-to-one and online, so a teen can learn from home without travel. A keyboard or piano and a phone or laptop on a stand are enough for the teacher to see the hands.",
  "A small task each week keeps practice regular and progress easy to see. Students who are also busy with school can set a pace that fits.",
  "Parents are welcome to sit in or ask for updates. Lessons are in Arabic or English.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["يريد المراهقون غالباً عزف الأغاني التي يسمعونها كل يوم. تبدأ الدروس بنسخ بسيطة من موسيقى يحبونها، فتبقى الحماسة عالية بينما تُبنى الأساسيات.",
  "تُدرَّس قراءة النوتة وعزف الأجواب جنباً إلى جنب. تمارين قصيرة تبني قوة الأصابع وإيقاعاً ثابتاً دون جلسات طويلة مرهقة.",
  "الدروس فردية وأونلاين، فيتعلم المراهق من البيت دون تنقّل. تكفي لوحة مفاتيح أو بيانو وهاتف أو حاسوب على حامل ليرى المدرّس اليدين.",
  "مهمة صغيرة كل أسبوع تُبقي التدريب منتظماً وتجعل التقدم سهل الملاحظة. والطلاب المنشغلون بالدراسة يمكنهم اختيار وتيرة تناسبهم.",
  "يُرحَّب بجلوس أولياء الأمور أو سؤالهم عن المستجدات. الدروس بالعربية أو الإنجليزية.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
P["online-drum-lessons-for-teens"]=("Online Drum Lessons for Teens","دروس درامز أونلاين للمراهقين","Online drum lessons for teens: start playing real grooves","دروس درامز أونلاين للمراهقين: ابدأ بإيقاعات حقيقية",
 "Online drum lessons for teens: one-to-one lessons with grooves, rhythm reading and songs teens like, in Arabic or English, from home.",
 "دروس درامز أونلاين للمراهقين: دروس فردية مع إيقاعات وقراءة إيقاع وأغانٍ يحبها المراهقون، بالعربية أو الإنجليزية، من البيت.",
 ["Teens learn the drums fastest when they are playing along with music they like. Lessons start with posture, grip and a steady beat, then move to simple grooves within the first weeks.",
  "Fills, dynamics and basic rhythm reading are added in small steps. Short exercises on a practice pad build control without needing a full kit at home.",
  "Lessons are one-to-one and online, so a teen can learn from home without travel. A pad or a kit and a phone or laptop on a stand let the teacher see the hands and feet.",
  "A small task each week keeps practice regular. Quiet practice on a pad is a good option for homes where noise is a concern.",
  "Parents are welcome to sit in or ask for updates. Lessons are in Arabic or English.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["يتعلم المراهقون الدرامز بأسرع ما يكون حين يعزفون مع موسيقى يحبونها. تبدأ الدروس بالجلسة والإمساك بالعصا وضربة ثابتة، ثم تنتقل إلى إيقاعات بسيطة خلال الأسابيع الأولى.",
  "تُضاف الفواصل والتدرج في القوة وقراءة الإيقاع الأساسية بخطوات صغيرة. تمارين قصيرة على لوحة تدريب تبني التحكم دون الحاجة إلى طقم كامل في البيت.",
  "الدروس فردية وأونلاين، فيتعلم المراهق من البيت دون تنقّل. لوحة أو طقم وهاتف أو حاسوب على حامل يتيح للمدرّس رؤية اليدين والقدمين.",
  "مهمة صغيرة كل أسبوع تُبقي التدريب منتظماً. والتدريب الهادئ على اللوحة خيار جيد للبيوت التي يهمها الضجيج.",
  "يُرحَّب بجلوس أولياء الأمور أو سؤالهم عن المستجدات. الدروس بالعربية أو الإنجليزية.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
ART["how-to-sing-in-a-choir"]=("How to Sing in a Choir","كيف تغني في كورال","How to sing in a choir","كيف تغني في كورال",
 "How to sing in a choir: listen to the people around you, blend your tone, know your part, watch the conductor and look after your voice.",
 "كيف تغني في كورال: استمع إلى من حولك، ومزج صوتك مع الآخرين، واعرف دورك، وراقب قائد الكورال، واعتنِ بصوتك.",
 ["Singing in a choir is different from singing alone. The aim is one sound made by many voices, so listening matters as much as singing.",
  "Listen to the people next to you. If you can hear your own voice standing out, you are probably too loud. Aim to hear the singers around you as clearly as yourself.",
  "Blend your tone. Match the vowel shapes and the volume of the group. A bright or very heavy voice can pull the sound apart even when the notes are right.",
  "Know your part. Learn your line well enough to sing it while others sing something different. Practise it alone, slowly, with a recording of your section if you have one.",
  "Watch the conductor. Breaths, starts, endings and changes in volume are shown with the hands. Look up often and not only at the music.",
  "Look after your voice. Warm up before rehearsal, drink water and rest if your voice feels tired. A long rehearsal is easier on a voice that has not been pushed.",
  "A teacher can help with tone, pitch and reading your part. Moha works with singers online and in person in Cairo by arrangement."],
 ["الغناء في كورال يختلف عن الغناء منفرداً. الهدف صوت واحد تصنعه أصوات كثيرة، فالاستماع يهمّ بقدر الغناء.",
  "استمع إلى من بجانبك. إن سمعت صوتك بارزاً فربما تغني بصوت عالٍ. اجعل هدفك أن تسمع المغنين حولك بوضوح مثلما تسمع نفسك.",
  "مزج صوتك. وحّد أشكال الحروف الصوتية ومستوى الصوت مع المجموعة. الصوت اللامع جداً أو الثقيل جداً قد يفكك الصوت الجماعي حتى لو كانت النغمات صحيحة.",
  "اعرف دورك. تعلّم سطرك جيداً بحيث تغنيه بينما يغني الآخرون شيئاً مختلفاً. تدرب عليه وحدك ببطء، مع تسجيل لمجموعتك إن وُجد.",
  "راقب قائد الكورال. الأنفاس والبدايات والنهايات وتغيرات القوة تُظهرها اليدان. ارفع نظرك كثيراً ولا تنظر إلى النوتة فقط.",
  "اعتنِ بصوتك. سخّن صوتك قبل البروفة واشرب الماء وارتح إن شعرت بالتعب. والبروفة الطويلة أخف على صوت لم يُجهَد.",
  "يمكن للمدرّس أن يساعد في جودة الصوت والدرجة وقراءة دورك. ويعمل محمد ناصر مع المغنين أونلاين وحضورياً في القاهرة بالاتفاق."])
P["how-to-sing-in-a-choir"]=ART["how-to-sing-in-a-choir"]
_LB_SLUGS|={"online-piano-lessons-for-teens","online-drum-lessons-for-teens"}
_REL76={
"online-piano-lessons-for-teens":_rl([("piano-lessons-for-teens","Piano lessons for teens","دروس البيانو للمراهقين"),("online-piano-lessons","Online piano lessons","دروس بيانو أونلاين"),("online-music-lessons-for-teens","Online music lessons for teens","دروس موسيقى أونلاين للمراهقين")]),
"online-drum-lessons-for-teens":_rl([("drum-lessons-for-teens","Drum lessons for teens","دروس الدرامز للمراهقين"),("online-drum-lessons","Online drum lessons","دروس درامز أونلاين"),("online-music-lessons-for-teens","Online music lessons for teens","دروس موسيقى أونلاين للمراهقين")]),
"how-to-sing-in-a-choir":_rl([("how-to-sing-harmony","How to sing harmony","كيف تغني الهارموني"),("how-to-sing-in-tune","How to sing in tune","كيف تغني بدرجة صحيحة"),("how-to-sing-in-a-band","How to sing in a band","كيف تغني مع فرقة")]),
}
_XL76={"piano-lessons-for-teens":(' · <a href="/online-piano-lessons-for-teens/">Online piano lessons for teens</a>',' · <a href="/ar/online-piano-lessons-for-teens/">دروس بيانو أونلاين للمراهقين</a>',"online-piano-lessons-for-teens/"),
"drum-lessons-for-teens":(' · <a href="/online-drum-lessons-for-teens/">Online drum lessons for teens</a>',' · <a href="/ar/online-drum-lessons-for-teens/">دروس درامز أونلاين للمراهقين</a>',"online-drum-lessons-for-teens/"),
"how-to-sing-harmony":(' · <a href="/how-to-sing-in-a-choir/">How to sing in a choir</a>',' · <a href="/ar/how-to-sing-in-a-choir/">كيف تغني في كورال</a>',"how-to-sing-in-a-choir/"),
"how-to-sing-in-a-band":(' · <a href="/how-to-sing-in-a-choir/">How to sing in a choir</a>',' · <a href="/ar/how-to-sing-in-a-choir/">كيف تغني في كورال</a>',"how-to-sing-in-a-choir/")}
_pw76=_HW2.write
class _Cap76:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write76(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw76(s,t)
    cap=_Cap76(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw76(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s76=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s76 in _REL76 and not _has:
        _en,_ar=_REL76[_s76]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s76 in _XL76 and _has and _XL76[_s76][2] not in out:
        _x=_XL76[_s76][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s76 in ("online-piano-lessons-for-teens","online-drum-lessons-for-teens"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write76

# --- Depth edit 77: practise singing quietly at home + protect your voice when you talk all day ---
_DEEP77={
"how-to-practise-singing-quietly-at-home":{
 "en":[("h2","Mouthing and marking"),
  ("p","When you cannot make sound, mouth the words and tap the rhythm. Mark the breaths and the hard spots in your music. This is real practice, and it saves time later."),
  ("h2","Think the sound"),
  ("p","Silent practice works better when you imagine the pitch and the tone clearly. Hear the line in your head, then check it against a recording."),
  ("h2","Use a recording to check"),
  ("p","Sing softly into your phone, then listen back. Quiet singing still shows pitch and timing problems, so you can fix them without raising the volume."),
  ("h2","Find a place to be loud"),
  ("p","Once a week, look for a place where you can sing at full volume, such as a lesson, a rehearsal room or an outdoor spot. Moha teaches online and in person in Cairo by arrangement, and a lesson is a good place to test the quiet work at full strength.")],
 "ar":[("h2","حرّك الشفاه ودوّن"),
  ("p","حين لا تستطيع إصدار الصوت، حرّك شفتيك بالكلمات واضرب الإيقاع بيدك. دوّن أماكن التنفس والمواضع الصعبة في نوتتك. هذا تدريب حقيقي ويوفر الوقت لاحقاً."),
  ("h2","تخيّل الصوت"),
  ("p","التدريب الصامت يعمل أفضل حين تتخيل الدرجة والنبرة بوضوح. اسمع السطر في رأسك ثم قارنه بتسجيل."),
  ("h2","استخدم تسجيلاً للتحقق"),
  ("p","غنِّ بهدوء في هاتفك ثم استمع. الغناء الهادئ يُظهر أيضاً مشكلات الدرجة والتوقيت، فيمكنك إصلاحها دون رفع الصوت."),
  ("h2","ابحث عن مكان لترفع فيه صوتك"),
  ("p","مرة في الأسبوع ابحث عن مكان تستطيع فيه الغناء بكامل القوة، مثل درس أو غرفة بروفة أو مكان في الهواء الطلق. ويدرّس محمد ناصر أونلاين وحضورياً في القاهرة بالاتفاق، والدرس مكان جيد لتجربة التدريب الهادئ بكامل القوة.")]},
"how-to-protect-your-voice-when-you-talk-all-day":{
 "en":[("h2","Plan your day around your voice"),
  ("p","If you know a long talking day is coming, keep the evening before quiet and sleep well. Put the longest or loudest sessions early, when the voice is fresh, and leave recovery time after them."),
  ("h2","Speak at an easy pitch"),
  ("p","Many people raise their pitch when they are tired or nervous. Notice where your voice sits when you are relaxed and come back to it. A slightly lower, steady pitch is easier to keep up for hours."),
  ("h2","Use a microphone when the room is big"),
  ("p","In a large room or a class of many students, a microphone saves your voice. It is easier to speak normally into a microphone than to push your voice to fill the room."),
  ("h2","Pause on purpose"),
  ("p","Short pauses help the audience as well as your voice. Build them into your talk or lesson, and take a sip of water when you do."),
  ("h2","Notice early signs"),
  ("p","A dry or tickly throat, a voice that cracks or a need to clear the throat often are early signs of tiredness. Rest at that point rather than pushing through.")],
 "ar":[("h2","نظّم يومك حول صوتك"),
  ("p","إن كنت تعلم أن يوماً طويلاً من الكلام قادم، فاجعل المساء السابق هادئاً ونم جيداً. ضع أطول الجلسات أو أعلاها صوتاً في الصباح حين يكون الصوت نشيطاً، واترك وقتاً للراحة بعدها."),
  ("h2","تكلم بدرجة مريحة"),
  ("p","كثيرون يرفعون درجة صوتهم حين يتعبون أو يتوترون. لاحظ أين يقع صوتك وأنت مرتاح وعد إليه. درجة أخفض قليلاً وثابتة أسهل في الاستمرار لساعات."),
  ("h2","استخدم ميكروفوناً في القاعات الكبيرة"),
  ("p","في قاعة كبيرة أو صف فيه طلاب كثيرون يحمي الميكروفون صوتك. التكلم بصوت طبيعي في ميكروفون أسهل من دفع صوتك لملء القاعة."),
  ("h2","توقف عن قصد"),
  ("p","الوقفات القصيرة تفيد الجمهور كما تفيد صوتك. ضعها في حديثك أو درسك واشرب رشفة ماء عندها."),
  ("h2","انتبه للعلامات المبكرة"),
  ("p","جفاف الحلق أو الشعور بالدغدغة أو تشقق الصوت أو الحاجة المتكررة إلى التنحنح علامات مبكرة على التعب. ارتح عندها بدل أن تدفع صوتك.")]},
}
_pw77=_HW2.write
class _Cap77:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write77(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw77(s,t)
    cap=_Cap77(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw77(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s77=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s77 in _DEEP77 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP77[_s77]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write77

# --- Batch 78: online oud lessons for teens, online drum lessons for kids, how to deal with stage fright ---
P["online-oud-lessons-for-teens"]=("Online Oud Lessons for Teens","دروس عود أونلاين للمراهقين","Online oud lessons for teens: learn the oud from home","دروس عود أونلاين للمراهقين: تعلّم العود من البيت",
 "Online oud lessons for teens: one-to-one lessons with technique, maqam and songs, in Arabic or English, from home.",
 "دروس عود أونلاين للمراهقين: دروس فردية مع تقنية ومقام وأغانٍ، بالعربية أو الإنجليزية، من البيت.",
 ["The oud is a good instrument for teens who want to play Arabic music, and lessons online make it possible wherever they live.",
  "The first lessons cover how to hold the oud, how to use the pick and how to tune. Then the student learns simple maqam scales and short melodies, so the music starts early.",
  "Songs the teen knows and likes come in early, which keeps practice interesting. Listening and playing back by ear are part of every lesson.",
  "Lessons are one-to-one and online, so there is no travel. An oud and a phone or laptop on a stand are enough for the teacher to see the hands.",
  "A small task each week keeps practice regular. Parents are welcome to sit in or ask for updates. Lessons are in Arabic or English.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["العود آلة مناسبة للمراهقين الذين يريدون عزف الموسيقى العربية، والدروس أونلاين تتيح ذلك أينما عاشوا.",
  "تغطي الدروس الأولى طريقة حمل العود واستخدام الريشة والدوزنة. ثم يتعلم الطالب سلالم مقامية بسيطة وألحاناً قصيرة، فتبدأ الموسيقى مبكراً.",
  "تدخل الأغاني التي يعرفها المراهق ويحبها مبكراً، فيبقى التدريب ممتعاً. والاستماع والعزف بالسماع جزء من كل درس.",
  "الدروس فردية وأونلاين، فلا تنقّل. عود وهاتف أو حاسوب على حامل يكفيان ليرى المدرّس اليدين.",
  "مهمة صغيرة كل أسبوع تُبقي التدريب منتظماً. يُرحَّب بجلوس أولياء الأمور أو سؤالهم عن المستجدات. الدروس بالعربية أو الإنجليزية.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
P["online-drum-lessons-for-kids"]=("Online Drum Lessons for Kids","دروس درامز أونلاين للأطفال","Online drum lessons for kids: rhythm, games and first grooves","دروس درامز أونلاين للأطفال: إيقاع وألعاب وأولى الإيقاعات",
 "Online drum lessons for kids: one-to-one lessons with rhythm games, practice-pad exercises and first grooves, in Arabic or English.",
 "دروس درامز أونلاين للأطفال: دروس فردية مع ألعاب إيقاع وتمارين على لوحة تدريب وأولى الإيقاعات، بالعربية أو الإنجليزية.",
 ["Kids enjoy the drums because they can make music from the first lesson. Lessons start with clapping, counting and simple rhythm games, then move to the sticks.",
  "A practice pad is enough at the beginning, and it is quiet. Short exercises teach a good grip, a steady beat and then the first simple grooves.",
  "Lessons are short and varied so children stay interested. A song the child likes is added early, so playing along feels like a reward.",
  "Lessons are one-to-one and online, so there is no travel. A parent can sit nearby, and a phone or laptop on a stand lets the teacher see the child's hands.",
  "A small task each week keeps practice easy to follow. Lessons are in Arabic or English.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["يستمتع الأطفال بالدرامز لأنهم يصنعون الموسيقى منذ الدرس الأول. تبدأ الدروس بالتصفيق والعدّ وألعاب إيقاع بسيطة ثم تنتقل إلى العصي.",
  "تكفي لوحة تدريب في البداية وهي هادئة. تمارين قصيرة تعلّم الإمساك الصحيح وضربة ثابتة ثم أولى الإيقاعات البسيطة.",
  "الدروس قصيرة ومتنوعة ليبقى الأطفال مهتمين. وتُضاف أغنية يحبها الطفل مبكراً، فيصبح العزف معها مكافأة.",
  "الدروس فردية وأونلاين، فلا تنقّل. يمكن لأحد الوالدين الجلوس قريباً، وهاتف أو حاسوب على حامل يتيح للمدرّس رؤية يدي الطفل.",
  "مهمة صغيرة كل أسبوع تجعل التدريب سهل المتابعة. الدروس بالعربية أو الإنجليزية.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
ART["how-to-deal-with-stage-fright"]=("How to Deal with Stage Fright","كيف تتعامل مع رهبة المسرح","How to deal with stage fright","كيف تتعامل مع رهبة المسرح",
 "How to deal with stage fright: prepare well, breathe slowly, start with a clear first line, perform for small audiences first and keep going after mistakes.",
 "كيف تتعامل مع رهبة المسرح: استعد جيداً، وتنفّس ببطء، وابدأ بسطر أول واضح، وغنِّ أمام جمهور صغير أولاً، وواصل بعد الأخطاء.",
 ["Nerves before a performance are normal. They show that it matters to you. The aim is not to remove them but to work with them.",
  "Prepare well. A song you know deeply is easier to sing under pressure. Rehearse the whole performance, including how you walk in and how you finish.",
  "Breathe slowly. A few slow breaths out before you start settle the body. Long, low breaths work better than quick, high ones.",
  "Know your first line. The start is the hardest moment. Rehearse the first line until it is automatic, and the rest tends to follow.",
  "Perform for small audiences first. Sing for one or two people, then a few more. Each time you sing for someone, the next time feels more normal.",
  "Keep going after a mistake. Most listeners will not notice, and the ones who do care more about how you carry on. Move on to the next phrase.",
  "Moha works with singers on preparation, performance and nerves, online or in person in Cairo by arrangement."],
 ["التوتر قبل الأداء أمر طبيعي. فهو يدل على أن الأمر يهمّك. الهدف ليس إزالته بل العمل معه.",
  "استعد جيداً. الأغنية التي تعرفها بعمق أسهل في الغناء تحت الضغط. تمرّن على الأداء كاملاً، بما فيه الدخول والنهاية.",
  "تنفّس ببطء. بضعة أنفاس بطيئة زفيراً قبل أن تبدأ تهدّئ الجسم. الأنفاس الطويلة المنخفضة أفضل من السريعة العالية.",
  "اعرف سطرك الأول. البداية هي اللحظة الأصعب. تمرّن على السطر الأول حتى يصبح تلقائياً، وغالباً يتبعه الباقي.",
  "غنِّ أمام جمهور صغير أولاً. غنِّ لشخص أو اثنين ثم لعدد أكبر قليلاً. في كل مرة تغني فيها لأحد تبدو المرة التالية أكثر طبيعية.",
  "واصل بعد الخطأ. أغلب المستمعين لن ينتبهوا، ومن ينتبه يهتم بكيفية مواصلتك أكثر. انتقل إلى العبارة التالية.",
  "ويعمل محمد ناصر مع المغنين على التحضير والأداء والتوتر، أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-deal-with-stage-fright"]=ART["how-to-deal-with-stage-fright"]
_LB_SLUGS|={"online-oud-lessons-for-teens","online-drum-lessons-for-kids"}
_REL78={
"online-oud-lessons-for-teens":_rl([("oud-lessons-for-teens","Oud lessons for teens","دروس العود للمراهقين"),("online-oud-lessons","Online oud lessons","دروس عود أونلاين"),("online-music-lessons-for-teens","Online music lessons for teens","دروس موسيقى أونلاين للمراهقين")]),
"online-drum-lessons-for-kids":_rl([("drum-lessons-for-kids","Drum lessons for kids","دروس درامز للأطفال"),("online-drum-lessons","Online drum lessons","دروس درامز أونلاين"),("how-to-practice-drums-at-home","How to practice drums at home","كيف تتدرب على الدرامز في البيت")]),
"how-to-deal-with-stage-fright":_rl([("performance-preparation-for-singers","Performance preparation for singers","التحضير للأداء على المسرح للمغنين"),("how-to-prepare-for-a-singing-competition","How to prepare for a singing competition","كيف تستعد لمسابقة غناء"),("how-to-warm-up-your-voice","How to warm up your voice","كيف تسخّن صوتك قبل الغناء")]),
}
_XL78={"oud-lessons-for-teens":(' · <a href="/online-oud-lessons-for-teens/">Online oud lessons for teens</a>',' · <a href="/ar/online-oud-lessons-for-teens/">دروس عود أونلاين للمراهقين</a>',"online-oud-lessons-for-teens/"),
"drum-lessons-for-kids":(' · <a href="/online-drum-lessons-for-kids/">Online drum lessons for kids</a>',' · <a href="/ar/online-drum-lessons-for-kids/">دروس درامز أونلاين للأطفال</a>',"online-drum-lessons-for-kids/"),
"performance-preparation-for-singers":(' · <a href="/how-to-deal-with-stage-fright/">How to deal with stage fright</a>',' · <a href="/ar/how-to-deal-with-stage-fright/">كيف تتعامل مع رهبة المسرح</a>',"how-to-deal-with-stage-fright/"),
"how-to-prepare-for-a-singing-competition":(' · <a href="/how-to-deal-with-stage-fright/">How to deal with stage fright</a>',' · <a href="/ar/how-to-deal-with-stage-fright/">كيف تتعامل مع رهبة المسرح</a>',"how-to-deal-with-stage-fright/")}
_pw78=_HW2.write
class _Cap78:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write78(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw78(s,t)
    cap=_Cap78(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw78(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s78=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s78 in _REL78 and not _has:
        _en,_ar=_REL78[_s78]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s78 in _XL78 and _has and _XL78[_s78][2] not in out:
        _x=_XL78[_s78][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s78 in ("online-oud-lessons-for-teens","online-drum-lessons-for-kids"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write78

# --- Depth edit 79: learn a new song quickly + sing with a backing track ---
_DEEP79={
"how-to-learn-a-new-song-quickly":{
 "en":[("h2","Understand the words first"),
  ("p","Read the lyrics as you would read a short story. Know what each verse says and how the chorus answers it. Words you understand are much easier to remember."),
  ("h2","Use a lyric sheet and a pencil"),
  ("p","Write the lyrics out, mark the breaths and underline the words that are hard to sing. A marked sheet turns a vague idea of the song into a plan."),
  ("h2","Learn the ending early"),
  ("p","Many singers know the beginning well and fumble the end. Learn the last chorus and the final line in the first session, not at the end of your practice."),
  ("h2","Use short sessions"),
  ("p","Ten focused minutes, two or three times a day, work better than one long hour. Stop when you are tired, since mistakes practised while tired become habits."),
  ("h2","Record and check"),
  ("p","After a few days, record the song and compare it with the original. Note the lines that still need work and start the next session with them.")],
 "ar":[("h2","افهم الكلمات أولاً"),
  ("p","اقرأ الكلمات كما تقرأ قصة قصيرة. اعرف ما يقوله كل مقطع وكيف يجيب عليه اللازمة. الكلمات التي تفهمها أسهل كثيراً في الحفظ."),
  ("h2","استخدم ورقة الكلمات وقلماً"),
  ("p","اكتب الكلمات ودوّن أماكن التنفس وضع خطاً تحت الكلمات الصعبة في الغناء. الورقة المعلَّمة تحوّل فكرة غامضة عن الأغنية إلى خطة."),
  ("h2","تعلّم النهاية مبكراً"),
  ("p","كثير من المغنين يعرفون البداية جيداً ويتعثرون في النهاية. تعلّم اللازمة الأخيرة والسطر الأخير في الجلسة الأولى لا في آخر تدريبك."),
  ("h2","استخدم جلسات قصيرة"),
  ("p","عشر دقائق مركزة، مرتين أو ثلاثاً في اليوم، أفضل من ساعة طويلة واحدة. توقف حين تتعب، فالأخطاء التي تتكرر أثناء التعب تصبح عادات."),
  ("h2","سجّل وتحقق"),
  ("p","بعد بضعة أيام سجّل الأغنية وقارنها بالأصل. دوّن الأسطر التي ما زالت تحتاج عملاً وابدأ بها الجلسة التالية.")]},
"how-to-sing-with-a-backing-track":{
 "en":[("h2","Choose a clean track"),
  ("p","Pick a track with a clear beat and without a lead vocal. A very busy mix makes it harder to hear pitch and timing."),
  ("h2","Use headphones while you learn"),
  ("p","Headphones let you hear the track clearly at a low volume, so you do not push your voice to compete with speakers. At a performance, ask for the same balance in the monitor."),
  ("h2","Mark the cues"),
  ("p","Write the time or the bar where each section begins. If you lose your place during a performance, those marks help you rejoin."),
  ("h2","Plan the start and the end"),
  ("p","Decide how the track starts and how it ends, and agree this with whoever plays it. A clear nod or count avoids a late start and a hanging finish."),
  ("h2","Check the sound before you sing"),
  ("p","Before the performance, run the first and last lines with the actual equipment. It takes a minute and removes most surprises.")],
 "ar":[("h2","اختر مساراً نظيفاً"),
  ("p","اختر مساراً بإيقاع واضح ودون صوت غناء رئيسي. المزيج المزدحم جداً يصعّب سماع الدرجة والتوقيت."),
  ("h2","استخدم سماعات أثناء التعلم"),
  ("p","السماعات تتيح لك سماع المسار بوضوح بصوت منخفض، فلا تدفع صوتك لتنافس السماعات الخارجية. وفي الحفل اطلب التوازن نفسه في مكبر المراقبة."),
  ("h2","دوّن الإشارات"),
  ("p","اكتب الوقت أو الميزان الذي يبدأ عنده كل مقطع. وإن ضاع مكانك أثناء الأداء ساعدتك هذه العلامات على العودة."),
  ("h2","خطط للبداية والنهاية"),
  ("p","قرر كيف يبدأ المسار وكيف ينتهي واتفق على ذلك مع من يشغّله. إيماءة أو عدّ واضح يتجنب بداية متأخرة ونهاية معلّقة."),
  ("h2","اختبر الصوت قبل أن تغني"),
  ("p","قبل الأداء جرّب السطر الأول والأخير بالمعدات الفعلية. يستغرق ذلك دقيقة ويزيل معظم المفاجآت.")]},
}
_pw79=_HW2.write
class _Cap79:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write79(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw79(s,t)
    cap=_Cap79(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw79(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s79=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s79 in _DEEP79 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP79[_s79]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write79

# --- Batch 80: online piano lessons for busy adults, online singing lessons for teens, how to improve your sight-singing ---
P["online-piano-lessons-for-busy-adults"]=("Online Piano Lessons for Busy Adults","دروس بيانو أونلاين للبالغين المشغولين","Online piano lessons for busy adults: progress in short sessions","دروس بيانو أونلاين للبالغين المشغولين: تقدّم بجلسات قصيرة",
 "Online piano lessons for busy adults: one-to-one, flexible lessons and short practice plans that fit a full schedule, in Arabic or English.",
 "دروس بيانو أونلاين للبالغين المشغولين: دروس فردية مرنة وخطط تدريب قصيرة تناسب جدولاً مزدحماً، بالعربية أو الإنجليزية.",
 ["Work, family and travel leave little free time. Piano lessons for busy adults are built around short, regular practice rather than long sessions.",
  "Each lesson ends with a small plan: ten to fifteen minutes a day, with a clear goal for each session. Progress comes from doing a little often.",
  "Lessons are one-to-one and online, so there is no travel time. A keyboard or piano at home and a phone or laptop on a stand are enough.",
  "You choose the music. Moha picks pieces and songs at your level, so the limited time you have goes to music you enjoy.",
  "Lesson times can be arranged around your schedule. Lessons are in Arabic or English.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["العمل والأسرة والسفر لا تترك وقتاً حراً كثيراً. ودروس البيانو للبالغين المشغولين مبنية على تدريب قصير منتظم لا على جلسات طويلة.",
  "ينتهي كل درس بخطة صغيرة: عشر إلى خمس عشرة دقيقة يومياً مع هدف واضح لكل جلسة. التقدم يأتي من القليل المتكرر.",
  "الدروس فردية وأونلاين، فلا وقت للتنقل. تكفي لوحة مفاتيح أو بيانو في البيت وهاتف أو حاسوب على حامل.",
  "أنت تختار الموسيقى. يختار محمد ناصر قطعاً وأغاني بمستواك، فيذهب وقتك المحدود إلى موسيقى تستمتع بها.",
  "يمكن ترتيب مواعيد الدروس بما يناسب جدولك. الدروس بالعربية أو الإنجليزية.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
P["online-singing-lessons-for-teens"]=("Online Singing Lessons for Teens","دروس غناء أونلاين للمراهقين","Online singing lessons for teens: technique, songs and confidence","دروس غناء أونلاين للمراهقين: تقنية وأغانٍ وثقة",
 "Online singing lessons for teens: one-to-one lessons with breathing, pitch, song choice and confidence, in Arabic or English, from home.",
 "دروس غناء أونلاين للمراهقين: دروس فردية مع التنفس والدرجة الصوتية واختيار الأغاني والثقة، بالعربية أو الإنجليزية، من البيت.",
 ["Teens often start singing for fun and want to sound better. Lessons build a safe, steady technique and use songs the student already likes.",
  "Moha covers breathing, warm-ups, pitch and tone in short exercises. Teen voices change, so lessons stay gentle and avoid pushing high or loud.",
  "Song choice matters. The teacher helps pick songs that fit the voice, in Arabic or English, in styles such as pop, soul and musical theatre.",
  "Performing in front of someone can feel hard at first. Lessons build confidence step by step, from singing for the teacher to preparing for a school event.",
  "Lessons are one-to-one and online, so a teen can learn from home. Parents are welcome to sit in or ask for updates.",
  "Moha has 10 years of teaching experience. Ask for availability and the current rate when you book."],
 ["غالباً يبدأ المراهقون الغناء للمتعة ويريدون أن يبدو صوتهم أفضل. تبني الدروس تقنية آمنة وثابتة وتستخدم أغاني يحبها الطالب أصلاً.",
  "يغطي محمد ناصر التنفس والتسخين والدرجة الصوتية والنبرة بتمارين قصيرة. وأصوات المراهقين تتغير، لذا تبقى الدروس لطيفة وتتجنب الدفع للأعلى أو للأقوى.",
  "اختيار الأغنية مهم. يساعد المدرّس في اختيار أغانٍ تناسب الصوت، بالعربية أو الإنجليزية، في أنماط مثل البوب والسول والمسرح الغنائي.",
  "قد يكون الغناء أمام أحد صعباً في البداية. تبني الدروس الثقة خطوة بخطوة، من الغناء للمدرّس إلى التحضير لحدث مدرسي.",
  "الدروس فردية وأونلاين، فيتعلم المراهق من البيت. يُرحَّب بجلوس أولياء الأمور أو سؤالهم عن المستجدات.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز."])
ART["how-to-improve-your-sight-singing"]=("How to Improve Your Sight-Singing","كيف تحسّن الغناء من النوتة","How to improve your sight-singing","كيف تحسّن الغناء من النوتة",
 "How to improve your sight-singing: read the rhythm first, find the key, sing intervals, use a steady pulse and practise a little every day.",
 "كيف تحسّن الغناء من النوتة: اقرأ الإيقاع أولاً، وحدّد المقام، وغنِّ المسافات، واستخدم نبضاً ثابتاً، وتدرّب قليلاً كل يوم.",
 ["Sight-singing means singing a melody from written music the first time you see it. It is a skill, and it improves with short, regular practice.",
  "Read the rhythm first. Clap or tap the rhythm while counting out loud before you sing any notes. Rhythm mistakes are the most common reason a line falls apart.",
  "Find the key and the starting note. Look at the key signature, sing the scale up and down, and find the first note before you begin.",
  "Look for patterns. Notice steps, skips and repeated notes. Scan the line for the largest jump and prepare it before you reach it.",
  "Keep a steady pulse. Do not stop to fix mistakes. If you slip, keep the beat and rejoin on the next strong beat, as you would in a group.",
  "Practise a little every day. Five minutes with a new, easy melody each day is better than one long session. Choose lines slightly below your level so you can keep going.",
  "A teacher can pick material at the right level. Moha teaches sight-singing online and in person in Cairo by arrangement."],
 ["الغناء من النوتة يعني غناء لحن من الموسيقى المكتوبة عند أول رؤية له. إنه مهارة تتحسن بتدريب قصير منتظم.",
  "اقرأ الإيقاع أولاً. صفّق أو اضرب الإيقاع مع العدّ بصوت عالٍ قبل أن تغني أي نغمة. أخطاء الإيقاع هي أكثر سبب لانهيار السطر.",
  "حدّد المقام ونغمة البداية. انظر إلى علامات المقام وغنِّ السلم صعوداً ونزولاً وابحث عن النغمة الأولى قبل أن تبدأ.",
  "ابحث عن الأنماط. لاحظ الخطوات والقفزات والنغمات المكررة. امسح السطر بحثاً عن أكبر قفزة وتهيأ لها قبل أن تصل إليها.",
  "حافظ على نبض ثابت. لا تتوقف لتصحيح الأخطاء. إن أخطأت فحافظ على الإيقاع وعد مع الضربة القوية التالية كما في المجموعة.",
  "تدرّب قليلاً كل يوم. خمس دقائق مع لحن جديد وسهل كل يوم أفضل من جلسة واحدة طويلة. اختر أسطراً أدنى قليلاً من مستواك لتستمر.",
  "يمكن للمدرّس اختيار مادة بالمستوى المناسب. ويدرّس محمد ناصر الغناء من النوتة أونلاين وحضورياً في القاهرة بالاتفاق."])
P["how-to-improve-your-sight-singing"]=ART["how-to-improve-your-sight-singing"]
_LB_SLUGS|={"online-piano-lessons-for-busy-adults","online-singing-lessons-for-teens"}
_REL80={
"online-piano-lessons-for-busy-adults":_rl([("piano-lessons-for-busy-adults","Piano lessons for busy adults","دروس بيانو للبالغين المشغولين"),("online-piano-lessons-for-adults","Online piano lessons for adults","دروس بيانو أونلاين للبالغين"),("online-piano-lessons","Online piano lessons","دروس بيانو أونلاين")]),
"online-singing-lessons-for-teens":_rl([("singing-lessons-for-teens","Singing lessons for teens","دروس غناء للمراهقين"),("online-singing-lessons","Online singing lessons","دروس غناء أونلاين"),("online-music-lessons-for-teens","Online music lessons for teens","دروس موسيقى أونلاين للمراهقين")]),
"how-to-improve-your-sight-singing":_rl([("online-sight-singing-lessons","Online sight-singing lessons","دروس الغناء من النوتة أونلاين"),("how-to-read-music-for-beginners","How to read music for beginners","كيف تقرأ النوتة الموسيقية"),("online-ear-training-lessons","Online ear training lessons","دروس تدريب الأذن أونلاين")]),
}
_XL80={"piano-lessons-for-busy-adults":(' · <a href="/online-piano-lessons-for-busy-adults/">Online piano lessons for busy adults</a>',' · <a href="/ar/online-piano-lessons-for-busy-adults/">دروس بيانو أونلاين للبالغين المشغولين</a>',"online-piano-lessons-for-busy-adults/"),
"singing-lessons-for-teens":(' · <a href="/online-singing-lessons-for-teens/">Online singing lessons for teens</a>',' · <a href="/ar/online-singing-lessons-for-teens/">دروس غناء أونلاين للمراهقين</a>',"online-singing-lessons-for-teens/"),
"online-sight-singing-lessons":(' · <a href="/how-to-improve-your-sight-singing/">How to improve your sight-singing</a>',' · <a href="/ar/how-to-improve-your-sight-singing/">كيف تحسّن الغناء من النوتة</a>',"how-to-improve-your-sight-singing/"),
"how-to-read-music-for-beginners":(' · <a href="/how-to-improve-your-sight-singing/">How to improve your sight-singing</a>',' · <a href="/ar/how-to-improve-your-sight-singing/">كيف تحسّن الغناء من النوتة</a>',"how-to-improve-your-sight-singing/")}
_pw80=_HW2.write
class _Cap80:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write80(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw80(s,t)
    cap=_Cap80(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw80(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s80=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s80 in _REL80 and not _has:
        _en,_ar=_REL80[_s80]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s80 in _XL80 and _has and _XL80[_s80][2] not in out:
        _x=_XL80[_s80][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s80 in ("online-piano-lessons-for-busy-adults","online-singing-lessons-for-teens"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write80

# --- Depth edit 81: stop running out of breath + how to sing in a choir ---
_DEEP81={
"how-to-stop-running-out-of-breath-when-singing":{
 "en":[("h2","Do not hold the breath in"),
  ("p","Some singers take a big breath and then lock it in. Holding adds tension and the air leaves in a rush. Breathe in, then start the sound at once, with a steady, easy flow."),
  ("h2","Choose an easier tempo while you practise"),
  ("p","A song taken too slowly asks for longer lines than your breath can manage yet. Practise at a tempo where each phrase fits one comfortable breath, then slow down as the breath grows."),
  ("h2","Count the length of your phrases"),
  ("p","Time how long you can sing on a hiss or a single note, then compare it with the longest phrase in your song. Knowing the gap tells you where you need an extra breath and where you need practice."),
  ("h2","Keep the sound easy"),
  ("p","Pushing the voice uses air faster. A light, free tone uses less air than a forced one, so a relaxed sound often gives you longer phrases with no extra effort."),
  ("h2","Build the habit slowly"),
  ("p","Breath control improves over weeks, not days. Add a little length each week and stop if you feel dizzy or strained.")],
 "ar":[("h2","لا تحبس النَّفَس"),
  ("p","بعض المغنين يأخذون نفساً كبيراً ثم يحبسونه. الحبس يضيف توتراً ويخرج الهواء مندفعاً. استنشق ثم ابدأ الصوت فوراً بتدفق ثابت وسهل."),
  ("h2","اختر إيقاعاً أسهل أثناء التدرب"),
  ("p","الأغنية البطيئة جداً تطلب جملاً أطول مما يتحمله نَفَسك الآن. تدرب بإيقاع تتسع فيه كل عبارة لنَفَس مريح واحد، ثم أبطئ مع نمو نَفَسك."),
  ("h2","احسب طول عباراتك"),
  ("p","قِس كم تستطيع أن تغني على صوت هسهسة أو نغمة واحدة، ثم قارنه بأطول عبارة في أغنيتك. معرفة الفرق تخبرك أين تحتاج نَفَساً إضافياً وأين تحتاج تدريباً."),
  ("h2","اجعل الصوت سهلاً"),
  ("p","دفع الصوت يستهلك الهواء أسرع. النبرة الخفيفة الحرة تستهلك هواءً أقل من المجهدة، فالصوت المسترخي غالباً يعطيك عبارات أطول دون جهد إضافي."),
  ("h2","ابنِ العادة ببطء"),
  ("p","يتحسن التحكم بالنَّفَس على مدى أسابيع لا أيام. أضف طولاً صغيراً كل أسبوع وتوقف إن شعرت بدوار أو إجهاد.")]},
"how-to-sing-in-a-choir":{
 "en":[("h2","Come to rehearsal prepared"),
  ("p","Listen to your part before the rehearsal and learn the words. The time in the room is then used for blending, not for learning notes."),
  ("h2","Mark your score"),
  ("p","Use a pencil to mark breaths, dynamics and the conductor's changes the moment they are given. A marked score saves the same correction coming up again."),
  ("h2","Sing softer than you think"),
  ("p","In a group, a little less volume often gives a better blend. If you can pick out your own voice in the sound, bring it down a little."),
  ("h2","Count your rests"),
  ("p","Rests are part of the music. Count them, stay ready and come in together with the section."),
  ("h2","Be a good section member"),
  ("p","Arrive on time, stay quiet while the conductor talks to another section and ask your section leader when you are unsure. A choir sounds good when everyone does these small things.")],
 "ar":[("h2","احضر البروفة وأنت مستعد"),
  ("p","استمع إلى دورك قبل البروفة وتعلّم الكلمات. فيُستخدم الوقت في القاعة للتمازج لا لتعلّم النغمات."),
  ("h2","دوّن على نوتتك"),
  ("p","استخدم قلماً لتدوين أماكن التنفس والتدرج في القوة وتعديلات قائد الكورال لحظة إعطائها. النوتة المدوَّنة توفر تكرار التصحيح نفسه."),
  ("h2","غنِّ بصوت أخفض مما تظن"),
  ("p","في المجموعة، صوت أخفض قليلاً يعطي غالباً تمازجاً أفضل. إن استطعت تمييز صوتك وسط الصوت الجماعي فاخفضه قليلاً."),
  ("h2","عُدّ فترات الصمت"),
  ("p","فترات الصمت جزء من الموسيقى. عُدّها وابقَ مستعداً وادخل مع المجموعة معاً."),
  ("h2","كن عضواً جيداً في مجموعتك"),
  ("p","احضر في الموعد واصمت حين يتحدث القائد إلى مجموعة أخرى واسأل قائد مجموعتك حين لا تكون متأكداً. يبدو الكورال جيداً حين يفعل الجميع هذه الأمور الصغيرة.")]},
}
_pw81=_HW2.write
class _Cap81:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write81(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw81(s,t)
    cap=_Cap81(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw81(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s81=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s81 in _DEEP81 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP81[_s81]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write81

# --- Batch 82 (2026-12-05): unique titles for 4 duplicate pairs + HTML site map page (/site-map/) ---
import json as _json82
def _ttl82(slug,en,ar):
    t=list(P[slug]); t[0]=en; t[1]=ar; P[slug]=tuple(t)
_ttl82("vocal-coach","Vocal Coach for Singers: Technique, Repertoire and Voice Care","مدرب صوت للمغنين: التقنية والريبرتوار والعناية بالصوت")
_ttl82("online-piano-lessons","Online Piano Lessons","دروس بيانو أونلاين للكبار والأطفال")
_ttl82("online-oud-lessons","Online Oud Lessons","دروس عود أونلاين: المقام والضبط والريشة")
ART["site-map"]=("Site Map","خريطة الموقع","Site map: every page on one list","خريطة الموقع: كل الصفحات في قائمة واحدة",
 "Site map for Moha Vocal Coach: links to every lesson page and guide, in English.",
 "خريطة موقع Moha Vocal Coach: روابط لكل صفحات الدروس والمقالات.",
 ["This page lists every page on the site so you can find what you need without searching. Pick a lesson page or a guide below."],
 ["هذه الصفحة تجمع كل صفحات الموقع في مكان واحد لتصل إلى ما تحتاجه بلا بحث. اختر صفحة درس أو مقالاً من القائمة."])
P["site-map"]=ART["site-map"]
_SM82=_json82.loads(r'''{"en":[["/","Vocal Coach in Cairo and Online"],["/about/","About Moha"],["/arabic-diction-for-singers/","Arabic Diction for Singers"],["/maqam-basics-for-beginners/","Arabic Maqam Basics for Beginners"],["/arabic-music-lessons-online/","Arabic Music Lessons Online"],["/arabic-singing-lessons/","Arabic Singing Lessons"],["/arabic-vocal-coach/","Arabic Vocal Coach: Maqam and Arabic Singing Style"],["/breathing-techniques-for-singers/","Breathing Techniques for Singers"],["/building-a-weekly-practice-plan-for-music-students/","Building a Weekly Practice Plan"],["/choosing-a-vocal-coach-in-egypt-online/","Choosing a Vocal Coach Online"],["/choosing-songs-that-fit-your-voice/","Choosing Songs That Fit Your Voice"],["/classical-vocal-coach/","Classical Vocal Coach in Cairo and Online"],["/guitar-clean-chord-changes-and-barre-chords/","Clean Chord Changes and Barre Chords on Guitar"],["/contact/","Contact and Booking"],["/drum-lessons-for-adults/","Drum Lessons for Adults"],["/drum-lessons-for-beginners/","Drum Lessons for Beginners"],["/drum-lessons-for-busy-adults/","Drum Lessons for Busy Adults"],["/drum-lessons-for-kids/","Drum Lessons for Kids"],["/drum-lessons-for-teens/","Drum Lessons for Teens"],["/drums-lessons/","Drum Lessons Online"],["/drum-rudiments-and-groove-practice/","Drum Rudiments and Groove Practice"],["/drums-teacher-cairo/","Drum Teacher in Cairo: In-Person and Online Lessons"],["/drums-teacher-egypt/","Drum Teacher in Egypt"],["/ear-training-for-beginners/","Ear Training for Beginners"],["/ear-training-maqam-intervals-for-oud-and-voice/","Ear Training for Maqam Intervals on Oud and Voice"],["/ear-training-for-singers/","Ear Training for Singers: Simple Daily Exercises"],["/faq/","FAQ: Online Music Lessons"],["/blog/","Guides and Articles"],["/guitar-for-beginners/","Guitar for Beginners: Your First Weeks"],["/guitar-for-singers/","Guitar for Singers"],["/guitar-lessons-for-adults/","Guitar Lessons for Adults"],["/guitar-lessons-for-busy-adults/","Guitar Lessons for Busy Adults"],["/guitar-lessons-for-kids/","Guitar Lessons for Kids"],["/guitar-lessons-for-teens/","Guitar Lessons for Teens"],["/guitar-lessons/","Guitar Lessons Online"],["/guitar-teacher-cairo/","Guitar Teacher in Cairo: In-Person and Online Lessons"],["/guitar-teacher-egypt/","Guitar Teacher in Egypt"],["/hijaz-and-nahawand-for-singers-and-oud-players/","Hijaz and Nahawand Practice"],["/how-to-build-a-practice-routine-for-kids/","How to Build a Practice Routine for Kids"],["/how-to-choose-a-first-song-to-learn/","How to Choose a First Song to Learn"],["/how-to-choose-a-music-teacher/","How to Choose a Music Teacher"],["/how-to-choose-a-song-for-an-audition/","How to Choose a Song for an Audition"],["/how-to-choose-an-online-singing-teacher/","How to Choose an Online Singing Teacher"],["/how-to-choose-an-oud-for-beginners/","How to Choose an Oud for Beginners"],["/how-to-count-rhythm/","How to Count Rhythm"],["/how-to-deal-with-stage-fright/","How to Deal with Stage Fright"],["/how-to-find-your-singing-style/","How to Find Your Singing Style"],["/how-to-find-your-vocal-range/","How to Find Your Vocal Range"],["/how-to-improve-your-sight-singing/","How to Improve Your Sight-Singing"],["/how-to-learn-a-new-song-quickly/","How to Learn a New Song Quickly"],["/how-to-memorise-lyrics/","How to Memorise Lyrics: A Method That Sticks"],["/how-to-practice-drums-at-home/","How to Practice Drums at Home"],["/how-to-practice-guitar-for-beginners/","How to Practice Guitar for Beginners"],["/how-to-practice-piano-for-beginners/","How to Practice Piano as a Beginner"],["/how-to-practice-singing-every-day/","How to Practice Singing Every Day"],["/how-to-practice-oud-at-home/","How to Practice the Oud at Home"],["/how-to-practise-singing-quietly-at-home/","How to Practise Singing Quietly at Home"],["/how-to-practise-singing-without-a-teacher/","How to Practise Singing Without a Teacher"],["/how-to-prepare-for-a-singing-competition/","How to Prepare for a Singing Competition"],["/how-to-prepare-for-your-first-singing-lesson/","How to Prepare for Your First Singing Lesson"],["/how-to-protect-your-voice-when-you-talk-all-day/","How to Protect Your Voice When You Talk All Day"],["/how-to-read-a-chord-chart/","How to Read a Chord Chart"],["/how-to-read-music-for-beginners/","How to Read Music: A Beginner&#x27;s Starting Guide"],["/set-up-for-online-music-lessons/","How to Set Up for Online Music Lessons"],["/how-to-sing-a-mawwal/","How to Sing a Mawwal"],["/how-to-sing-harmony/","How to Sing Harmony"],["/how-to-sing-high-notes/","How to Sing High Notes"],["/how-to-sing-in-a-band/","How to Sing in a Band"],["/how-to-sing-in-a-choir/","How to Sing in a Choir"],["/how-to-sing-in-tune/","How to Sing in Tune"],["/how-to-sing-with-a-backing-track/","How to Sing with a Backing Track"],["/how-to-sing-with-a-cold/","How to Sing With a Cold (and When Not To)"],["/how-to-sing-with-a-microphone/","How to Sing With a Microphone"],["/how-to-sing-with-expression/","How to Sing With Expression"],["/how-to-sing-with-more-power-without-straining/","How to Sing with More Power Without Straining"],["/how-to-sound-confident-on-camera/","How to Sound Confident on Camera"],["/how-to-stop-running-out-of-breath-when-singing/","How to Stop Running Out of Breath When Singing"],["/how-to-tune-an-oud/","How to Tune an Oud"],["/how-to-warm-up-your-voice/","How to Warm Up Your Voice Before Singing"],["/international-school-music-teacher/","International School Music Teacher"],["/intervals-and-chord-function-for-intermediate-musicians/","Intervals and Chord Function for Intermediate Musicians"],["/jazz-vocal-coach/","Jazz Vocal Coach in Cairo and Online"],["/kids-piano-lessons-cairo/","Kids Piano Lessons in Cairo and Online"],["/kids-singing-lessons-cairo/","Kids Singing Lessons in Cairo and Online"],["/learn-piano-online-for-beginners/","Learn Piano Online: A Beginner&#x27;s Guide"],["/learning-songs-by-ear/","Learning Songs by Ear: A Method That Works"],["/music-education/","Music Education"],["/music-lessons-for-adults/","Music Lessons for Adults"],["/music-lessons-for-children/","Music Lessons for Children"],["/music-lessons-for-kids-how-to-start/","Music Lessons for Kids: How to Start"],["/music-theory-basics/","Music Theory Basics for Beginners"],["/music-theory-for-busy-adults/","Music Theory for Busy Adults"],["/kids-music-theory-lessons/","Music Theory for Children"],["/music-theory-for-singers/","Music Theory for Singers"],["/music-theory/","Music Theory Lessons"],["/music-theory-teacher-cairo/","Music Theory Teacher in Cairo: In-Person and Online Lessons"],["/music-theory-teacher-egypt/","Music Theory Teacher in Egypt"],["/musical-theatre-vocal-coach/","Musical Theatre Vocal Coach in Cairo and Online"],["/online-drum-lessons-for-adults/","Online Drum Lessons for Adults"],["/online-drum-lessons-for-kids/","Online Drum Lessons for Kids"],["/online-drum-lessons-for-teens/","Online Drum Lessons for Teens"],["/online-drum-lessons/","Online Drum Lessons: Learn Drums at Home"],["/online-ear-training-lessons/","Online Ear Training Lessons: Sing and Hear in Tune"],["/online-guitar-lessons-for-adults/","Online Guitar Lessons for Adults"],["/online-guitar-lessons-for-kids/","Online Guitar Lessons for Kids"],["/online-guitar-lessons-for-teens/","Online Guitar Lessons for Teens"],["/online-guitar-lessons/","Online Guitar Lessons: Learn Guitar at Home"],["/online-maqam-lessons/","Online Maqam Lessons: Learn Arabic Maqam by Ear"],["/online-lessons/","Online Music Lessons"],["/online-music-lessons-for-expats/","Online Music Lessons for Expats"],["/online-music-lessons-for-teens/","Online Music Lessons for Teens"],["/online-music-lessons-australia/","Online Music Lessons in Australia"],["/online-music-lessons-canada/","Online Music Lessons in Canada"],["/online-music-lessons-egypt/","Online Music Lessons in Egypt"],["/online-music-lessons-kuwait/","Online Music Lessons in Kuwait"],["/online-music-lessons-qatar/","Online Music Lessons in Qatar"],["/online-music-lessons-saudi-arabia/","Online Music Lessons in Saudi Arabia"],["/online-music-lessons-uae/","Online Music Lessons in the UAE"],["/online-music-lessons-uk/","Online Music Lessons in the UK"],["/online-music-lessons-usa/","Online Music Lessons in the USA"],["/online-music-lessons-worldwide/","Online Music Lessons Worldwide"],["/online-music-theory-lessons/","Online Music Theory Lessons: Read, Hear and Understand Music"],["/online-oud-lessons/","Online Oud Lessons"],["/online-oud-lessons-for-adults/","Online Oud Lessons for Adults"],["/online-oud-lessons-for-teens/","Online Oud Lessons for Teens"],["/online-piano-lessons/","Online Piano Lessons"],["/online-piano-lessons-for-adults/","Online Piano Lessons for Adults"],["/online-piano-lessons-for-busy-adults/","Online Piano Lessons for Busy Adults"],["/online-piano-lessons-for-kids/","Online Piano Lessons for Kids: First Notes at Home"],["/online-piano-lessons-for-teens/","Online Piano Lessons for Teens"],["/online-sight-singing-lessons/","Online Sight-Singing Lessons"],["/online-singing-lessons/","Online Singing Lessons"],["/online-singing-lessons-for-beginners/","Online Singing Lessons for Beginners"],["/online-singing-lessons-for-kids/","Online Singing Lessons for Kids: Singing at Home by Video"],["/online-singing-lessons-for-teens/","Online Singing Lessons for Teens"],["/online-vocal-coach/","Online Vocal Coach: One-to-One Singing Lessons Worldwide"],["/online-vs-private-singing-lessons/","Online vs In-Person Singing Lessons"],["/oud-for-beginners/","Oud for Beginners: Getting Started"],["/oud-for-singers/","Oud for Singers"],["/oud-lessons-for-adults/","Oud Lessons for Adults"],["/oud-lessons-for-beginners/","Oud Lessons for Beginners"],["/oud-lessons-for-busy-adults/","Oud Lessons for Busy Adults"],["/kids-oud-lessons/","Oud Lessons for Kids in Cairo and Online"],["/oud-lessons-for-teens/","Oud Lessons for Teens"],["/oud-lessons/","Oud Lessons Online"],["/oud-practice-plan-maqam-and-taqsim/","Oud Practice Plan"],["/oud-right-hand-technique-for-intermediate-players/","Oud Right-Hand Technique for Intermediate Players"],["/oud-teacher-cairo/","Oud Teacher in Cairo: In-Person and Online Oud Lessons"],["/oud-teacher-egypt/","Oud Teacher in Egypt: Online Oud Lessons"],["/performance-preparation-for-singers/","Performance Preparation for Singers"],["/piano-for-singers/","Piano for Singers"],["/piano-hand-independence-and-voicing/","Piano Hand Independence and Voicing"],["/piano-lessons-for-adults/","Piano Lessons for Adults: Start or Restart in Cairo and Online"],["/piano-lessons-for-beginners/","Piano Lessons for Beginners"],["/piano-lessons-for-busy-adults/","Piano Lessons for Busy Adults"],["/piano-lessons-for-teens/","Piano Lessons for Teens"],["/piano-lessons/","Piano Lessons Online"],["/piano-teacher-cairo/","Piano Teacher in Cairo: In-Person and Online Lessons"],["/piano-teacher-egypt/","Piano Teacher in Egypt: Online Piano Lessons"],["/pitch-accuracy-exercises-for-singers/","Pitch Accuracy for Singers"],["/pop-singing-technique-for-beginners/","Pop Singing Technique for Beginners"],["/pop-vocal-coach/","Pop Vocal Coach in Cairo and Online"],["/singing-lessons/","Private Singing Lessons"],["/vocal-coaching/","Professional Vocal Coaching Online"],["/voice-training/","Professional Voice Training"],["/rast-and-bayati-for-singers-and-oud-players/","Rast and Bayati Practice"],["/reading-sheet-music-faster-intermediate/","Reading Sheet Music Faster"],["/recording-your-singing-at-home/","Recording Your Singing at Home: A Simple Setup That Sounds Right"],["/rhythm-subdivision-and-metronome-practice/","Rhythm and Metronome Practice"],["/segah-and-kurd-for-singers-and-oud-players/","Segah and Kurd Practice"],["/sight-singing-for-beginners/","Sight-Singing for Beginners"],["/singing-for-weddings-and-events/","Singing for Weddings and Events"],["/singing-lessons-for-adults-who-cannot-sing/","Singing Lessons for Adults Who Think They Cannot Sing"],["/singing-lessons-for-beginners/","Singing Lessons for Beginners: Start from Zero in Cairo and Online"],["/singing-lessons-for-busy-adults/","Singing Lessons for Busy Adults"],["/singing-lessons-for-songwriters/","Singing Lessons for Songwriters"],["/singing-lessons-for-teens/","Singing Lessons for Teens: Technique, Songs and Confidence"],["/singing-lessons-cairo/","Singing Lessons in Cairo: In-Person and Online"],["/singing-teacher-cairo/","Singing Teacher in Cairo: In-Person and Online Lessons"],["/singing-teacher-egypt/","Singing Teacher in Egypt"],["/singing-while-playing-guitar-or-piano/","Singing While Playing Guitar or Piano"],["/mixed-voice-and-register-transitions/","Smoothing Register Transitions in the Singing Voice"],["/soul-vocal-coach/","Soul Vocal Coach in Cairo and Online"],["/stage-fright-and-performance-anxiety-for-singers/","Stage Fright and Performance Anxiety for Singers"],["/testimonials/","Student Feedback"],["/tarab-and-mawwal-singing/","Tarab and Mawwal Singing"],["/teaching-and-credentials/","Teaching and Credentials"],["/vibrato-and-sustained-notes-for-singers/","Vibrato and Sustained Notes for Singers"],["/vocal-coach-for-adults/","Vocal Coach for Adults: Singing Lessons in Cairo and Online"],["/vocal-coach-for-auditions/","Vocal Coach for Auditions in Cairo and Online"],["/vocal-coach-for-professional-singers/","Vocal Coach for Professional Singers"],["/vocal-coach/","Vocal Coach in Cairo and Online"],["/vocal-coach-cairo/","Vocal Coach in Cairo: In-Person and Online Singing Lessons"],["/vocal-coach-egypt/","Vocal Coach in Egypt: Online Singing Lessons"],["/vocal-coach-new-cairo/","Vocal Coach in New Cairo: In-Person and Online Singing Lessons"],["/vocal-coach-for-choir-singers/","Vocal Coaching for Choir Singers"],["/vocal-health-tips-for-singers/","Vocal Health Tips for Singers"],["/vocal-warm-up-routine-for-intermediate-singers/","Vocal Warm-Up Routine"],["/voice-care-for-singers/","Voice Care for Singers: Habits That Protect Your Voice"],["/public-speaking-voice-coach/","Voice Coach for Public Speaking and Presentations"],["/voice-coaching-for-content-creators/","Voice Coaching for Content Creators"],["/voice-coaching-for-podcasters/","Voice Coaching for Podcasters"],["/voice-coaching-for-presenters/","Voice Coaching for Presenters"],["/voice-coaching-for-sales-and-phone-calls/","Voice Coaching for Sales and Phone Calls"],["/voice-coaching-for-teachers/","Voice Coaching for Teachers"],["/voice-over-training/","Voice Training for Voice-Over and TV Presenters"],["/how-to-deal-with-a-cracking-voice-while-singing/","Why Your Voice Cracks When You Sing"]],"ar":[["/ar/","مدرب صوت في القاهرة وأونلاين"],["/ar/testimonials/","آراء الطلاب"],["/ar/faq/","أسئلة شائعة عن دروس الموسيقى أونلاين"],["/ar/maqam-basics-for-beginners/","أساسيات المقامات العربية للمبتدئين"],["/ar/music-theory-basics/","أساسيات النظرية الموسيقية للمبتدئين"],["/ar/choosing-songs-that-fit-your-voice/","اختيار أغنيات تناسب صوتك"],["/ar/choosing-a-vocal-coach-in-egypt-online/","اختيار مدرب صوت أونلاين"],["/ar/piano-hand-independence-and-voicing/","استقلال اليدين وإبراز اللحن في البيانو"],["/ar/piano-for-singers/","البيانو للمغنين"],["/ar/performance-preparation-for-singers/","التحضير للأداء على المسرح للمغنين"],["/ar/rhythm-subdivision-and-metronome-practice/","التدريب على الإيقاع والمترونوم"],["/ar/teaching-and-credentials/","التدريس والمؤهلات"],["/ar/music-education/","التعليم الموسيقي"],["/ar/contact/","التواصل والحجز"],["/ar/guitar-for-beginners/","الجيتار للمبتدئين: أول أسابيعك"],["/ar/stage-fright-and-performance-anxiety-for-singers/","الخوف من المسرح وقلق الأداء للمغنين"],["/ar/voice-care-for-singers/","العناية بالصوت للمغنين: عادات تحمي صوتك"],["/ar/oud-for-beginners/","العود للمبتدئين: كيف تبدأ"],["/ar/oud-for-singers/","العود للمغنين"],["/ar/singing-while-playing-guitar-or-piano/","الغناء أثناء العزف على الجيتار أو البيانو"],["/ar/tarab-and-mawwal-singing/","الغناء بالطرب والموال"],["/ar/singing-for-weddings-and-events/","الغناء في الأعراس والمناسبات"],["/ar/sight-singing-for-beginners/","الغناء من النوتة للمبتدئين"],["/ar/vibrato-and-sustained-notes-for-singers/","الفيبراتو والنغمات الممتدة للمغنين"],["/ar/reading-sheet-music-faster-intermediate/","القراءة من النوتة بسرعة أكبر"],["/ar/intervals-and-chord-function-for-intermediate-musicians/","المسافات الموسيقية ووظيفة الأكوردات للمستوى المتوسط"],["/ar/arabic-diction-for-singers/","النطق العربي للمغنين"],["/ar/kids-music-theory-lessons/","النظريات الموسيقية للأطفال"],["/ar/music-theory-for-singers/","النظرية الموسيقية للمغنين"],["/ar/building-a-weekly-practice-plan-for-music-students/","بناء خطة تدريب أسبوعية"],["/ar/ear-training-maqam-intervals-for-oud-and-voice/","تدريب الأذن على مسافات المقام للعود والصوت"],["/ar/ear-training-for-beginners/","تدريب الأذن للمبتدئين"],["/ar/ear-training-for-singers/","تدريب الأذن للمغنين: تمارين يومية بسيطة"],["/ar/voice-training/","تدريب الصوت الاحترافي"],["/ar/voice-over-training/","تدريب الصوت للتعليق الصوتي ومقدمي البرامج"],["/ar/vocal-coaching/","تدريب صوتي احترافي أونلاين"],["/ar/voice-coaching-for-podcasters/","تدريب صوتي لصنّاع البودكاست"],["/ar/voice-coaching-for-content-creators/","تدريب صوتي لصنّاع المحتوى"],["/ar/voice-coaching-for-sales-and-phone-calls/","تدريب صوتي للمبيعات والمكالمات الهاتفية"],["/ar/voice-coaching-for-teachers/","تدريب صوتي للمدرّسين"],["/ar/voice-coaching-for-presenters/","تدريب صوتي للمذيعين والمقدّمين"],["/ar/vocal-coach-for-choir-singers/","تدريب صوتي لمن يغنّون في الكورال"],["/ar/hijaz-and-nahawand-for-singers-and-oud-players/","تدريب مقامي الحجاز والنهاوند"],["/ar/rast-and-bayati-for-singers-and-oud-players/","تدريب مقامي الرست والبياتي"],["/ar/segah-and-kurd-for-singers-and-oud-players/","تدريب مقامي السيكاه والكرد"],["/ar/recording-your-singing-at-home/","تسجيل غنائك في البيت: إعداد بسيط يبدو صحيحاً"],["/ar/mixed-voice-and-register-transitions/","تسهيل الانتقال بين مناطق الصوت في الغناء"],["/ar/learn-piano-online-for-beginners/","تعلم البيانو أونلاين: دليل للمبتدئين"],["/ar/learning-songs-by-ear/","تعلّم الأغاني بالأذن: طريقة تعمل فعلاً"],["/ar/guitar-clean-chord-changes-and-barre-chords/","تغيير الأكوردات بنظافة والباريه على الجيتار"],["/ar/breathing-techniques-for-singers/","تقنيات التنفس للمغنين"],["/ar/pop-singing-technique-for-beginners/","تقنية الغناء البوب للمبتدئين"],["/ar/oud-right-hand-technique-for-intermediate-players/","تقنية اليد اليمنى في العود للمستوى المتوسط"],["/ar/drum-rudiments-and-groove-practice/","تمارين الرودمنتس والجروف على الدرامز"],["/ar/guitar-for-singers/","جيتار للمغنين"],["/ar/oud-practice-plan-maqam-and-taqsim/","خطة تدريب العود"],["/ar/piano-lessons-for-teens/","دروس البيانو للمراهقين"],["/ar/guitar-lessons-for-adults/","دروس الجيتار للكبار"],["/ar/guitar-lessons-for-teens/","دروس الجيتار للمراهقين"],["/ar/drum-lessons-for-adults/","دروس الدرامز للكبار"],["/ar/drum-lessons-for-teens/","دروس الدرامز للمراهقين"],["/ar/oud-lessons-for-adults/","دروس العود للكبار"],["/ar/oud-lessons-for-teens/","دروس العود للمراهقين"],["/ar/online-vs-private-singing-lessons/","دروس الغناء أونلاين أم حضورياً"],["/ar/arabic-singing-lessons/","دروس الغناء العربي"],["/ar/online-sight-singing-lessons/","دروس الغناء من النوتة أونلاين"],["/ar/music-lessons-for-kids-how-to-start/","دروس الموسيقى للأطفال: كيف تبدأ"],["/ar/piano-lessons/","دروس بيانو أونلاين"],["/ar/online-piano-lessons/","دروس بيانو أونلاين"],["/ar/online-piano-lessons-for-kids/","دروس بيانو أونلاين للأطفال: أولى النغمات في البيت"],["/ar/online-piano-lessons-for-adults/","دروس بيانو أونلاين للبالغين"],["/ar/online-piano-lessons-for-busy-adults/","دروس بيانو أونلاين للبالغين المشغولين"],["/ar/online-piano-lessons-for-teens/","دروس بيانو أونلاين للمراهقين"],["/ar/kids-piano-lessons-cairo/","دروس بيانو للأطفال في القاهرة وأونلاين"],["/ar/piano-lessons-for-busy-adults/","دروس بيانو للبالغين المشغولين"],["/ar/piano-lessons-for-adults/","دروس بيانو للكبار: ابدأ أو عُد في القاهرة وأونلاين"],["/ar/piano-lessons-for-beginners/","دروس بيانو للمبتدئين"],["/ar/online-ear-training-lessons/","دروس تدريب الأذن أونلاين: غنِّ واسمع النغمة"],["/ar/guitar-lessons/","دروس جيتار أونلاين"],["/ar/online-guitar-lessons-for-kids/","دروس جيتار أونلاين للأطفال"],["/ar/online-guitar-lessons-for-adults/","دروس جيتار أونلاين للبالغين"],["/ar/online-guitar-lessons-for-teens/","دروس جيتار أونلاين للمراهقين"],["/ar/online-guitar-lessons/","دروس جيتار أونلاين: تعلّم الجيتار في بيتك"],["/ar/guitar-lessons-for-kids/","دروس جيتار للأطفال"],["/ar/guitar-lessons-for-busy-adults/","دروس جيتار للبالغين المشغولين"],["/ar/drums-lessons/","دروس درامز أونلاين"],["/ar/online-drum-lessons-for-kids/","دروس درامز أونلاين للأطفال"],["/ar/online-drum-lessons-for-adults/","دروس درامز أونلاين للبالغين"],["/ar/online-drum-lessons-for-teens/","دروس درامز أونلاين للمراهقين"],["/ar/online-drum-lessons/","دروس درامز أونلاين: تعلّم الدرامز في بيتك"],["/ar/drum-lessons-for-kids/","دروس درامز للأطفال"],["/ar/drum-lessons-for-busy-adults/","دروس درامز للبالغين المشغولين"],["/ar/drum-lessons-for-beginners/","دروس درامز للمبتدئين"],["/ar/oud-lessons/","دروس عود أونلاين"],["/ar/online-oud-lessons/","دروس عود أونلاين"],["/ar/online-oud-lessons-for-adults/","دروس عود أونلاين للبالغين"],["/ar/online-oud-lessons-for-teens/","دروس عود أونلاين للمراهقين"],["/ar/kids-oud-lessons/","دروس عود للأطفال في القاهرة وأونلاين"],["/ar/oud-lessons-for-busy-adults/","دروس عود للبالغين المشغولين"],["/ar/oud-lessons-for-beginners/","دروس عود للمبتدئين"],["/ar/online-singing-lessons/","دروس غناء أونلاين"],["/ar/online-singing-lessons-for-kids/","دروس غناء أونلاين للأطفال: الغناء من البيت بالفيديو"],["/ar/online-singing-lessons-for-beginners/","دروس غناء أونلاين للمبتدئين"],["/ar/online-singing-lessons-for-teens/","دروس غناء أونلاين للمراهقين"],["/ar/singing-lessons/","دروس غناء خاصة"],["/ar/singing-lessons-cairo/","دروس غناء في القاهرة: حضورية وأونلاين"],["/ar/singing-lessons-for-songwriters/","دروس غناء لكتّاب الأغاني"],["/ar/kids-singing-lessons-cairo/","دروس غناء للأطفال في القاهرة وأونلاين"],["/ar/singing-lessons-for-busy-adults/","دروس غناء للبالغين المشغولين"],["/ar/singing-lessons-for-adults-who-cannot-sing/","دروس غناء للكبار الذين يظنون أنهم لا يستطيعون الغناء"],["/ar/singing-lessons-for-beginners/","دروس غناء للمبتدئين: ابدأ من الصفر في القاهرة وأونلاين"],["/ar/singing-lessons-for-teens/","دروس غناء للمراهقين: تقنية وأغانٍ وثقة"],["/ar/online-maqam-lessons/","دروس مقامات أونلاين: تعلّم المقام العربي بالسمع"],["/ar/online-lessons/","دروس موسيقى أونلاين"],["/ar/online-music-lessons-worldwide/","دروس موسيقى أونلاين حول العالم"],["/ar/online-music-lessons-australia/","دروس موسيقى أونلاين في أستراليا"],["/ar/online-music-lessons-usa/","دروس موسيقى أونلاين في أمريكا"],["/ar/online-music-lessons-uae/","دروس موسيقى أونلاين في الإمارات"],["/ar/online-music-lessons-saudi-arabia/","دروس موسيقى أونلاين في السعودية"],["/ar/online-music-lessons-kuwait/","دروس موسيقى أونلاين في الكويت"],["/ar/online-music-lessons-uk/","دروس موسيقى أونلاين في بريطانيا"],["/ar/online-music-lessons-qatar/","دروس موسيقى أونلاين في قطر"],["/ar/online-music-lessons-canada/","دروس موسيقى أونلاين في كندا"],["/ar/online-music-lessons-egypt/","دروس موسيقى أونلاين في مصر"],["/ar/online-music-lessons-for-teens/","دروس موسيقى أونلاين للمراهقين"],["/ar/online-music-lessons-for-expats/","دروس موسيقى أونلاين للمقيمين في الخارج"],["/ar/arabic-music-lessons-online/","دروس موسيقى عربية أونلاين"],["/ar/music-lessons-for-children/","دروس موسيقى للأطفال"],["/ar/music-lessons-for-adults/","دروس موسيقى للكبار"],["/ar/online-music-theory-lessons/","دروس نظريات موسيقية أونلاين: اقرأ واسمع وافهم الموسيقى"],["/ar/music-theory/","دروس نظرية موسيقية"],["/ar/pitch-accuracy-exercises-for-singers/","دقة النغمة للمغنين"],["/ar/vocal-warm-up-routine-for-intermediate-singers/","روتين تسخين الصوت"],["/ar/about/","عن محمد ناصر"],["/ar/how-to-sound-confident-on-camera/","كيف تبدو واثقاً بصوتك أمام الكاميرا"],["/ar/how-to-build-a-practice-routine-for-kids/","كيف تبني روتين تدريب للأطفال"],["/ar/how-to-practice-piano-for-beginners/","كيف تتدرب على البيانو كمبتدئ"],["/ar/how-to-practice-guitar-for-beginners/","كيف تتدرب على الجيتار للمبتدئين"],["/ar/how-to-practice-drums-at-home/","كيف تتدرب على الدرامز في البيت"],["/ar/how-to-practice-oud-at-home/","كيف تتدرب على العود في البيت"],["/ar/how-to-practise-singing-without-a-teacher/","كيف تتدرب على الغناء بلا مدرّب"],["/ar/how-to-practice-singing-every-day/","كيف تتدرب على الغناء يومياً"],["/ar/how-to-practise-singing-quietly-at-home/","كيف تتدرّب على الغناء بهدوء في البيت"],["/ar/how-to-deal-with-stage-fright/","كيف تتعامل مع رهبة المسرح"],["/ar/how-to-learn-a-new-song-quickly/","كيف تتعلم أغنية جديدة بسرعة"],["/ar/how-to-stop-running-out-of-breath-when-singing/","كيف تتوقف عن نفاد النفَس أثناء الغناء"],["/ar/how-to-find-your-singing-style/","كيف تجد أسلوبك في الغناء"],["/ar/set-up-for-online-music-lessons/","كيف تجهّز مكانك لدروس الموسيقى أونلاين"],["/ar/how-to-improve-your-sight-singing/","كيف تحسّن الغناء من النوتة"],["/ar/how-to-memorise-lyrics/","كيف تحفظ كلمات الأغنية: طريقة تثبت في الذاكرة"],["/ar/how-to-protect-your-voice-when-you-talk-all-day/","كيف تحمي صوتك حين تتكلم طوال اليوم"],["/ar/how-to-choose-a-song-for-an-audition/","كيف تختار أغنية للاختبار"],["/ar/how-to-choose-a-first-song-to-learn/","كيف تختار أول أغنية تتعلمها"],["/ar/how-to-choose-an-oud-for-beginners/","كيف تختار عوداً للمبتدئين"],["/ar/how-to-choose-an-online-singing-teacher/","كيف تختار مدرس غناء أونلاين"],["/ar/how-to-choose-a-music-teacher/","كيف تختار مدرّس موسيقى"],["/ar/how-to-prepare-for-your-first-singing-lesson/","كيف تستعد لأول درس غناء"],["/ar/how-to-prepare-for-a-singing-competition/","كيف تستعد لمسابقة غناء"],["/ar/how-to-warm-up-your-voice/","كيف تسخّن صوتك قبل الغناء"],["/ar/how-to-tune-an-oud/","كيف تضبط العود"],["/ar/how-to-count-rhythm/","كيف تعدّ الإيقاع"],["/ar/how-to-find-your-vocal-range/","كيف تعرف مساحتك الصوتية"],["/ar/how-to-sing-high-notes/","كيف تغني النغمات العالية"],["/ar/how-to-sing-harmony/","كيف تغني الهارموني"],["/ar/how-to-sing-with-a-microphone/","كيف تغني بالميكروفون"],["/ar/how-to-sing-with-expression/","كيف تغني بتعبير"],["/ar/how-to-sing-in-tune/","كيف تغني بدرجة صحيحة"],["/ar/how-to-sing-with-more-power-without-straining/","كيف تغني بقوة أكبر دون شد"],["/ar/how-to-sing-in-a-choir/","كيف تغني في كورال"],["/ar/how-to-sing-in-a-band/","كيف تغني مع فرقة"],["/ar/how-to-sing-with-a-backing-track/","كيف تغني مع موسيقى مرافقة"],["/ar/how-to-sing-a-mawwal/","كيف تغني موالاً"],["/ar/how-to-sing-with-a-cold/","كيف تغني وأنت مصاب بالبرد (ومتى لا تغني)"],["/ar/how-to-read-music-for-beginners/","كيف تقرأ النوتة الموسيقية: دليل البداية للمبتدئين"],["/ar/how-to-read-a-chord-chart/","كيف تقرأ ورقة الكوردات"],["/ar/how-to-deal-with-a-cracking-voice-while-singing/","لماذا ينكسر الصوت أثناء الغناء"],["/ar/online-vocal-coach/","مدرب صوت أونلاين: دروس غناء فردية لكل مكان"],["/ar/pop-vocal-coach/","مدرب صوت بوب في القاهرة وأونلاين"],["/ar/jazz-vocal-coach/","مدرب صوت جاز في القاهرة وأونلاين"],["/ar/soul-vocal-coach/","مدرب صوت سول في القاهرة وأونلاين"],["/ar/arabic-vocal-coach/","مدرب صوت عربي: المقامات والأسلوب الصوتي العربي"],["/ar/vocal-coach-new-cairo/","مدرب صوت في القاهرة الجديدة: دروس غناء حضورية وأونلاين"],["/ar/vocal-coach/","مدرب صوت في القاهرة وأونلاين"],["/ar/vocal-coach-cairo/","مدرب صوت في القاهرة: دروس غناء حضورية وأونلاين"],["/ar/classical-vocal-coach/","مدرب صوت كلاسيكي في القاهرة وأونلاين"],["/ar/vocal-coach-for-auditions/","مدرب صوت لاختبارات الأداء في القاهرة وأونلاين"],["/ar/public-speaking-voice-coach/","مدرب صوت للتحدث أمام الجمهور والعروض التقديمية"],["/ar/vocal-coach-for-adults/","مدرب صوت للكبار: دروس غناء في القاهرة وأونلاين"],["/ar/vocal-coach-for-professional-singers/","مدرب صوت للمغنين المحترفين"],["/ar/musical-theatre-vocal-coach/","مدرب صوت مسرح غنائي في القاهرة وأونلاين"],["/ar/vocal-coach-egypt/","مدرب صوت وغناء في مصر: دروس أونلاين"],["/ar/oud-teacher-egypt/","مدرب عود في مصر: دروس عود أونلاين"],["/ar/piano-teacher-cairo/","مدرس بيانو في القاهرة: دروس حضورية وأونلاين"],["/ar/piano-teacher-egypt/","مدرس بيانو في مصر: دروس بيانو أونلاين"],["/ar/guitar-teacher-cairo/","مدرس جيتار في القاهرة: دروس حضورية وأونلاين"],["/ar/drums-teacher-cairo/","مدرس درامز في القاهرة: دروس حضورية وأونلاين"],["/ar/oud-teacher-cairo/","مدرس عود في القاهرة: دروس عود حضورية وأونلاين"],["/ar/singing-teacher-cairo/","مدرس غناء في القاهرة: دروس حضورية وأونلاين"],["/ar/international-school-music-teacher/","مدرس موسيقى للمدارس الدولية"],["/ar/music-theory-teacher-cairo/","مدرس نظريات موسيقية في القاهرة: دروس حضورية وأونلاين"],["/ar/guitar-teacher-egypt/","مدرّس جيتار في مصر"],["/ar/drums-teacher-egypt/","مدرّس درامز في مصر"],["/ar/singing-teacher-egypt/","مدرّس غناء في مصر"],["/ar/music-theory-teacher-egypt/","مدرّس نظريات موسيقى في مصر"],["/ar/blog/","مقالات وأدلة"],["/ar/vocal-health-tips-for-singers/","نصائح للعناية بصوت المغني"],["/ar/music-theory-for-busy-adults/","نظريات الموسيقى للبالغين المشغولين"]]}''')
_SMLINK82={"index":("/site-map/","Site map"),"about":("/site-map/","Site map"),"contact":("/site-map/","Site map"),"faq":("/site-map/","Site map")}
_pw82=_HW2.write
class _Cap82:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write82(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw82(s,t)
    cap=_Cap82(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw82(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s82=_pth[:-11] if _pth.endswith("/index.html") else ("index" if _pth=="index.html" else "")
    if _s82=="site-map" and '<p class="cta">' in out:
        items=_SM82["ar" if _a else "en"]
        lst="<ul>"+"".join('<li><a href="%s">%s</a></li>'%(p2,t2) for p2,t2 in items if "/site-map/" not in p2)+"</ul>"
        out=_ins_once(out,lst)
    elif _s82 in _SMLINK82 and "/site-map/" not in out and "</main>" in out:
        lk=('<p><a href="/ar/site-map/">خريطة الموقع</a></p>' if _a else '<p><a href="/site-map/">Site map</a></p>')
        out=out.replace("</main>",lk+"</main>",1)
    return s.f.write(out)
_HW2.write=_write82

# --- Batch 83 (2026-12-06): depth edit on /faq/ and /online-vs-private-singing-lessons/, FAQPage schema, opera past tense on FAQ ---
import json as _json83, re as _re83, html as _html83
_FAQ83={"en":[["Do you teach in Arabic and English?", "Yes. Lessons are in Arabic or English, whichever you prefer."], ["Can I start with one lesson?", "Yes. Email mmohanaser@gmail.com and say what you want to work on. You can take one lesson before deciding whether to continue."], ["What do I need for an online lesson?", "A phone, tablet or laptop with a camera, a stable internet connection, wired headphones if you have them, and a quiet room. For piano, a keyboard at home is enough to start. For oud or guitar, use your own instrument."], ["Do you teach children?", "Yes, children as well as adults. A parent is welcome to sit in on the first lesson."], ["Which styles do you teach?", "Pop, jazz, musical theatre and soul for singers, and Arabic singing and maqam for singers and oud players."], ["Can a lesson focus on one goal?", "Yes. Many students come with a specific aim: an audition, a competition, a song they need to perform, or a voice problem they want to solve."], ["How long is a lesson?", "Lessons are booked by the hour."], ["Do you teach music theory?", "Yes. Music theory and ear training are part of lessons where they help, and they can be the main subject if you want."], ["Where are you based?", "In Cairo, Egypt. Lessons are online worldwide, and in-person lessons in Cairo are by arrangement."]],"ar":[["هل تدرّس بالعربية والإنجليزية؟", "نعم. الدروس بالعربية أو الإنجليزية كما تفضّل."], ["هل أستطيع أن أبدأ بدرس واحد؟", "نعم. راسل mmohanaser@gmail.com واذكر ما تريد العمل عليه، ويمكنك أن تأخذ درساً واحداً قبل أن تقرر المتابعة."], ["ماذا أحتاج لدرس أونلاين؟", "هاتف أو جهاز لوحي أو حاسوب بكاميرا، وإنترنت ثابت، وسماعات سلكية إن توفرت، وغرفة هادئة. ولدروس البيانو تكفي لوحة مفاتيح في البيت، ولدروس العود أو الجيتار استخدم آلتك."], ["هل تدرّس الأطفال؟", "نعم، الأطفال والكبار. ويمكن لولي الأمر أن يحضر الدرس الأول."], ["أي الأنماط تدرّس؟", "البوب والجاز والمسرح الموسيقي والسول للمغنين، والغناء العربي والمقامات للمغنين وعازفي العود."], ["هل يمكن أن يتركّز الدرس على هدف واحد؟", "نعم. كثير من الطلاب يأتون بهدف محدد: اختبار أو مسابقة أو أغنية يحتاجون تقديمها، أو مشكلة في الصوت يريدون حلها."], ["كم مدة الدرس؟", "الدروس تُحجز بالساعة."], ["هل تدرّس النظريات الموسيقية؟", "نعم. النظريات والتدريب السمعي جزء من الدروس حين يفيدان، ويمكن أن يكونا المادة الأساسية إن أردت."], ["أين تعمل؟", "في القاهرة، مصر. الدروس أونلاين في أي مكان، والدروس الحضورية في القاهرة بالترتيب."]]}
_DEEP83={"online-vs-private-singing-lessons":{"en":[["What you need at home", "A quiet room, a stable connection and a phone, tablet or laptop with a camera. Wired headphones help you hear your own voice and the teacher's playing without echo. For piano lessons a keyboard at home is enough to start, and for oud or guitar you use your own instrument."], ["How feedback works when the teacher is not in the room", "The teacher hears your voice through the microphone and sees your posture and breathing on the camera. Lessons follow the same shape as a lesson in the room: a warm-up, one technical goal, then a song or piece where you apply it. The teacher stops you at the first thing that needs fixing, shows it, and you repeat it until it holds."], ["When in-person is the better choice", "A teacher in the same room hears the full sound of your voice without a microphone and can see you from every side. If you already have a good teacher near you, in-person lessons are a real advantage. In Cairo, in-person lessons are available by arrangement."], ["Questions to ask before you book", "Ask whether the lesson is one-to-one, which language it is in, how long it lasts, what you need to prepare and how the lessons are booked. Clear answers to these five questions tell you more about a teacher than a long list of claims."]],"ar":[["ما تحتاجه في البيت", "غرفة هادئة وإنترنت ثابت وهاتف أو جهاز لوحي أو حاسوب بكاميرا. والسماعات السلكية تساعدك على سماع صوتك وعزف المدرّب بلا صدى. ولدروس البيانو تكفي لوحة مفاتيح في البيت، ولدروس العود أو الجيتار تستخدم آلتك."], ["كيف تصل الملاحظات وأنت بعيد", "يسمع المدرّب صوتك عبر الميكروفون ويرى وضع جسمك وتنفسك من الكاميرا. ويسير الدرس كما في القاعة: تسخين، ثم هدف تقني واحد، ثم أغنية أو قطعة تطبق عليها. ويوقفك المدرّب عند أول ما يحتاج تصحيحاً، ويوضحه، وتعيده حتى يثبت."], ["متى يكون الحضور أفضل", "المدرّب في القاعة نفسها يسمع الصوت كاملاً بلا ميكروفون ويراك من كل جهة. فإن كان لديك مدرّب جيد قريب منك فالحضور ميزة حقيقية. وفي القاهرة تتوفر الدروس الحضورية بالترتيب."], ["أسئلة تسألها قبل الحجز", "اسأل: هل الدرس فردي؟ وبأي لغة؟ وكم مدته؟ وماذا تحتاج أن تجهّز؟ وكيف تُحجز الدروس؟ الإجابات الواضحة عن هذه الأسئلة الخمسة تخبرك عن المدرّب أكثر من قائمة طويلة من الادعاءات."]]}}
_pw83=_HW2.write
class _Cap83:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write83(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw83(s,t)
    cap=_Cap83(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw83(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s83=_pth[:-11] if _pth.endswith("/index.html") else ("index" if _pth=="index.html" else "")
    _lang="ar" if _a else "en"
    if _s83=="faq":
        _nd="".join("<details><summary>%s</summary><p>%s</p></details>"%(_html83.escape(q),_html83.escape(a)) for q,a in _FAQ83[_lang])
        _i=out.rfind("</details>")
        if _i!=-1: out=out[:_i+10]+_nd+out[_i+10:]
        if _a: out=out.replace("والعمل كمدرب صوت أوبرالي","وقد عمل كمدرب صوت أوبرالي")
        else: out=out.replace("and working as an opera voice coach","and has worked as an opera voice coach")
        _items=_re83.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>",out,_re83.S)
        _faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":_html83.unescape(q),"acceptedAnswer":{"@type":"Answer","text":_html83.unescape(_re83.sub("<[^>]+>","",a))}} for q,a in _items]}
        out=out.replace("</head>",'<script type="application/ld+json">'+_json83.dumps(_faq,ensure_ascii=False)+'</script></head>',1)
    elif "<h1>Online vs in-person singing lessons" in out or "<h1>\u062f\u0631\u0648\u0633 \u0627\u0644\u063a\u0646\u0627\u0621 \u0623\u0648\u0646\u0644\u0627\u064a\u0646" in out:
        _d83=_DEEP83["online-vs-private-singing-lessons"]["ar" if "\u062f\u0631\u0648\u0633 \u0627\u0644\u063a\u0646\u0627\u0621 \u0623\u0648\u0646\u0644\u0627\u064a\u0646" in out else "en"]
        _parts="".join("<h2>%s</h2><p>%s</p>"%(tag,txt) for tag,txt in _d83)
        _j=out.find("<h2>",out.find("<main"))
        if _j!=-1: out=out[:_j]+_parts+out[_j:]
        else: out=out.replace("</main>",_parts+"</main>",1)
    return s.f.write(out)
_HW2.write=_write83

# --- Batch 84 (2026-12-06): depth sections for two thin guides (applied by the gen.py post-pass) ---
_POST84={
 "how-to-deal-with-stage-fright/index.html":{"secs":[["Why the body reacts before you sing", "Adrenaline raises your heart rate and makes your breathing shallower before you walk on. Your hands may shake and your mouth may go dry. That is a physical response to being watched, not a sign that your voice has gone. Knowing it is normal makes it easier to work with instead of fighting it."], ["A routine for the ten minutes before you go on", "Find a quiet corner. Breathe out slowly a few times, longer out than in. Hum gently to feel your voice working without pushing it. Then sing only the first line of your piece, once, slowly. Leave the rest for the stage."], ["What to do if the nerves hit mid-song", "Keep the tempo. Nerves usually show up as rushing, so let the pulse you started carry you. Breathe where you marked your breaths in practice. Look at one calm face rather than the whole room. Finish the phrase before you judge how it went."], ["Practise performing, not only the song", "Sing the piece in front of one person. Record yourself once and listen back. Do a full run-through without stopping, mistakes included. Each of these makes the real performance feel more familiar."]]},
 "ar/how-to-deal-with-stage-fright/index.html":{"secs":[["لماذا يتفاعل الجسم قبل الغناء", "الأدرينالين يرفع ضربات القلب ويجعل التنفس أقصر قبل أن تصعد. وقد ترتجف يداك ويجف فمك. هذا رد فعل جسدي على وجود من ينظر إليك، وليس دليلاً على أن صوتك ضاع. ومعرفة أنه أمر طبيعي تجعله أسهل في التعامل بدل مقاومته."], ["روتين العشر دقائق قبل الصعود", "ابحث عن مكان هادئ. أخرج النفس ببطء عدة مرات، والإخراج أطول من الشهيق. دندن بهدوء لتشعر بصوتك يعمل بلا دفع. ثم غنِّ السطر الأول من قطعتك مرة واحدة ببطء، واترك الباقي للمسرح."], ["ماذا تفعل إن جاء التوتر في منتصف الأغنية", "حافظ على السرعة. التوتر يظهر عادة في الاستعجال، فدع النبض الذي بدأت به يحملك. تنفس في الأماكن التي حددتها في التمرين. انظر إلى وجه هادئ واحد بدل القاعة كلها. وأكمل الجملة قبل أن تحكم على أدائك."], ["تدرّب على الأداء لا على الأغنية فقط", "غنِّ القطعة أمام شخص واحد. وسجّل نفسك مرة واسمع التسجيل. وأدِّ القطعة كاملة بلا توقف، بأخطائها. كل واحدة من هذه تجعل الأداء الحقيقي مألوفاً أكثر."]]},
 "how-to-improve-your-sight-singing/index.html":{"secs":[["Find the tonic first", "Before you read a line, hum the key and sing the scale up and down once. Then find the first note from the tonic rather than guessing it. Most sight-reading mistakes start before the first bar, not inside it."], ["Read by interval, not by letter", "You do not need the name of every note. Name the distance from the note before it: the same note, a step up, a third, a fifth. Stepwise lines are the easiest to read and they are most of what beginners meet."], ["Keep the rhythm moving", "Tap the pulse with your hand and read the rhythm on one comfortable note before adding pitch. Then sing the melody on a neutral syllable. Words come last, when the shape of the line is already in your ear."], ["Five minutes a day beats one long session", "Take one short, simple melody a day and read it slowly. Stop at the first wrong note, work out the interval you missed, then continue. Daily short reading builds the reflex faster than a long weekly session."]]},
 "ar/how-to-improve-your-sight-singing/index.html":{"secs":[["ابحث عن القرار أولاً", "قبل أن تقرأ سطراً، دندن المقام وغنِّ السلم صعوداً ونزولاً مرة. ثم ابحث عن النغمة الأولى من القرار بدل تخمينها. معظم أخطاء القراءة تبدأ قبل المازورة الأولى لا داخلها."], ["اقرأ بالمسافات لا بأسماء النغمات", "لا تحتاج اسم كل نغمة. سمِّ المسافة من النغمة السابقة: نفس النغمة، أو درجة لأعلى، أو ثالثة، أو خامسة. السطور المتدرجة أسهل ما يُقرأ وهي معظم ما يقابله المبتدئ."], ["حافظ على استمرار الإيقاع", "اطرق النبض بيدك واقرأ الإيقاع على نغمة واحدة مريحة قبل إضافة الدرجات. ثم غنِّ اللحن على مقطع محايد. والكلمات تأتي أخيراً حين يكون شكل السطر في أذنك."], ["خمس دقائق يومياً أفضل من جلسة طويلة", "خذ لحناً قصيراً بسيطاً كل يوم واقرأه ببطء. توقف عند أول نغمة خاطئة، واعرف المسافة التي أخطأت فيها، ثم أكمل. القراءة القصيرة اليومية تبني الحاسة أسرع من جلسة أسبوعية طويلة."]]},
}

# --- Batch 84: post-pass applied at interpreter exit (gen.py is at the editor size limit) ---
import atexit as _atexit84
def _post84():
    _jobs={}
    for _p,_l in (("online-vs-private-singing-lessons/index.html","en"),("ar/online-vs-private-singing-lessons/index.html","ar")):
        _jobs[_p]=_DEEP83["online-vs-private-singing-lessons"][_l]
    for _p,_d in _POST84.items(): _jobs[_p]=_d["secs"]
    for _p,_secs in _jobs.items():
        try:
            _b=open(_p,encoding="utf-8").read()
            if _secs[0][0] in _b: continue
            _parts="".join("<h2>%s</h2><p>%s</p>"%(_a,_c) for _a,_c in _secs)
            _i=_b.find("<h2>",_b.find("<main"))
            _b=(_b[:_i]+_parts+_b[_i:]) if _i!=-1 else _b.replace("</main>",_parts+"</main>",1)
            open(_p,"w",encoding="utf-8").write(_b)
        except Exception: pass
    print("post84 ok")
_atexit84.register(_post84)

# --- Batch 85 (2026-12-06): online guitar for beginners, online singing for adults, how to record your singing at home ---
P["online-guitar-lessons-for-beginners"]=('Online Guitar Lessons for Beginners', 'دروس جيتار أونلاين للمبتدئين', 'Online guitar lessons for beginners: first chords, clean changes, strumming and simple songs', 'دروس جيتار أونلاين للمبتدئين: أول الكوردات وتغييرها بنظافة والضرب وأغانٍ بسيطة', 'Online guitar lessons for beginners: one-to-one lessons on first chords, clean changes, strumming and real songs, in Arabic or English, from home.', 'دروس جيتار أونلاين للمبتدئين: دروس فردية في أول الكوردات وتغييرها بنظافة والضرب وأغانٍ حقيقية، بالعربية أو الإنجليزية من البيت.', ['Beginners usually want to play a song as soon as possible. Lessons start with the few chords that song needs, then build the rest around them.', 'You learn to hold the guitar, place your fingers without buzzing, and change chords cleanly. Those three things make the first month much easier.', 'Strumming comes early. A simple pattern on two chords already sounds like music, and it keeps practice interesting.', 'You need a guitar that stays in tune and a quiet room. A phone or laptop with a camera is enough for the lesson.', 'Lessons are one-to-one and online, in Arabic or English, and can follow the songs and styles you like.', 'Moha has 10 years of teaching experience. Ask for availability and the current rate when you book.'], ['غالباً يريد المبتدئ أن يعزف أغنية بأسرع ما يمكن. تبدأ الدروس بالكوردات القليلة التي تحتاجها تلك الأغنية ثم يُبنى الباقي حولها.', 'تتعلم كيف تحمل الجيتار وتضع أصابعك بلا طنين وتغيّر الكوردات بنظافة. هذه الثلاثة تجعل الشهر الأول أسهل بكثير.', 'الضرب يأتي مبكراً. نمط بسيط على كوردين يبدو موسيقى بالفعل، ويجعل التدريب ممتعاً.', 'تحتاج جيتاراً يبقى مضبوطاً وغرفة هادئة. ويكفي هاتف أو حاسوب بكاميرا للدرس.', 'الدروس فردية وأونلاين، بالعربية أو الإنجليزية، ويمكن أن تتبع الأغاني والأنماط التي تحبها.', 'لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
P["online-singing-lessons-for-adults"]=('Online Singing Lessons for Adults', 'دروس غناء أونلاين للبالغين', 'Online singing lessons for adults: breathing, pitch and repertoire for grown-up voices', 'دروس غناء أونلاين للبالغين: التنفس والدرجة والريبرتوار لأصوات الكبار', 'Online singing lessons for adults: one-to-one work on breathing, pitch, tone and songs that suit your voice, in Arabic or English.', 'دروس غناء أونلاين للبالغين: عمل فردي على التنفس والدرجة والنبرة وأغانٍ تناسب صوتك، بالعربية أو الإنجليزية.', ['Adults often come back to singing after years away, or start for the first time. Lessons are built for an adult voice, without treating you like a child.', 'Breathing and support come first: how to take a quiet breath and how to use it without pushing the throat.', 'Pitch and tone follow. Short exercises train the ear and the voice together, and you hear the change in your own recordings.', 'The repertoire is yours: pop, jazz, musical theatre and soul, or Arabic songs, in a key that suits your voice.', 'Lessons are one-to-one and online, so they fit around work. You need a quiet room and headphones.', 'Moha has 10 years of teaching experience and has worked as a voice coach at the opera. Ask for availability and the current rate when you book.'], ['كثير من البالغين يعودون إلى الغناء بعد سنوات، أو يبدأون للمرة الأولى. الدروس مبنية لصوت بالغ، بلا معاملة طفولية.', 'التنفس والدعم أولاً: كيف تأخذ نفساً هادئاً وكيف تستخدمه بلا دفع الحلق.', 'ثم تأتي الدرجة والنبرة. تمارين قصيرة تدرّب الأذن والصوت معاً، وتسمع التغيّر في تسجيلاتك.', 'الريبرتوار لك: بوب وجاز ومسرح موسيقي وسول، أو أغانٍ عربية، بمقام يناسب صوتك.', 'الدروس فردية وأونلاين، فتناسب العمل. تحتاج غرفة هادئة وسماعات.', 'لدى محمد ناصر 10 سنوات من خبرة التدريس، وقد عمل كمدرب صوت في الأوبرا. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
ART["how-to-record-your-singing-at-home"]=('How to Record Your Singing at Home', 'كيف تسجّل غناءك في البيت', 'How to record your singing at home', 'كيف تسجّل غناءك في البيت', 'How to record your singing at home: a quiet room, sensible phone placement, one honest take, and how to listen back so it helps.', 'كيف تسجّل غناءك في البيت: غرفة هادئة، ووضع مناسب للهاتف، وتسجيل واحد صادق، وكيف تسمعه ليخدمك.', ['Recording yourself is the fastest way to hear what a teacher hears: pitch, timing, breath and where the tone changes.', 'Choose a quiet room with soft surfaces. Curtains, a bed and a carpet absorb reflections; a bathroom or a tiled kitchen does the opposite.', "Place the phone or microphone at mouth height, about a hand's width away and slightly to the side, so the hard consonants do not hit it straight on.", 'Record one honest take, from the start to the end, without stopping to fix things. Then listen back once without judging and once with a pencil.', 'Listen for three things only: pitch, timing and breath. Write down the bars where each one slipped, then practise only those bars.', "Keep the files. A recording from a month ago next to today's is the clearest proof that the work is paying off."], ['تسجيل نفسك أسرع طريق لتسمع ما يسمعه المدرّب: الدرجة والإيقاع والنفس وموضع تغيّر النبرة.', 'اختر غرفة هادئة بأسطح طرية. الستائر والسرير والسجادة تمتصّ الانعكاسات، أما الحمّام أو المطبخ المبلّط فالعكس.', 'ضع الهاتف أو الميكروفون في ارتفاع الفم، على مسافة كف تقريباً وإلى الجانب قليلاً، حتى لا تضربه الحروف الشديدة مباشرة.', 'سجّل مرة واحدة صادقة من البداية إلى النهاية بلا توقف لتصحيح شيء. ثم استمع مرة بلا حكم ومرة بقلم في يدك.', 'استمع لثلاثة أشياء فقط: الدرجة والإيقاع والنفس. اكتب المازورات التي اختل فيها كل منها، ثم تدرّب على تلك المازورات وحدها.', 'احتفظ بالملفات. تسجيل من شهر مضى بجانب تسجيل اليوم أوضح دليل على أن العمل يؤتي ثماره.'])
P["how-to-record-your-singing-at-home"]=ART["how-to-record-your-singing-at-home"]
_LB_SLUGS|={"online-guitar-lessons-for-beginners","online-singing-lessons-for-adults"}
_REL85={
"online-guitar-lessons-for-beginners":_rl([("guitar-for-beginners","Guitar for beginners","الجيتار للمبتدئين"),("online-guitar-lessons","Online guitar lessons","دروس جيتار أونلاين"),("how-to-practice-guitar-for-beginners","How to practise guitar for beginners","كيف تتدرب على الجيتار للمبتدئين")]),
"online-singing-lessons-for-adults":_rl([("singing-lessons-for-adults-who-cannot-sing","Singing lessons for adults who think they cannot sing","دروس غناء للبالغين الذين يظنون أنهم لا يستطيعون الغناء"),("online-singing-lessons","Online singing lessons","دروس غناء أونلاين"),("breathing-techniques-for-singers","Breathing techniques for singers","تقنيات التنفس للمغنين")]),
"how-to-record-your-singing-at-home":_rl([("online-singing-lessons","Online singing lessons","دروس غناء أونلاين"),("how-to-sing-high-notes","How to sing high notes","كيف تغني النغمات العالية"),("vocal-health-tips-for-singers","Vocal health tips for singers","نصائح لصحة الصوت للمغنين")]),
}
_XL85={
"guitar-for-beginners":(' · <a href="/online-guitar-lessons-for-beginners/">Online guitar lessons for beginners</a>',' · <a href="/ar/online-guitar-lessons-for-beginners/">دروس جيتار أونلاين للمبتدئين</a>',"online-guitar-lessons-for-beginners/"),
"online-guitar-lessons":(' · <a href="/online-guitar-lessons-for-beginners/">Online guitar lessons for beginners</a>',' · <a href="/ar/online-guitar-lessons-for-beginners/">دروس جيتار أونلاين للمبتدئين</a>',"online-guitar-lessons-for-beginners/"),
"singing-lessons-for-adults-who-cannot-sing":(' · <a href="/online-singing-lessons-for-adults/">Online singing lessons for adults</a>',' · <a href="/ar/online-singing-lessons-for-adults/">دروس غناء أونلاين للبالغين</a>',"online-singing-lessons-for-adults/"),
"online-singing-lessons":(' · <a href="/online-singing-lessons-for-adults/">Online singing lessons for adults</a>',' · <a href="/ar/online-singing-lessons-for-adults/">دروس غناء أونلاين للبالغين</a>',"online-singing-lessons-for-adults/"),
}
_XL85.update({
"how-to-sing-high-notes":(' · <a href="/how-to-record-your-singing-at-home/">How to record your singing at home</a>',' · <a href="/ar/how-to-record-your-singing-at-home/">كيف تسجّل غناءك في البيت</a>',"how-to-record-your-singing-at-home/"),
"vocal-health-tips-for-singers":(' · <a href="/how-to-record-your-singing-at-home/">How to record your singing at home</a>',' · <a href="/ar/how-to-record-your-singing-at-home/">كيف تسجّل غناءك في البيت</a>',"how-to-record-your-singing-at-home/"),
"how-to-practice-singing-quietly-at-home":(' · <a href="/how-to-record-your-singing-at-home/">How to record your singing at home</a>',' · <a href="/ar/how-to-record-your-singing-at-home/">كيف تسجّل غناءك في البيت</a>',"how-to-record-your-singing-at-home/"),
})
_pw85=_HW2.write
class _Cap85:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write85(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw85(s,t)
    cap=_Cap85(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw85(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s85=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629" in out)
    if _s85 in _REL85 and not _has:
        _en,_ar=_REL85[_s85]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s85 in _XL85 and _has and _XL85[_s85][2] not in out:
        _x=_XL85[_s85][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s85 in ("online-guitar-lessons-for-beginners","online-singing-lessons-for-adults"):
        import re as _re85
        out=_re85.sub(r"From \$20 per hour internationally[^<\x22]*", "Ask for the current rate when you book.", out)
        out=out.replace('من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.', "اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write85

# --- Batch 86 (2026-12-06): depth sections for teaching-and-credentials and the kids practice guide ---
_POST86={
 "teaching-and-credentials/index.html":{"secs":[["How the degree shapes the lessons", "A music education degree is training in teaching as well as in music: how to break a skill into small steps, how to correct a mistake without discouraging the student, and how to plan several months of work instead of one lesson at a time."], ["Working with professional voices", "He has worked as a voice coach at the opera and with singers, TV presenters and voice-over artists. That work is about protecting a voice that is used every day, not only about singing high notes."], ["Teaching children and beginners", "Years of teaching in international schools shaped how things are explained: short instructions, one goal at a time, and no jargon. The same approach works with adults who are starting from zero."], ["Languages and levels", "Lessons are in Arabic or English. Students range from complete beginners to advanced singers preparing for an audition or a performance, and each lesson is planned for the level in front of him."]]},
 "ar/teaching-and-credentials/index.html":{"secs":[["كيف تشكّل الدراسة طريقة التدريس", "دراسة التربية الموسيقية تدريب على التعليم كما هي تدريب على الموسيقى: كيف تُقسَّم المهارة إلى خطوات صغيرة، وكيف يُصحَّح الخطأ بلا إحباط، وكيف تُخطَّط أشهر من العمل لا درساً واحداً."], ["العمل مع أصوات محترفة", "وقد عمل كمدرب صوت في الأوبرا ومع مغنين ومذيعي تلفزيون وفناني تعليق صوتي. وهذا العمل عن حماية صوت يُستخدم كل يوم، لا عن النغمات العالية وحدها."], ["تعليم الأطفال والمبتدئين", "سنوات التدريس في مدارس دولية شكّلت طريقة الشرح: تعليمات قصيرة، وهدف واحد في المرة، وبلا مصطلحات معقدة. والطريقة نفسها تناسب البالغ الذي يبدأ من الصفر."], ["اللغات والمستويات", "الدروس بالعربية أو الإنجليزية. والطلاب من المبتدئ تماماً إلى المغني المتقدم المستعد لاختبار أو حفل، وكل درس يُخطَّط لمستوى الطالب أمامه."]]},
 "how-to-build-a-practice-routine-for-kids/index.html":{"secs":[["Keep it short and daily", "Ten to fifteen minutes a day does more for a child than an hour once a week. Choose the same time each day, after homework or before dinner, so it becomes part of the routine rather than a decision."], ["One goal for the week", "A week with one clear goal, such as a single chord change or one line of a song, gives the child something to win. Several goals at once usually ends with none of them done."], ["Make the practice visible", "A simple chart on the wall with a tick for each day is enough. A recording made once a week lets the child hear the change, which is more convincing than any encouragement."], ["Sit with them at first", "For the first weeks, sit nearby and help with the routine: opening the instrument, starting the warm-up, keeping the time. Then step back, a little at a time, until the child starts without being asked."], ["Stop while it still feels good", "End the session on something that went well, not on the hardest bar. A practice that finishes with a success is the one a child is willing to repeat tomorrow."]]},
 "ar/how-to-build-a-practice-routine-for-kids/index.html":{"secs":[["اجعله قصيراً ويومياً", "عشر إلى خمس عشرة دقيقة يومياً تفعل للطفل أكثر من ساعة في الأسبوع. اختر الوقت نفسه كل يوم، بعد الواجب أو قبل العشاء، ليصبح جزءاً من الروتين لا قراراً يومياً."], ["هدف واحد للأسبوع", "أسبوع بهدف واحد واضح، مثل تغيير كورد واحد أو سطر من أغنية، يعطي الطفل شيئاً ينجح فيه. أما أهداف كثيرة معاً فغالباً تنتهي بلا إنجاز أي منها."], ["اجعل التدريب مرئياً", "جدول بسيط على الحائط مع علامة لكل يوم يكفي. وتسجيل مرة في الأسبوع يجعل الطفل يسمع التغيّر، وهو أقنع من أي تشجيع."], ["اجلس معه في البداية", "في الأسابيع الأولى اجلس قريباً وساعده في الروتين: فتح الآلة، وبدء التسخين، وضبط الوقت. ثم تراجع تدريجياً حتى يبدأ الطفل بلا طلب."], ["توقف والعمل لا يزال جيداً", "أنهِ الجلسة على شيء نجح، لا على أصعب مازورة. التدريب الذي ينتهي بنجاح هو الذي يقبل الطفل تكراره غداً."]]},
}
_POST84.update(_POST86)

# --- Batch 87 (2026-12-06): depth sections for the audition-song and singing-competition guides ---
_POST87={
 "how-to-choose-a-song-for-an-audition/index.html":{"secs":[["Match the song to the audition, not to your taste", "Read what the audition actually asks for: style, era, language, and whether they want a monologue, a ballad or an uptempo. A song you love but that shows none of what they asked for works against you, however well you sing it."], ["Two songs, one contrast", "If they ask for two, choose contrast rather than two favourites. An uptempo and a ballad, or one song in Arabic and one in English, shows more of the voice in the same two minutes."], ["Cut it honestly", "Most auditions give you 16 or 32 bars. Start the cut where the voice shows itself, not at the top of the song, and mark the cut on your own copy so it is the same every time."], ["Keep the ending clean", "End on a phrase you can sing reliably every time, not on the hardest note in the song. A calm, controlled ending is remembered better than a risky high note that half works."], ["Sing it for one person before the day", "Run the cut in front of someone once and record it once. Both are closer to the real room than practising alone in your bedroom."]]},
 "ar/how-to-choose-a-song-for-an-audition/index.html":{"secs":[["اختر الأغنية للاختبار لا لذوقك", "اقرأ ما يطلبه الاختبار فعلاً: النمط والحقبة واللغة، وهل يريد مونولوجاً أو أغنية هادئة أو سريعة. أغنية تحبها لكنها لا تُظهر ما طلبوه تعمل ضدك مهما أحسنت غناءها."], ["أغنيتان، تباين واحد", "إن طلبوا أغنيتين فاختر التباين لا المفضلتين. أغنية سريعة وأخرى هادئة، أو واحدة عربية وواحدة إنجليزية، تُظهر من الصوت أكثر في الدقيقتين نفسيهما."], ["اقتطع بصدق", "معظم الاختبارات تعطيك 16 أو 32 مازورة. ابدأ الاقتطاع من حيث يظهر الصوت لا من أول الأغنية، وعلّم الاقتطاع على نسختك ليكون هو نفسه كل مرة."], ["اجعل النهاية نظيفة", "أنهِ على جملة تستطيع غناءها بثبات كل مرة، لا على أصعب نغمة في الأغنية. النهاية الهادئة المضبوطة تُحفظ أكثر من نغمة عالية مجازفة تنجح نصف مرة."], ["غنِّها أمام شخص قبل اليوم", "أدِّ الاقتطاع أمام أحد مرة، وسجّله مرة. كلاهما أقرب إلى القاعة الحقيقية من التدريب وحدك في غرفتك."]]},
 "how-to-prepare-for-a-singing-competition/index.html":{"secs":[["Read the rules before choosing anything", "Time limit, category, age group, whether you sing with a backing track or a pianist, and whether the piece has to be from a set list. Rules decide the song more often than taste does."], ["Choose a song you can sing on a bad day", "A competition is one performance on one day. Pick a song that still works when your voice is tired or the room is cold, not the one that needs everything to go perfectly."], ["Practise performing it, not only singing it", "Run the whole piece standing, with the track, in the shoes you will wear, without stopping. Nerves show up in the body first, so the body should already know the shape of the performance."], ["The week before: less singing, more sleep", "Keep a short daily warm-up but cut long rehearsals. Sleep and water do more for the voice in the last week than one more hour of practice."], ["On the day: warm up before you are called", "Arrive early, warm up for ten minutes, then rest the voice and stay warm until your turn. Singing the whole song backstage is the most common way to arrive at the microphone tired."]]},
 "ar/how-to-prepare-for-a-singing-competition/index.html":{"secs":[["اقرأ الشروط قبل أن تختار شيئاً", "المدة والفئة والعمر، وهل تغني مع تسجيل أو مع عازف بيانو، وهل يجب أن تكون القطعة من قائمة محددة. الشروط تحدد الأغنية أكثر من الذوق."], ["اختر أغنية تستطيع غناءها في يوم سيئ", "المسابقة أداء واحد في يوم واحد. اختر أغنية تنجح حتى لو كان صوتك متعباً أو القاعة باردة، لا التي تحتاج أن يسير كل شيء على أكمل وجه."], ["تدرّب على الأداء لا على الغناء فقط", "أدِّ القطعة كاملة واقفاً، مع التسجيل، بالحذاء الذي سترتديه، وبلا توقف. التوتر يظهر في الجسم أولاً، فليكن الجسم قد تعلّم شكل الأداء."], ["الأسبوع الأخير: غناء أقل ونوم أكثر", "حافظ على تسخين قصير يومي وقلّل البروفات الطويلة. النوم والماء يفعلان للصوت في الأسبوع الأخير أكثر من ساعة تدريب إضافية."], ["في اليوم: سخّن قبل أن يُنادى عليك", "اوصل مبكراً وسخّن عشر دقائق ثم أرح صوتك وابقَ دافئاً حتى دورك. غناء الأغنية كاملة خلف الكواليس أكثر طريقة تجعلك تصل إلى الميكروفون متعباً."]]},
}
_POST84.update(_POST87)

# --- Batch 88 (2026-12-06): new service pages voice-coaching-for-actors and online-drum-lessons-for-beginners, guide how-to-sing-riffs-and-runs ---
P["voice-coaching-for-actors"]=('Voice Coaching for Actors', 'تدريب صوت للممثلين', 'Voice coaching for actors: breath, projection, diction and text clarity, online or in person in Cairo by arrangement', 'تدريب صوت للممثلين: التنفس والإسقاط والنطق ووضوح النص، أونلاين أو حضورياً في القاهرة بالترتيب', 'Voice coaching for actors works on the instrument, not the craft: breath that reaches the back of a room, projection without strain, clear diction in Arabic and English, and text that stays understandable at speed. Lessons are one-to-one, online or in person in Cairo by arrangement, in Arabic or English.', 'تدريب الصوت للممثلين يعمل على الآلة لا على الصنعة: نفسٌ يصل إلى آخر القاعة، وإسقاط بلا إجهاد، ونطق واضح بالعربية والإنجليزية، ونصٌ يبقى مفهوماً في السرعة. الدروس فردية، أونلاين أو حضورياً في القاهرة بالترتيب، بالعربية أو الإنجليزية.', ['Moha is a vocal coach, not an acting teacher. The work here is the voice: breath, support, resonance and diction. Scene work and acting craft stay with your acting coach, and the two can run side by side.', 'Projection is a support problem before it is a volume problem. You learn to fill a room from the breath and the resonating space, so the voice carries on the tenth performance of the week without going hoarse.', 'Diction in Arabic and English: final consonants, long and short vowels, and the difference between stage clarity and natural speech. Lines stay understandable when they are spoken fast or over music.', 'Text work on the voice: where the breath goes in a long sentence, which words carry the stress, and how to keep the pitch low when a line is shouted.', 'He has worked as a voice coach at the opera and with singers, TV presenters and voice-over artists, so the same technique is applied to voices that are used professionally every day.', 'Warm-ups for auditions and long days: a short routine before a call, and what to do between shows so the voice recovers.', 'Lessons are one-to-one, online or in person in Cairo by arrangement, in Arabic or English. Ask for availability and the current rate when you book.'], ['محمد ناصر مدرب صوت لا مدرب تمثيل. العمل هنا على الصوت: النفس والدعم والرنين والنطق. أما بناء المشهد وصنعة التمثيل فتبقى مع مدرب التمثيل، ويمكن أن يسيرا معاً.', 'الإسقاط مشكلة دعم قبل أن يكون مشكلة علوّ. تتعلم أن تملأ القاعة من النفس ومن مساحات الرنين، فيحمل الصوت في العرض العاشر في الأسبوع بلا بحة.', 'النطق بالعربية والإنجليزية: الحروف الأخيرة، والمدود القصيرة والطويلة، والفرق بين وضوح المسرح والكلام الطبيعي. وتبقى الجمل مفهومة حين تُقال بسرعة أو فوق موسيقى.', 'العمل على النص من جهة الصوت: أين يأخذ النفس في جملة طويلة، وأي الكلمات تحمل النبر، وكيف يبقى الصوت منخفضاً حين تُلقى الجملة بصوت عالٍ.', 'وقد عمل محمد ناصر كمدرب صوت في الأوبرا ومع مغنين ومذيعي تلفزيون وفناني تعليق صوتي، فتُطبَّق التقنية نفسها على أصوات تُستخدم مهنياً كل يوم.', 'تسخين للاختبارات والأيام الطويلة: روتين قصير قبل النداء، وما تفعله بين العروض ليرتاح الصوت.', 'الدروس فردية، أونلاين أو حضورياً في القاهرة بالترتيب، بالعربية أو الإنجليزية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
P["online-drum-lessons-for-beginners"]=('Online Drum Lessons for Beginners', 'دروس درامز أونلاين للمبتدئين', 'Online drum lessons for beginners: first grooves, steady time, rudiments and playing with songs, from home', 'دروس درامز أونلاين للمبتدئين: أول الإيقاعات وثبات الزمن والروديمنتس والعزف مع الأغاني من البيت', 'Online drum lessons for beginners start with time: a steady pulse, a simple beat, and a song you can play along to in the first weeks. Lessons are one-to-one, from home, on a kit or a practice pad, in Arabic or English.', 'دروس الدرامز الأونلاين للمبتدئين تبدأ بالزمن: نبض ثابت، وإيقاع بسيط، وأغنية تعزف معها في الأسابيع الأولى. الدروس فردية من البيت، على طقم درامز أو وسادة تدريب، بالعربية أو الإنجليزية.', ['Beginners do not need a full kit to start. A practice pad and a pair of sticks cover the first weeks of grip, stroke and rudiments, and the kit can come later.', 'Time comes before speed. You learn to keep a steady pulse with a metronome, then to play a simple beat without drifting, then to add a fill without losing the beat.', 'Reading comes early and in small doses: quarter and eighth notes, then rests, so you can learn a groove from a page or a video instead of copying by ear only.', 'Every lesson ends with one thing to practise and a tempo to practise it at. Short daily practice beats one long session a week.', 'Playing with a song is part of the lesson, not a reward at the end. A beginner can play a real song with two beats and one fill.', 'Lessons are one-to-one and online, so the setup matters: a quiet room, headphones, and a camera angle that shows your hands and feet. Moha helps you set it up in the first lesson.', 'Moha has 10 years of teaching experience. Ask for availability and the current rate when you book.'], ['لا يحتاج المبتدئ طقماً كاملاً ليبدأ. تكفي وسادة تدريب وزوج من العصي لأسابيع أولى في القبضة والضربة والروديمنتس، ويأتي الطقم لاحقاً.', 'الزمن قبل السرعة. تتعلم أن تحافظ على نبض ثابت مع المترونوم، ثم تعزف إيقاعاً بسيطاً بلا انحراف، ثم تضيف حشوة بلا أن تفقد الإيقاع.', 'القراءة تبدأ مبكراً وبجرعات صغيرة: النوتات الربعية والثمنية ثم السكتات، لتتعلم إيقاعاً من صفحة أو فيديو لا بالتقليد السمعي وحده.', 'كل درس ينتهي بشيء واحد تتدرّب عليه وبسرعة محددة تتدرّب عليها. والتدريب القصير اليومي أفضل من جلسة طويلة مرة في الأسبوع.', 'العزف مع أغنية جزء من الدرس لا مكافأة في آخره. يمكن للمبتدئ أن يعزف أغنية حقيقية بإيقاعين وحشوة واحدة.', 'الدروس فردية وأونلاين، فالإعداد مهم: غرفة هادئة وسماعات وزاوية كاميرا تُظهر يديك وقدميك. ويساعدك محمد ناصر على ضبطها في الدرس الأول.', 'لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
ART["how-to-sing-riffs-and-runs"]=('How to Sing Riffs and Runs', 'كيف تغني الزخارف السريعة', 'How to sing riffs and runs: slow practice, five-note runs, one vowel, and keeping the rhythm honest', 'كيف تغني الزخارف السريعة: تدريب بطيء، وزخرفة من خمس نغمات، ومدّ واحد، وإيقاع صادق', 'Riffs and runs are fast notes that still belong to the melody. They are built slowly, one vowel at a time, on top of a pulse you can already keep, and they only sound free when the rhythm underneath is exact.', 'الزخارف السريعة نغمات تمرّ بسرعة لكنها تبقى جزءاً من اللحن. تُبنى ببطء، على مدّ واحد في كل مرة، فوق نبض تستطيع ضبطه أصلاً، ولا تبدو حرة إلا حين يكون الإيقاع تحتها مضبوطاً.', ['Start from a run you can already hear. Pick three or four notes from a song you know well and sing them slowly enough that every note is separate and in tune.', 'One vowel for the whole run. Changing vowel mid-run moves the shape of the mouth and the pitch with it. Choose the vowel that sits best in that part of your voice and keep it.', 'Practise with the metronome at half speed, then move up in small steps. A run that is clean at 60 beats per minute is still clean at 90; one that is sloppy at 60 only gets sloppier.', 'Keep the rhythm honest. Every note of the run lands on a subdivision of the beat, so count the subdivision out loud before you add the notes.', 'Support does not stop between notes. The breath keeps moving through the run; if you push each note separately, the top of the run goes tight.', 'Record it and listen for evenness, not speed. The aim is five notes of the same size, then the same five faster, not fast notes of different sizes.', 'Build a short daily drill: one run, one vowel, two minutes at a slow tempo. Add a note only when the current one is even.'], ['ابدأ من زخرفة تسمعها بالفعل. اختر ثلاث أو أربع نغمات من أغنية تعرفها جيداً وغنِّها ببطء يكفي ليكون كل نغمة منفصلة ومضبوطة.', 'مدّ واحد للزخرفة كلها. تغيير المدّ في وسط الزخرفة يحرّك شكل الفم ومعها الدرجة. اختر المدّ الأنسب في ذلك الجزء من صوتك وحافظ عليه.', 'تدرّب مع المترونوم على نصف السرعة ثم ارفع بخطوات صغيرة. الزخرفة النظيفة على 60 ستبقى نظيفة على 90، والمهلهلة على 60 تصير أهلهل.', 'اجعل الإيقاع صادقاً. كل نغمة من الزخرفة تقع على تقسيم للنبضة، فاعدد التقسيم بصوت مسموع قبل أن تضيف النغمات.', 'الدعم لا يتوقف بين النغمات. النفس يستمر في الزخرفة، وإن دفعت كل نغمة وحدها ضاق أعلى الزخرفة.', 'سجّل واستمع إلى التساوي لا إلى السرعة. الهدف خمس نغمات بالحجم نفسه ثم الخمس نفسها أسرع، لا نغمات سريعة بأحجام مختلفة.', 'ابنِ تدريباً يومياً قصيراً: زخرفة واحدة، ومدّ واحد، ودقيقتان بسرعة بطيئة. لا تضف نغمة إلا حين تصير الحالية متساوية.'])
P["how-to-sing-riffs-and-runs"]=ART["how-to-sing-riffs-and-runs"]
_LB_SLUGS|={"voice-coaching-for-actors","online-drum-lessons-for-beginners"}
_REL88={
"voice-coaching-for-actors":_rl([("voice-coaching-for-presenters","Voice coaching for presenters","تدريب صوت للمقدّمين"),("arabic-diction-for-singers","Arabic diction for singers","النطق العربي للمغنين"),("voice-over-training","Voice-over training","تدريب التعليق الصوتي")]),
"online-drum-lessons-for-beginners":_rl([("drum-lessons-for-beginners","Drum lessons for beginners","دروس درامز للمبتدئين"),("online-drum-lessons","Online drum lessons","دروس درامز أونلاين"),("how-to-practice-drums-at-home","How to practise drums at home","كيف تتدرب على الدرامز في البيت")]),
"how-to-sing-riffs-and-runs":_rl([("how-to-sing-in-tune","How to sing in tune","كيف تغني بشكل مضبوط"),("pop-singing-technique-for-beginners","Pop singing technique for beginners","تقنية الغناء البوب للمبتدئين"),("vibrato-and-sustained-notes-for-singers","Vibrato and sustained notes for singers","الفبراتو والنغمات الممدودة للمغنين")]),
}
_XL88={
"voice-coaching-for-presenters":(' · <a href="/voice-coaching-for-actors/">Voice coaching for actors</a>',' · <a href="/ar/voice-coaching-for-actors/">تدريب صوت للممثلين</a>',"voice-coaching-for-actors/"),
"arabic-diction-for-singers":(' · <a href="/voice-coaching-for-actors/">Voice coaching for actors</a>',' · <a href="/ar/voice-coaching-for-actors/">تدريب صوت للممثلين</a>',"voice-coaching-for-actors/"),
"voice-over-training":(' · <a href="/voice-coaching-for-actors/">Voice coaching for actors</a>',' · <a href="/ar/voice-coaching-for-actors/">تدريب صوت للممثلين</a>',"voice-coaching-for-actors/"),
"public-speaking-voice-coach":(' · <a href="/voice-coaching-for-actors/">Voice coaching for actors</a>',' · <a href="/ar/voice-coaching-for-actors/">تدريب صوت للممثلين</a>',"voice-coaching-for-actors/"),
"drum-lessons-for-beginners":(' · <a href="/online-drum-lessons-for-beginners/">Online drum lessons for beginners</a>',' · <a href="/ar/online-drum-lessons-for-beginners/">دروس درامز أونلاين للمبتدئين</a>',"online-drum-lessons-for-beginners/"),
"online-drum-lessons":(' · <a href="/online-drum-lessons-for-beginners/">Online drum lessons for beginners</a>',' · <a href="/ar/online-drum-lessons-for-beginners/">دروس درامز أونلاين للمبتدئين</a>',"online-drum-lessons-for-beginners/"),
"how-to-practice-drums-at-home":(' · <a href="/online-drum-lessons-for-beginners/">Online drum lessons for beginners</a>',' · <a href="/ar/online-drum-lessons-for-beginners/">دروس درامز أونلاين للمبتدئين</a>',"online-drum-lessons-for-beginners/"),
"drum-rudiments-and-groove-practice":(' · <a href="/online-drum-lessons-for-beginners/">Online drum lessons for beginners</a>',' · <a href="/ar/online-drum-lessons-for-beginners/">دروس درامز أونلاين للمبتدئين</a>',"online-drum-lessons-for-beginners/"),
"how-to-sing-in-tune":(' · <a href="/how-to-sing-riffs-and-runs/">How to sing riffs and runs</a>',' · <a href="/ar/how-to-sing-riffs-and-runs/">كيف تغني الزخارف السريعة</a>',"how-to-sing-riffs-and-runs/"),
"pop-singing-technique-for-beginners":(' · <a href="/how-to-sing-riffs-and-runs/">How to sing riffs and runs</a>',' · <a href="/ar/how-to-sing-riffs-and-runs/">كيف تغني الزخارف السريعة</a>',"how-to-sing-riffs-and-runs/"),
"vibrato-and-sustained-notes-for-singers":(' · <a href="/how-to-sing-riffs-and-runs/">How to sing riffs and runs</a>',' · <a href="/ar/how-to-sing-riffs-and-runs/">كيف تغني الزخارف السريعة</a>',"how-to-sing-riffs-and-runs/"),
"how-to-find-your-singing-style":(' · <a href="/how-to-sing-riffs-and-runs/">How to sing riffs and runs</a>',' · <a href="/ar/how-to-sing-riffs-and-runs/">كيف تغني الزخارف السريعة</a>',"how-to-sing-riffs-and-runs/"),
}
_pw88=_HW2.write
class _Cap88:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write88(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw88(s,t)
    cap=_Cap88(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw88(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s88=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629" in out)
    if _s88 in _REL88 and not _has:
        _en,_ar=_REL88[_s88]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s88 in _XL88 and _has and _XL88[_s88][2] not in out:
        _x=_XL88[_s88][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s88 in ("voice-coaching-for-actors","online-drum-lessons-for-beginners"):
        import re as _re88
        out=_re88.sub(r"From \$20 per hour internationally[^<\x22]*", "Ask for the current rate when you book.", out)
        out=out.replace('من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.', "اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write88

# --- Batch 88b: opera line to past tense sitewide (same replacement approved in batch 83, applied to every page, HTML and JSON-LD) ---
_pw88b=_HW2.write
def _write88b(s,t):
    if isinstance(t,str) and "<main" in t:
        t=t.replace("and working as an opera voice coach","and has worked as an opera voice coach")
        t=t.replace("والعمل كمدرب صوت أوبرالي","وقد عمل كمدرب صوت أوبرالي")
    return _pw88b(s,t)
_HW2.write=_write88b

# --- Batch 89 (2026-12-06): depth sections for the oud tuning guide and the first-song guide ---
_POST89={
 "how-to-tune-an-oud/index.html":{"secs":[
  ["What to have ready before you start","A reference pitch and a quiet room. The reference can be a tuner app on your phone, a keyboard or a piano. Use both when you can: set one course with the tuner, then tune the rest of the oud against that course by ear. Tuning only with a tuner teaches your fingers; tuning by ear teaches your ear, and the ear is what keeps a maqam in tune while you play."],
  ["Tune each course as a pair","Every course is two strings that should sound as one. Tune the first string of the pair to the reference, then play the second string against it and listen for a slow pulsing. That pulsing is the two strings slightly apart. Turn the peg until the pulsing slows down and stops, and the pair sounds like a single string. A pair that still beats will sound out of tune even when both strings look right on a tuner."],
  ["Work from the lowest course upwards","Start at the lowest course and move up, checking each course against the one below it by playing the interval between them. Most Arabic tunings move in fourths, with one interval that is not a fourth, so the check is quick once you know which interval belongs where. Tuning each course separately against a tuner, without checking it against its neighbour, can leave the whole instrument slightly out of tune with itself."],
  ["When a peg slips or a string will not hold","New strings stretch for the first days and will not stay in tune; expect to correct them every time you pick up the oud for a week. If a peg slips while you play, push it gently inwards as you turn it so it seats in the pegbox. Heat, direct sun and very dry air all move the wood and the strings, so a sudden change of room can put the instrument out within minutes."],
  ["A thirty-second check before you practise","Play each course open, one after the other, then play an octave or a fifth somewhere on the neck. If the open strings are in tune but the higher positions are not, the strings are old or the bridge has moved, and tuning again will not fix it. Tune at the start of practice, not in the middle of a piece, and check again after ten minutes in a cold room."],
  ["When to change the strings","Change them when the tone has gone dull, when you can see dents where the strings meet the fretboard, or when the instrument will not stay in tune for a whole session. Change one course at a time rather than all six at once, so the neck keeps an even tension and the instrument settles gradually."]]},
 "ar/how-to-tune-an-oud/index.html":{"secs":[
  ["ما تجهّزه قبل أن تبدأ","نغمة مرجعية وغرفة هادئة. والمرجع قد يكون تطبيق ضابط على هاتفك أو لوحة مفاتيح أو بيانو. واستخدم الاثنين إن أمكن: اضبط وتراً واحداً بالضابط ثم اضبط باقي العود عليه بالأذن. فالضبط بالضابط وحده يدرّب أصابعك، والضبط بالأذن يدرّب أذنك، والأذن هي التي تحفظ المقام مضبوطاً أثناء العزف."],
  ["اضبط كل وترين كزوج","كل وتر في العود مزدوج، والوتران يجب أن يبدوا صوتاً واحداً. اضبط الوتر الأول من الزوج على المرجع، ثم اعزف الوتر الثاني معه واستمع إلى نبض بطيء. ذلك النبض هو الوتران متباعدان قليلاً. أدِر المفتاح حتى يبطؤ النبض ويتوقف، فيبدو الزوج وتراً واحداً. والزوج الذي يبقى ينبض يبدو غير مضبوط حتى لو ظهر الوتران صحيحين على الضابط."],
  ["ابدأ من أدنى وتر واصعد","ابدأ من أدنى وتر واصعد، وتحقّق من كل وتر مقابل الذي تحته بعزف المسافة بينهما. ومعظم الضبوط العربية تسير بالمسافات الرابعة مع مسافة واحدة ليست رابعة، فالتحقق سريع متى عرفت أي مسافة في أي موضع. وضبط كل وتر على حدة بضابط، بلا مقارنته بجاره، قد يترك الآلة غير مضبوطة مع نفسها."],
  ["حين ينزلق المفتاح أو لا يثبت الوتر","الأوتار الجديدة تتمدد في الأيام الأولى ولا تثبت؛ توقّع تصحيحها كل مرة تحمل فيها العود لمدة أسبوع. وإن انزلق مفتاح أثناء العزف فادفعه برفق إلى الداخل أثناء إدارته ليستقر في صندوق المفاتيح. والحرارة والشمس المباشرة والهواء الجاف جداً تحرّك الخشب والأوتار، فتغيّر الغرفة المفاجئ قد يُخرج العود من الضبط في دقائق."],
  ["فحص ثلاثين ثانية قبل التدريب","اعزف كل وتر مفتوحاً واحداً بعد الآخر، ثم اعزف أوكتافاً أو مسافة خامسة في موضع ما على الرقبة. فإن كانت الأوتار المفتوحة مضبوطة والمواضع الأعلى لا، فالأوتار قديمة أو الفرس تحرّك، وإعادة الضبط لن تصلحها. اضبط في بداية التدريب لا في وسط قطعة، وأعد الفحص بعد عشر دقائق في غرفة باردة."],
  ["متى تغيّر الأوتار","غيّرها حين تصير النبرة باهتة، أو حين ترى انبعاجات حيث تلتقي الأوتار بالرقبة، أو حين لا يبقى العود مضبوطاً طول جلسة. وغيّر زوجاً واحداً في المرة لا الأزواج الستة معاً، ليبقى شد الرقبة متساوياً وتستقر الآلة تدريجياً."]]},
 "how-to-choose-a-first-song-to-learn/index.html":{"secs":[
  ["Test the range in five minutes","Play the recording and sing the chorus with it. If you have to shout the highest note, or the lowest note disappears into a croak, the key is wrong for you today. Look for a version a tone or two lower, or ask a teacher to move the song into a key that sits inside your range. A song that fits your voice is learned in weeks; one that does not is a fight for months."],
  ["Count the words before the melody","For a first song, a fast, wordy lyric is harder than a high note. Count how many syllables land on one breath in the busiest line. If you cannot say the line at speed, you will not sing it at speed, and the melody will arrive late."],
  ["Choose a song that repeats","A song with a repeated verse and chorus gives you the same eight bars again and again, which is exactly how a beginner improves. A through-composed song with a new melody in every line asks you to learn four times as much before anything sounds finished."],
  ["Pick a song that needs one new skill, not five","Almost every song needs something you cannot do yet. That is fine; the question is how many things. A song that needs one new skill, such as a small run or a longer breath, teaches you. A song that needs belting, riffs, a wide range and fast words all at once teaches you that you cannot sing."],
  ["Decide what finished means","Before you start, decide the finish line: one verse in tune with the track, or the whole song from memory. Write it down and record yourself when you reach it. A finish line turns practice into something you can complete, and the recording is the proof."],
  ["When to leave a song for later","If two weeks of regular practice have not moved the same bar, the song is above your level right now, not forever. Put it aside, learn something easier, and come back in a few months. Singers who improve fastest are the ones who change the song instead of blaming the voice."]]},
 "ar/how-to-choose-a-first-song-to-learn/index.html":{"secs":[
  ["اختبر المدى في خمس دقائق","شغّل التسجيل وغنِّ الكوبليه معه. فإن اضطررت إلى الصراخ في أعلى نغمة، أو اختفت أخفض نغمة في بحة، فالمقام غير مناسب لك اليوم. ابحث عن نسخة أخفض بدرجة أو درجتين، أو اطلب من مدرّب نقل الأغنية إلى مقام داخل مداك. الأغنية التي تناسب صوتك تُتعلَّم في أسابيع، والتي لا تناسبه تصير صراعاً لأشهر."],
  ["اعدّ الكلمات قبل اللحن","في الأغنية الأولى، النص السريع كثير الكلمات أصعب من النغمة العالية. اعدّ كم مقطعاً صوتياً يقع على نفس واحد في أزدحم سطر. فإن لم تستطع قول السطر بسرعة فلن تغنيه بسرعة، وسيأتي اللحن متأخراً."],
  ["اختر أغنية تتكرر","الأغنية التي يتكرر فيها المقطع والكوبليه تعطيك نفس الثمانية مازورات مراراً، وهذا بالضبط ما يحسّن المبتدئ. أما الأغنية التي لكل سطر فيها لحن جديد فتطلب منك أن تتعلم أربعة أضعاف قبل أن يبدو شيء مكتملاً."],
  ["اختر أغنية تحتاج مهارة جديدة واحدة لا خمساً","كل أغنية تقريباً تحتاج شيئاً لا تستطيعه بعد. هذا طبيعي، والسؤال كم شيئاً. الأغنية التي تحتاج مهارة جديدة واحدة، كزخرفة صغيرة أو نفس أطول، تعلّمك. والأغنية التي تحتاج دفعاً وزخارف ومدى واسعاً وكلمات سريعة معاً تعلّمك أنك لا تستطيع الغناء."],
  ["حدّد معنى أنك أنهيتها","قبل أن تبدأ، حدّد خط النهاية: مقطع واحد مضبوط مع التسجيل، أو الأغنية كاملة من الذاكرة. اكتبه، وسجّل نفسك حين تصل إليه. خط النهاية يحوّل التدريب إلى شيء يمكن إنجازه، والتسجيل هو الدليل."],
  ["متى تترك أغنية لوقت لاحق","إن لم يتغيّر نفس المازورة بعد أسبوعين من التدريب المنتظم، فالأغنية فوق مستواك الآن لا إلى الأبد. ضعها جانباً، وتعلّم شيئاً أسهل، وعُد إليها بعد أشهر. والمغنون الذين يتقدمون أسرع هم الذين يغيّرون الأغنية بدل أن يلوموا الصوت."]]},
}
_POST84.update(_POST89)

# --- Batch 90 (2026-12-06): new pages piano-lessons-for-kids and voice-coaching-for-lecturers, guide how-to-sing-better ---
P["piano-lessons-for-kids"]=('Piano Lessons for Kids', 'دروس بيانو للأطفال', 'Piano lessons for kids: first notes, simple pieces and a practice habit that lasts, one-to-one online or in person in Cairo by arrangement', 'دروس بيانو للأطفال: أول النغمات وقطع بسيطة وعادة تدريب تدوم، فردية أونلاين أو حضورياً في القاهرة بالترتيب', 'Piano lessons for kids start with the keyboard, not with theory: finding notes, keeping a steady pulse and playing a short tune with both hands. Lessons are one-to-one, short and frequent, online or in person in Cairo by arrangement, in Arabic or English.', 'دروس البيانو للأطفال تبدأ بالكيبورد لا بالنظرية: إيجاد النغمات، والحفاظ على نبض ثابت، وعزف لحن قصير بكلتا اليدين. الدروس فردية وقصيرة ومتكررة، أونلاين أو حضورياً في القاهرة بالترتيب، بالعربية أو الإنجليزية.', ['Children start with the keyboard, not with theory. The first lessons are about finding notes, keeping a steady pulse and playing a short tune with both hands.', 'Lessons are short and frequent. For a young beginner, twenty to thirty minutes twice a week does more than an hour once a week, because attention runs out before the lesson does.', 'Reading comes alongside playing. Notes on the staff are introduced as the child needs them, so reading never becomes a separate subject that has to be caught up on later.', 'A parent nearby helps. In the first months, someone at home who can hear ten minutes of practice makes the difference between steady progress and starting over every week.', 'Online works for children from about seven, with a camera angle that shows the hands and the keys. In person in Cairo by arrangement.', 'Moha has 10 years of teaching experience, including years in international schools. Ask for availability and the current rate when you book.'], ['يبدأ الطفل بالكيبورد لا بالنظرية. الدروس الأولى عن إيجاد النغمات والحفاظ على نبض ثابت وعزف لحن قصير بكلتا اليدين.', 'الدروس قصيرة ومتكررة. للمبتدئ الصغير، عشرون إلى ثلاثون دقيقة مرتين في الأسبوع أفضل من ساعة مرة في الأسبوع، لأن الانتباه ينتهي قبل الدرس.', 'القراءة تأتي مع العزف. تُقدَّم النوتات على المدرج حين يحتاجها الطفل، فلا تصير القراءة مادة منفصلة يجب اللحاق بها لاحقاً.', 'وجود أحد الوالدين قريباً يساعد. في الأشهر الأولى، من يسمع عشر دقائق تدريب في البيت يصنع الفرق بين تقدم ثابت والبدء من جديد كل أسبوع.', 'الأونلاين يناسب الأطفال من نحو سبع سنوات، بزاوية كاميرا تُظهر اليدين والمفاتيح. والحضور في القاهرة بالترتيب.', 'لدى محمد ناصر 10 سنوات من خبرة التدريس، منها سنوات في مدارس دولية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
P["voice-coaching-for-lecturers"]=('Voice Coaching for Lecturers', 'تدريب صوت للمحاضرين', 'Voice coaching for lecturers: projection in a large hall, clarity at speed and a voice that lasts a full teaching day', 'تدريب صوت للمحاضرين: إسقاط في قاعة كبيرة ووضوح في السرعة وصوت يصمد ليوم تدريس كامل', 'Voice coaching for lecturers works on the voice as a tool for a long day of speaking: filling a hall without pushing the throat, staying clear at speed, and recovering between back-to-back sessions. One-to-one, online or in person in Cairo by arrangement.', 'تدريب الصوت للمحاضرين يعمل على الصوت كأداة ليوم طويل من الكلام: ملء القاعة بلا دفع الحلق، والبقاء واضحاً في السرعة، والاستعادة بين الجلسات المتلاحقة. فردي، أونلاين أو حضورياً في القاهرة بالترتيب.', ['A lecture is a long performance. Two hours of speaking in a large room uses the voice differently from a conversation, and most throat trouble at the end of term comes from that difference.', 'Projection without pushing: you learn to fill a hall from the breath and the resonating space rather than from the throat, so the voice survives the last session of the day.', 'Clarity at speed: final consonants, the ends of sentences, and the habit of dropping the voice at the end of a point so the room can hear where you stopped.', 'Microphone technique for lecture theatres and online teaching: distance, angle, and how to keep the level even when you turn your head to the board.', 'A routine for a heavy teaching day: a five-minute warm-up before the first session, water through the day, and what to do in the ten minutes between back-to-back sessions.', 'He has worked as a voice coach at the opera and with TV presenters and voice-over artists, so the work is on voices that are used professionally every day.', 'Lessons are one-to-one, online or in person in Cairo by arrangement, in Arabic or English. Ask for availability and the current rate when you book.'], ['المحاضرة أداء طويل. ساعتان من الكلام في قاعة كبيرة تستخدم الصوت بشكل مختلف عن الحديث العادي، ومعظم مشاكل الحلق في نهاية الترم تأتي من هذا الفرق.', 'إسقاط بلا دفع: تتعلم أن تملأ القاعة من النفس ومن مساحات الرنين لا من الحلق، فيصمد الصوت حتى آخر جلسة في اليوم.', 'الوضوح في السرعة: الحروف الأخيرة، ونهايات الجمل، وعادة خفض الصوت في نهاية الفكرة ليسمع القاعة أين توقفت.', 'تقنية الميكروفون في القاعات والتدريس الأونلاين: المسافة والزاوية، وكيف يبقى المستوى ثابتاً حين تُدير رأسك إلى السبورة.', 'روتين ليوم تدريس ثقيل: تسخين خمس دقائق قبل أول جلسة، وماء خلال اليوم، وما تفعله في الدقائق العشر بين الجلسات المتلاحقة.', 'وقد عمل محمد ناصر كمدرب صوت في الأوبرا ومع مذيعي تلفزيون وفناني تعليق صوتي، فالعمل على أصوات تُستخدم مهنياً كل يوم.', 'الدروس فردية، أونلاين أو حضورياً في القاهرة بالترتيب، بالعربية أو الإنجليزية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
ART["how-to-sing-better"]=('How to Sing Better', 'كيف تغني أفضل', 'How to sing better', 'كيف تغني أفضل', 'How to sing better: breath first, then pitch and tone, and the short daily practice that actually changes a voice over a few months.', 'كيف تغني أفضل: النفس أولاً ثم الدرجة والنبرة، والتدريب اليومي القصير الذي يغيّر الصوت فعلاً في أشهر.', ['Singing better is not one skill. It is breath, pitch, tone and the habit of listening, and they improve at different speeds. Most singers who feel stuck are working on tone while the breath is still shallow.', 'Start with the breath. A quiet breath taken low, without lifting the shoulders, gives the voice something to ride on. Practise it away from singing first: four counts in, four counts out, twice a day for a week.', 'Then pitch. Play a note on a piano or an app, sing it back, and record both. Being in tune is a listening skill before it is a vocal one, and the recording tells you what your ear inside your own head cannot.', 'Tone follows shape. A yawn-shaped throat, a relaxed jaw and a tongue that stays forward change the sound more than any amount of pushing. If the throat feels tight, the sound is being made in the wrong place.', 'Practise in short blocks. Fifteen minutes a day, with five on breath, five on one technical exercise and five on a song, beats an hour once a week, because the voice learns by repetition and rest.', 'Record every week. The same phrase, on the same phone, in the same room, is the only honest measure of change. Listen for one thing at a time rather than everything at once.', 'Sing songs that fit your voice today, not the ones you want to sing in a year. A song in the right key lets you work on technique; one that is too high turns every session into a fight.', 'If something hurts, stop. A tired voice at the end of a long day is normal. Pain, hoarseness that lasts more than a few days, or losing your voice after singing is not, and it is worth seeing a doctor.'], ['الغناء الأفضل ليس مهارة واحدة. هو نفس ودرجة ونبرة وعادة استماع، وكل منها يتحسن بسرعة مختلفة. ومعظم من يشعر أنه متوقف يعمل على النبرة ونفسه لا يزال سطحياً.', 'ابدأ بالنفس. نفس هادئ منخفض بلا رفع الكتفين يعطي الصوت ما يستند إليه. تدرّب عليه بعيداً عن الغناء أولاً: أربع عدّات شهيق وأربع زفير، مرتين يومياً لأسبوع.', 'ثم الدرجة. اعزف نغمة على بيانو أو تطبيق، وغنِّها، وسجّل الاثنين. الضبط مهارة استماع قبل أن يكون مهارة صوت، والتسجيل يخبرك بما لا تسمعه أذنك من داخل رأسك.', 'النبرة تتبع الشكل. حلق بشكل التثاؤب وفك مرتخٍ ولسان يبقى أماماً تغيّر الصوت أكثر من أي دفع. وإن كان الحلق مشدوداً فالصوت يُصنع في المكان الخطأ.', 'تدرّب في مقاطع قصيرة. خمس عشرة دقيقة يومياً، خمس للنفس وخمس لتمرين تقني وخمس لأغنية، أفضل من ساعة مرة في الأسبوع، لأن الصوت يتعلم بالتكرار والراحة.', 'سجّل كل أسبوع. العبارة نفسها، على الهاتف نفسه، في الغرفة نفسها، هي المقياس الصادق الوحيد للتغيّر. استمع لشيء واحد في المرة لا لكل شيء.', 'غنِّ أغاني تناسب صوتك اليوم، لا التي تريد غناءها بعد سنة. الأغنية في المقام المناسب تتيح لك العمل على التقنية، والمرتفعة جداً تجعل كل جلسة صراعاً.', 'إن آلمك شيء فتوقف. صوت متعب في نهاية يوم طويل طبيعي. أما الألم أو البحة التي تبقى أكثر من أيام قليلة أو فقدان الصوت بعد الغناء فليست طبيعية، ويستحق الأمر زيارة طبيب.'])
P["how-to-sing-better"]=ART["how-to-sing-better"]
_LB_SLUGS|={"piano-lessons-for-kids","voice-coaching-for-lecturers"}
_REL90={
"piano-lessons-for-kids":_rl([("piano-lessons-for-beginners","Piano lessons for beginners","دروس بيانو للمبتدئين"),("piano-teacher-cairo","Piano teacher in Cairo","مدرّس بيانو في القاهرة"),("how-to-practice-piano-for-beginners","How to practise piano for beginners","كيف تتدرب على البيانو للمبتدئين")]),
"voice-coaching-for-lecturers":_rl([("voice-coaching-for-teachers","Voice coaching for teachers","تدريب صوت للمعلمين"),("public-speaking-voice-coach","Public speaking voice coach","مدرب صوت للتحدث أمام الجمهور"),("voice-coaching-for-presenters","Voice coaching for presenters","تدريب صوت للمقدّمين")]),
"how-to-sing-better":_rl([("how-to-sing-in-tune","How to sing in tune","كيف تغني بشكل مضبوط"),("breathing-techniques-for-singers","Breathing techniques for singers","تقنيات التنفس للمغنين"),("how-to-practice-singing-every-day","How to practise singing every day","كيف تتدرّب على الغناء كل يوم")]),
}
_XL90={
"piano-lessons-for-beginners":(' · <a href="/piano-lessons-for-kids/">Piano lessons for kids</a>',' · <a href="/ar/piano-lessons-for-kids/">دروس بيانو للأطفال</a>',"piano-lessons-for-kids/"),
"piano-teacher-cairo":(' · <a href="/piano-lessons-for-kids/">Piano lessons for kids</a>',' · <a href="/ar/piano-lessons-for-kids/">دروس بيانو للأطفال</a>',"piano-lessons-for-kids/"),
"kids-piano-lessons-cairo":(' · <a href="/piano-lessons-for-kids/">Piano lessons for kids</a>',' · <a href="/ar/piano-lessons-for-kids/">دروس بيانو للأطفال</a>',"piano-lessons-for-kids/"),
"online-piano-lessons-for-kids":(' · <a href="/piano-lessons-for-kids/">Piano lessons for kids</a>',' · <a href="/ar/piano-lessons-for-kids/">دروس بيانو للأطفال</a>',"piano-lessons-for-kids/"),
"voice-coaching-for-teachers":(' · <a href="/voice-coaching-for-lecturers/">Voice coaching for lecturers</a>',' · <a href="/ar/voice-coaching-for-lecturers/">تدريب صوت للمحاضرين</a>',"voice-coaching-for-lecturers/"),
"public-speaking-voice-coach":(' · <a href="/voice-coaching-for-lecturers/">Voice coaching for lecturers</a>',' · <a href="/ar/voice-coaching-for-lecturers/">تدريب صوت للمحاضرين</a>',"voice-coaching-for-lecturers/"),
"voice-coaching-for-presenters":(' · <a href="/voice-coaching-for-lecturers/">Voice coaching for lecturers</a>',' · <a href="/ar/voice-coaching-for-lecturers/">تدريب صوت للمحاضرين</a>',"voice-coaching-for-lecturers/"),
"how-to-sing-in-tune":(' · <a href="/how-to-sing-better/">How to sing better</a>',' · <a href="/ar/how-to-sing-better/">كيف تغني أفضل</a>',"how-to-sing-better/"),
"breathing-techniques-for-singers":(' · <a href="/how-to-sing-better/">How to sing better</a>',' · <a href="/ar/how-to-sing-better/">كيف تغني أفضل</a>',"how-to-sing-better/"),
"how-to-practice-singing-every-day":(' · <a href="/how-to-sing-better/">How to sing better</a>',' · <a href="/ar/how-to-sing-better/">كيف تغني أفضل</a>',"how-to-sing-better/"),
"singing-lessons-for-beginners":(' · <a href="/how-to-sing-better/">How to sing better</a>',' · <a href="/ar/how-to-sing-better/">كيف تغني أفضل</a>',"how-to-sing-better/"),
"vocal-warm-up-routine-for-intermediate-singers":(' · <a href="/how-to-sing-better/">How to sing better</a>',' · <a href="/ar/how-to-sing-better/">كيف تغني أفضل</a>',"how-to-sing-better/"),
}
_pw90=_HW2.write
class _Cap90:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write90(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw90(s,t)
    cap=_Cap90(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw90(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s90=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629" in out)
    if _s90 in _REL90 and not _has:
        _en,_ar=_REL90[_s90]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s90 in _XL90 and _has and _XL90[_s90][2] not in out:
        _x=_XL90[_s90][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s90 in ("piano-lessons-for-kids","voice-coaching-for-lecturers"):
        import re as _re90
        out=_re90.sub(r"From \$20 per hour internationally[^<\x22]*", "Ask for the current rate when you book.", out)
        out=out.replace('من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.', "اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write90

# --- Batch 91 (2026-12-06): depth sections for the on-camera confidence guide and the register-transition guide ---
_POST91={
 "how-to-sound-confident-on-camera/index.html":{"secs":[
  ["Set the room before the voice","Soft surfaces behind and in front of you. A bare wall bounces your voice straight back into the microphone, and a room with a window behind you puts the camera against the light. Curtains, a rug and a sofa do more for how you sound than any microphone setting."],
  ["The first ten seconds carry the rest","Record the opening three times before you record the whole thing. The first sentence is where the breath is shallowest and the pitch highest. Once the opening is steady, the rest of the take usually follows, because your ear has heard what steady sounds like."],
  ["Reading a script without sounding read","Print the script large, with the line breaks where you want to breathe, and put it as close to the lens as you can. Then say each line to the lens rather than reading it off the page. If you have to look down, look down at a full stop, never in the middle of a phrase."],
  ["Dry mouth and shaking hands","Both are ordinary on camera. Water at room temperature, sipped before you start, helps the mouth. For the hands, hold something small or rest them on a surface, and let the breath out slowly before the first line. Trying to stop the shaking makes it worse; giving the body something else to do usually settles it."],
  ["When to stop and start again","Stop if you lose the thread of the sentence, if the pitch has climbed and stayed there, or if you have been speaking faster for the last thirty seconds. Do not stop for a small stumble: a pause and a clean repeat of the sentence edits out more easily than a restart, and it keeps the energy you had."],
  ["Practice that transfers","Record sixty seconds a day, on the same phone, in the same spot, saying something you would actually say. Watch one take a week, not all of them. The confidence people hear on camera is familiarity with their own recorded voice, and familiarity comes from repetitions, not from one good day."]]},
 "ar/how-to-sound-confident-on-camera/index.html":{"secs":[
  ["جهّز الغرفة قبل الصوت","أسطح طرية أمامك وخلفك. الجدار العاري يرد صوتك مباشرة إلى الميكروفون، والغرفة التي فيها نافذة خلفك تضع الكاميرا في مواجهة الضوء. والستائر والسجادة والأريكة تفعل لصوتك أكثر من أي إعداد في الميكروفون."],
  ["العشر ثوانٍ الأولى تحمل الباقي","سجّل الافتتاح ثلاث مرات قبل أن تسجّل كل شيء. الجملة الأولى هي حيث يكون النفس أضحل والدرجة أعلى. ومتى ثبت الافتتاح تبعته بقية التسجيلة عادة، لأن أذنك سمعت كيف يكون الثبات."],
  ["قراءة النص بلا صوت مقروء","اطبع النص بحجم كبير، مع فواصل الأسطر حيث تريد أن تأخذ نفساً، وضعه أقرب ما يمكن من العدسة. ثم قل كل سطر إلى العدسة بدل أن تقرأه من الورقة. وإن اضطررت للنظر إلى الأسفل فانظر عند نقطة، لا في وسط العبارة."],
  ["جفاف الفم وارتجاف اليدين","كلاهما طبيعي أمام الكاميرا. ماء بدرجة حرارة الغرفة، ترشفه قبل أن تبدأ، يساعد الفم. ولليدين، امسك شيئاً صغيراً أو ضعهما على سطح، وأخرج النفس ببطء قبل السطر الأول. ومحاولة إيقاف الارتجاف تزيده، وإعطاء الجسم شيئاً آخر يفعله يهدّئه عادة."],
  ["متى تتوقف وتبدأ من جديد","توقف إن فقدت خيط الجملة، أو إن صعدت الدرجة وبقيت عالية، أو إن كنت تتكلم أسرع خلال الثلاثين ثانية الأخيرة. ولا تتوقف لتعثر صغير: وقفة وإعادة نظيفة للجملة أسهل في المونتاج من البدء من جديد، وتحفظ الطاقة التي كانت معك."],
  ["تدريب ينقل الأثر","سجّل ستين ثانية يومياً، على الهاتف نفسه، في المكان نفسه، تقول شيئاً كنت ستقوله فعلاً. وشاهد تسجيلة واحدة في الأسبوع لا كلها. الثقة التي يسمعها الناس أمام الكاميرا هي الألفة بصوتك المسجَّل، والألفة تأتي من التكرار لا من يوم جيد واحد."]]},
 "mixed-voice-and-register-transitions/index.html":{"secs":[
  ["Find where your change actually happens","Before you practise smoothing it, find it. On a slow slide up on one comfortable vowel, listen for the note where the sound changes quality. Note it down, then check it on another day. Most singers find the change sits within a tone or two of the same place, which means the work can be aimed at those notes instead of the whole range."],
  ["Quiet first, then power","The transition is easiest to fix at low volume, where the throat is not being asked to do two things at once. Practise the slide softly until it is even, then add volume in small steps over several weeks. Adding power before the slide is even teaches the voice to push through the change instead of crossing it."],
  ["Change the vowel, not the effort","If the sound breaks on \"ah\", try the same slide on \"oo\" or \"ee\" first, where the shape holds the voice together. When that is smooth, open the vowel gradually toward \"ah\" in the same session. The vowel is a lever: it changes the shape of the throat without asking for more force."],
  ["Judge it across a week, not a session","A transition that feels smooth on Tuesday can feel like a wall on Thursday. That is normal: sleep, talking, cold rooms and a tired voice all move it. Record the same slide three times a week and compare the recordings, not the feeling in the moment."],
  ["What not to do when it cracks","Do not repeat the crack to prove it is there, do not push harder to get past it, and do not clear your throat to reset. Stop the slide, go back to a comfortable note, and finish the session lower. A crack repeated twenty times in a practice room becomes a habit the voice remembers on stage."],
  ["How long it takes","Weeks for the slide, months for the song. The slide is a controlled exercise where nothing else is happening; a song asks for the same coordination while you think about words, timing and expression. Expect the exercise to be smooth well before the repertoire is, and use the exercise as the warm-up for the song, not as a replacement."]]},
 "ar/mixed-voice-and-register-transitions/index.html":{"secs":[
  ["اعرف أين يحدث التغيّر فعلاً","قبل أن تتدرّب على تسهيله، اعرفه. في انزلاق بطيء صاعد على حرف مريح واحد، استمع إلى النغمة التي يتغيّر عندها لون الصوت. اكتبها، ثم تحقق منها في يوم آخر. وأغلب المغنين يجدون التغيّر في حدود درجة أو درجتين من الموضع نفسه، أي أن العمل يمكن أن يوجَّه إلى تلك النغمات لا إلى المدى كله."],
  ["الهدوء أولاً ثم القوة","تسهيل الانتقال أسهل في الشدة المنخفضة، حيث لا يُطلب من الحلق أمران في وقت واحد. تدرّب على الانزلاق بهدوء حتى يتساوى، ثم أضف الشدة بخطوات صغيرة على مدى أسابيع. وإضافة القوة قبل تساوي الانزلاق تعلّم الصوت أن يدفع عبر التغيّر بدل أن يعبره."],
  ["غيّر الحرف لا المجهود","إن انكسر الصوت على \"آ\" فجرّب الانزلاق نفسه على \"أو\" أو \"إي\" أولاً، حيث يحفظ الشكل الصوت متماسكاً. ومتى صار سلساً، افتح الحرف تدريجياً نحو \"آ\" في الجلسة نفسها. الحرف رافعة: يغيّر شكل الحلق بلا طلب قوة إضافية."],
  ["احكم عليه على مدى أسبوع لا جلسة","الانتقال الذي يبدو سلساً الثلاثاء قد يبدو جداراً الخميس. هذا طبيعي: النوم والكلام والغرف الباردة وصوت متعب كلها تحرّكه. سجّل الانزلاق نفسه ثلاث مرات في الأسبوع وقارن التسجيلات، لا الإحساس في اللحظة."],
  ["ما لا تفعله حين ينكسر","لا تعد الكسرة لتثبت أنها موجودة، ولا تدفع أقوى لتتجاوزها، ولا تنحنح لإعادة الضبط. أوقف الانزلاق، وارجع إلى نغمة مريحة، وأنهِ الجلسة أخفض. والكسرة المكررة عشرين مرة في غرفة التدريب تصير عادة يتذكرها الصوت على المسرح."],
  ["كم يستغرق","أسابيع للانزلاق، وأشهر للأغنية. الانزلاق تمرين مضبوط لا يحدث فيه شيء آخر، أما الأغنية فتطلب التناسق نفسه وأنت تفكر في الكلمات والإيقاع والتعبير. توقّع أن يصير التمرين سلساً قبل الريبرتوار بوقت، واستخدم التمرين تسخيناً للأغنية لا بديلاً عنها."]]},
}
_POST84.update(_POST91)

# --- Batch 92 (2026-12-06): new pages online-piano-lessons-for-beginners and online-oud-lessons-for-beginners, guide how-to-prepare-for-a-recording-session ---
P["online-piano-lessons-for-beginners"]=('Online Piano Lessons for Beginners', 'دروس بيانو أونلاين للمبتدئين', 'Online piano lessons for beginners: first notes, both hands, and a first piece you can play, from home', 'دروس بيانو أونلاين للمبتدئين: أول النغمات وكلتا اليدين وقطعة أولى تعزفها من البيت', 'Online piano lessons for beginners start at the keyboard: finding notes, a steady pulse, and a short piece with both hands in the first weeks. One-to-one lessons from home, on a keyboard or an upright, in Arabic or English.', 'دروس البيانو الأونلاين للمبتدئين تبدأ عند الكيبورد: إيجاد النغمات، ونبض ثابت، وقطعة قصيرة بكلتا اليدين في الأسابيع الأولى. دروس فردية من البيت، على كيبورد أو بيانو عمودي، بالعربية أو الإنجليزية.', ['A keyboard with 61 keys and touch sensitivity is enough to start. You do not need a piano in the room to learn the first months of piano playing.', 'The first lesson is about the geography of the instrument: where the notes are, how the hands sit, and how to find a note without looking down.', 'Reading starts in the first weeks, in small doses. A few notes on the staff, played with the right hand, is enough to make the first piece feel like music rather than an exercise.', 'Both hands come together early. A simple left-hand pattern under a right-hand melody is what makes a beginner sound like a pianist, and it can arrive within a month.', 'Lessons are one-to-one and online, so the camera angle matters: one view from the side for the hands and one from above for the keys. Moha sets this up in the first lesson.', 'Every lesson ends with one thing to practise and a way to practise it. Ten minutes a day is enough at the start; the habit matters more than the length.', 'Moha has 10 years of teaching experience. Ask for availability and the current rate when you book.'], ['يكفي كيبورد بـ 61 مفتاحاً وحساسية للضغط للبدء. لا تحتاج بيانو في الغرفة لتتعلم الأشهر الأولى من العزف.', 'الدرس الأول عن جغرافيا الآلة: أين النغمات، وكيف تجلس اليدان، وكيف تجد نغمة بلا أن تنظر إلى الأسفل.', 'القراءة تبدأ في الأسابيع الأولى بجرعات صغيرة. نغمات قليلة على المدرج تُعزف باليد اليمنى تكفي لتبدو القطعة الأولى موسيقى لا تمريناً.', 'اليدان تلتقيان مبكراً. نمط بسيط باليد اليسرى تحت لحن باليمنى هو ما يجعل المبتدئ يبدو عازف بيانو، ويمكن أن يأتي في غضون شهر.', 'الدروس فردية وأونلاين، فزاوية الكاميرا مهمة: منظر جانبي لليدين ومنظر من الأعلى للمفاتيح. ويضبطها محمد ناصر في الدرس الأول.', 'كل درس ينتهي بشيء واحد تتدرّب عليه وبطريقة تتدرّب بها. عشر دقائق يومياً تكفي في البداية، والعادة أهم من المدة.', 'لدى محمد ناصر 10 سنوات من خبرة التدريس. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
P["online-oud-lessons-for-beginners"]=('Online Oud Lessons for Beginners', 'دروس عود أونلاين للمبتدئين', 'Online oud lessons for beginners: holding the risha, first notes, tuning by ear and a simple taqsim', 'دروس عود أونلاين للمبتدئين: حمل الريشة وأول النغمات والضبط بالأذن وتقسيم بسيط', 'Online oud lessons for beginners start with the risha and the first notes, then tuning by ear and a short taqsim in one maqam. One-to-one lessons from home, on your own oud, in Arabic or English.', 'دروس العود الأونلاين للمبتدئين تبدأ بالريشة وأول النغمات، ثم الضبط بالأذن وتقسيم قصير في مقام واحد. دروس فردية من البيت، على عودك، بالعربية أو الإنجليزية.', ['Beginners start with the risha: how to hold it, how much of it touches the string, and how the wrist moves. Most of the sound a beginner gets comes from the right hand, not the left.', 'The first notes come on open strings and the first position. You learn where the notes of one maqam sit on the neck before you try to play a whole piece.', 'Tuning by ear starts in the first weeks. A tuner gets you close, but the ear is what keeps the maqam in tune while you play, so both are taught together.', 'A short taqsim in one maqam is the first goal. Four or five phrases, played slowly and in tune, sound more like oud music than a fast piece played badly.', 'The left hand learns the ornaments later. Slides and grace notes are added once the basic notes of the maqam are steady, because they only sound right on top of a steady note.', 'Lessons are one-to-one and online, so the camera shows the right hand and the neck. A phone on a stand at the height of the strings is enough to start.', 'Moha has 10 years of teaching experience and teaches oud in Arabic and English. Ask for availability and the current rate when you book.'], ['يبدأ المبتدئ بالريشة: كيف يحملها، وكم جزء منها يلامس الوتر، وكيف تتحرك الرسغ. ومعظم الصوت الذي يحصل عليه المبتدئ يأتي من اليد اليمنى لا اليسرى.', 'أول النغمات تأتي على الأوتار المفتوحة والوضع الأول. تتعلم أين تقع نغمات مقام واحد على الرقبة قبل أن تحاول عزف قطعة كاملة.', 'الضبط بالأذن يبدأ في الأسابيع الأولى. الضابط يقربك، لكن الأذن هي التي تحفظ المقام مضبوطاً أثناء العزف، فالتعليم يجمع الاثنين.', 'تقسيم قصير في مقام واحد هو الهدف الأول. أربع أو خمس عبارات، تُعزف ببطء وضبط، تبدو موسيقى عود أكثر من قطعة سريعة تُعزف بسوء.', 'اليد اليسرى تتعلم الزخارف لاحقاً. الانزلاقات والنغمات الزخرفية تُضاف متى ثبتت نغمات المقام الأساسية، لأنها لا تبدو صحيحة إلا فوق نغمة ثابتة.', 'الدروس فردية وأونلاين، فالكاميرا تُظهر اليد اليمنى والرقبة. وهاتف على حامل في ارتفاع الأوتار يكفي للبدء.', 'لدى محمد ناصر 10 سنوات من خبرة التدريس ويدرّس العود بالعربية والإنجليزية. اسأل عن المواعيد المتاحة وعن السعر الحالي عند الحجز.'])
ART["how-to-prepare-for-a-recording-session"]=('How to Prepare for a Recording Session', 'كيف تستعد لجلسة تسجيل', 'How to prepare for a recording session', 'كيف تستعد لجلسة تسجيل', 'How to prepare for a recording session: the week before, the day of, and how to sing a take that an engineer can use.', 'كيف تستعد لجلسة تسجيل: الأسبوع الذي قبلها، ويومها، وكيف تغني تسجيلة يستطيع مهندس الصوت استخدامها.', ['A recording session is a performance with a deadline, not a rehearsal. What you can sing once, cold, in a studio matters more than what you can sing after an hour of warming up.', 'Start a week out. Sing the song once a day at performance level, at the same time of day as the session if you can, and stop while it still feels good. Do not add new repertoire in the last week.', 'Sleep beats practice in the final two days. A tired voice on the day sounds thinner and goes flat at the ends of phrases, and no amount of warming up repairs it.', 'On the day, warm up for ten minutes and then rest. Arrive with the voice ready, not tired; singing the whole song in the car on the way is the most common way to arrive flat.', 'Bring the song learned properly: the words from memory, the arrangement known, and the key decided in advance. Studios charge by the hour, and deciding the key in the room costs takes.', 'Sing the first take as if it were the only one. Engineers keep the first take more often than singers expect, and it is usually the one with the most energy and the least self-consciousness.', 'Ask for the room to be right before you start: the headphones at a level where you can hear yourself without pushing, water at room temperature, and a short test recording to check the balance.', 'Listen back without defending yourself. Note one thing to change per take, not five, and stop while the voice is still fresh enough to give the last take the same energy as the first.'], ['جلسة التسجيل أداء له موعد نهائي لا بروفة. وما تستطيع غناءه مرة واحدة بلا تسخين في الاستوديو أهم مما تستطيع غناءه بعد ساعة تسخين.', 'ابدأ قبل أسبوع. غنِّ الأغنية مرة يومياً بمستوى الأداء، وفي الوقت نفسه من اليوم الذي ستسجل فيه إن أمكن، وتوقف وهي لا تزال جيدة. ولا تضف ريبرتواراً جديداً في الأسبوع الأخير.', 'النوم يتغلب على التدريب في اليومين الأخيرين. الصوت المتعب يومها يبدو أنحف ويخفت في نهايات العبارات، ولا تسخين يصلح ذلك.', 'في اليوم، سخّن عشر دقائق ثم استرح. اوصل وصوتك جاهز لا متعب؛ وغناء الأغنية كاملة في السيارة في الطريق أكثر طريقة تجعلك تصل غير مضبوط.', 'أحضر الأغنية متعلمة جيداً: الكلمات من الذاكرة، والتوزيع معروف، والمقام محدَّد مسبقاً. الاستوديوهات تحسب بالساعة، وتحديد المقام في الغرفة يستهلك تسجيلات.', 'غنِّ التسجيلة الأولى كأنها الوحيدة. المهندسون يحتفظون بالتسجيلة الأولى أكثر مما يتوقع المغنون، وهي عادة الأكثر طاقة والأقل تكلفاً.', 'اطلب أن تكون الغرفة مناسبة قبل أن تبدأ: السماعات بمستوى تسمع فيه نفسك بلا دفع، وماء بدرجة حرارة الغرفة، وتسجيل تجريبي قصير للتحقق من التوازن.', 'استمع بلا دفاع عن نفسك. لاحظ شيئاً واحداً تغيّره في كل تسجيلة لا خمسة، وتوقف وصوتك لا يزال نديّاً بما يكفي ليعطي التسجيلة الأخيرة طاقة الأولى.'])
P["how-to-prepare-for-a-recording-session"]=ART["how-to-prepare-for-a-recording-session"]
_LB_SLUGS|={"online-piano-lessons-for-beginners","online-oud-lessons-for-beginners"}
_REL92={
"online-piano-lessons-for-beginners":_rl([("piano-lessons-for-beginners","Piano lessons for beginners","دروس بيانو للمبتدئين"),("online-piano-lessons","Online piano lessons","دروس بيانو أونلاين"),("how-to-practice-piano-for-beginners","How to practise piano for beginners","كيف تتدرب على البيانو للمبتدئين")]),
"online-oud-lessons-for-beginners":_rl([("oud-lessons-for-beginners","Oud lessons for beginners","دروس عود للمبتدئين"),("online-oud-lessons","Online oud lessons","دروس عود أونلاين"),("how-to-tune-an-oud","How to tune an oud","كيف تضبط العود")]),
"how-to-prepare-for-a-recording-session":_rl([("how-to-record-your-singing-at-home","How to record your singing at home","كيف تسجّل غناءك في البيت"),("voice-over-training","Voice-over training","تدريب التعليق الصوتي"),("how-to-sing-with-a-microphone","How to sing with a microphone","كيف تغني بالميكروفون")]),
}
_XL92={
"piano-lessons-for-beginners":(' · <a href="/online-piano-lessons-for-beginners/">Online piano lessons for beginners</a>',' · <a href="/ar/online-piano-lessons-for-beginners/">دروس بيانو أونلاين للمبتدئين</a>',"online-piano-lessons-for-beginners/"),
"online-piano-lessons":(' · <a href="/online-piano-lessons-for-beginners/">Online piano lessons for beginners</a>',' · <a href="/ar/online-piano-lessons-for-beginners/">دروس بيانو أونلاين للمبتدئين</a>',"online-piano-lessons-for-beginners/"),
"how-to-practice-piano-for-beginners":(' · <a href="/online-piano-lessons-for-beginners/">Online piano lessons for beginners</a>',' · <a href="/ar/online-piano-lessons-for-beginners/">دروس بيانو أونلاين للمبتدئين</a>',"online-piano-lessons-for-beginners/"),
"learn-piano-online-for-beginners":(' · <a href="/online-piano-lessons-for-beginners/">Online piano lessons for beginners</a>',' · <a href="/ar/online-piano-lessons-for-beginners/">دروس بيانو أونلاين للمبتدئين</a>',"online-piano-lessons-for-beginners/"),
"oud-lessons-for-beginners":(' · <a href="/online-oud-lessons-for-beginners/">Online oud lessons for beginners</a>',' · <a href="/ar/online-oud-lessons-for-beginners/">دروس عود أونلاين للمبتدئين</a>',"online-oud-lessons-for-beginners/"),
"online-oud-lessons":(' · <a href="/online-oud-lessons-for-beginners/">Online oud lessons for beginners</a>',' · <a href="/ar/online-oud-lessons-for-beginners/">دروس عود أونلاين للمبتدئين</a>',"online-oud-lessons-for-beginners/"),
"how-to-tune-an-oud":(' · <a href="/online-oud-lessons-for-beginners/">Online oud lessons for beginners</a>',' · <a href="/ar/online-oud-lessons-for-beginners/">دروس عود أونلاين للمبتدئين</a>',"online-oud-lessons-for-beginners/"),
"how-to-choose-an-oud-for-beginners":(' · <a href="/online-oud-lessons-for-beginners/">Online oud lessons for beginners</a>',' · <a href="/ar/online-oud-lessons-for-beginners/">دروس عود أونلاين للمبتدئين</a>',"online-oud-lessons-for-beginners/"),
"how-to-record-your-singing-at-home":(' · <a href="/how-to-prepare-for-a-recording-session/">How to prepare for a recording session</a>',' · <a href="/ar/how-to-prepare-for-a-recording-session/">كيف تستعد لجلسة تسجيل</a>',"how-to-prepare-for-a-recording-session/"),
"voice-over-training":(' · <a href="/how-to-prepare-for-a-recording-session/">How to prepare for a recording session</a>',' · <a href="/ar/how-to-prepare-for-a-recording-session/">كيف تستعد لجلسة تسجيل</a>',"how-to-prepare-for-a-recording-session/"),
"how-to-sing-with-a-microphone":(' · <a href="/how-to-prepare-for-a-recording-session/">How to prepare for a recording session</a>',' · <a href="/ar/how-to-prepare-for-a-recording-session/">كيف تستعد لجلسة تسجيل</a>',"how-to-prepare-for-a-recording-session/"),
"how-to-practise-singing-without-a-teacher":(' · <a href="/how-to-prepare-for-a-recording-session/">How to prepare for a recording session</a>',' · <a href="/ar/how-to-prepare-for-a-recording-session/">كيف تستعد لجلسة تسجيل</a>',"how-to-prepare-for-a-recording-session/"),
}
_pw92=_HW2.write
class _Cap92:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write92(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw92(s,t)
    cap=_Cap92(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw92(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s92=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629" in out)
    if _s92 in _REL92 and not _has:
        _en,_ar=_REL92[_s92]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s92 in _XL92 and _has and _XL92[_s92][2] not in out:
        _x=_XL92[_s92][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("\u0635\u0641\u062d\u0627\u062a \u0630\u0627\u062a \u0635\u0644\u0629")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s92 in ("online-piano-lessons-for-beginners","online-oud-lessons-for-beginners"):
        import re as _re92
        out=_re92.sub(r"From \$20 per hour internationally[^<\x22]*", "Ask for the current rate when you book.", out)
        out=out.replace('من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.', "اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write92

# --- Batch 92b: gen7.py has reached the web-editor size limit; later batches go in gen8.py ---
try:
    exec(open("gen8.py",encoding="utf-8").read())
except FileNotFoundError:
    pass

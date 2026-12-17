def _ins_once(out, chunk):
    """Insert a block once. A page can be written twice in one run (a later pass
    re-reads the built page and adds to it), so without this guard the same
    sections get emitted twice on those pages."""
    if not chunk or chunk in out:
        return out
    return out.replace('<p class="cta">', chunk + '<p class="cta">', 1)

# --- Batch 33: tarab and mawwal singing + music theory for singers + how to sing a mawwal guide (2026-12-03) ---
P["tarab-and-mawwal-singing"]=("Tarab and Mawwal Singing","الغناء بالطرب والموال","Tarab and mawwal singing: the Arabic vocal tradition","الغناء بالطرب والموال: تقليد الغناء العربي",
 "Tarab and mawwal singing: what tarab asks of a singer, how a mawwal is built from one line, and the ornament that is learned by ear.",
 "الغناء بالطرب والموال: ما يطلبه الطرب من المغني، وكيف يُبنى الموال من سطر واحد، والزخرفة التي تُتعلم بالسمع.",
 ["Tarab is the state a listener enters when the singing stops being background. It is not a volume and it is not a technique; it is what happens when a singer stays with a phrase long enough for the room to stop talking.",
  "A mawwal is the clearest place to learn it. A mawwal is a solo vocal improvisation, usually in one maqam, often sung before a song or between its verses. The singer chooses the length, the words are usually colloquial, and the same line comes back several times with a different ornament each time.",
  "The ornament is the whole art and it is learned by ear. The turns, the slides and the small hesitations around a note are not written down, and a singer who learns them from a description sounds like someone reading a description. Copy short phrases from recordings, slowly, and then sing them without the recording.",
  "One maqam holds a mawwal together. Before ornament there is a home note, and the phrase has to end somewhere the ear accepts as finished. Rast, Bayati, Saba and Hijaz carry most of the mawwal repertoire, and each one has a character that the words are chosen to fit.",
  "Breath is the practical limit. Tarab needs long lines, and a mawwal has no bar lines to tell a singer where to breathe, so the breaths are planned by meaning: at the end of a phrase, never inside a word, and never twice in the same place.",
  "The singer leads and the player follows. With an oud or a backing, the singer sets the tempo of each line, and a player who pushes the tempo takes the tarab out of the room. That is why a mawwal is usually rehearsed as a shape rather than as a fixed arrangement.",
  "The usual mistakes are Western ones: too much vibrato on every sustained note, ornament on every note until the line disappears, rushing the tempo because silence feels like a mistake, and singing volume instead of the phrase. Restraint is what makes the ornaments audible.",
  "Lessons work on one line at a time: hear it, sing it plainly, then add one ornament per repetition, then move the same line into a second maqam. Moha teaches this online or in person in Cairo by arrangement, in Arabic or English, and has 10 years of teaching experience with a Bachelor of Music Education from Helwan University (2020)."],
 ["الطرب هو الحالة التي يدخلها المستمع حين يتوقف الغناء عن أن يكون خلفية. وهو ليس صوتاً عالياً ولا تقنية؛ بل ما يحدث حين يبقى المغني مع الجملة مدة تكفي ليصمت المكان.",
  "والموال أوضح مكان لتعلمه. الموال ارتجال صوتي منفرد، في مقام واحد عادةً، يُغنى قبل الأغنية أو بين مقاطعها. والمغني يختار طوله، وكلماته عامية عادةً، والسطر نفسه يعود عدة مرات بزخرفة مختلفة في كل مرة.",
  "الزخرفة هي الفن كله وتُتعلم بالسمع. اللفتات والانزلاقات والوقفات الصغيرة حول النغمة لا تُكتب، ومن يتعلمها من وصف يبدو كمن يقرأ وصفاً. انقل جملاً قصيرة من التسجيلات، ببطء، ثم غنِّها دون التسجيل.",
  "مقام واحد يمسك الموال متماسكاً. قبل الزخرفة هناك نغمة بيت، والجملة يجب أن تنتهي حيث تقبل الأذن الانتهاء. والراست والبياتي والصبا والحجاز تحمل معظم ريبرتوار الموال، ولكل منها طابع تُختار الكلمات لتناسبه.",
  "النفس هو الحد العملي. الطرب يحتاج جملاً طويلة، والموال لا مازورات فيه تدل المغني على موضع النفس، فتُخطط الأنفاس بالمعنى: في نهاية الجملة، ولا داخل كلمة أبداً، ولا مرتين في الموضع نفسه.",
  "المغني يقود والعازف يتبع. مع العود أو التخت يحدد المغني سرعة كل سطر، والعازف الذي يدفع الإيقاع يُخرج الطرب من المكان. ولهذا يُتمرن الموال كشكل لا كترتيب ثابت.",
  "الأخطاء المعتادة غربية: فبراتو كثير على كل نغمة ممتدة، وزخرفة على كل نغمة حتى يختفي السطر، واستعجال الإيقاع لأن الصمت يبدو خطأً، وغناء الحجم بدل الجملة. والاقتصاد هو ما يجعل الزخرفة مسموعة.",
  "الدروس تعمل على سطر واحد في المرة: اسمعه، وغنِّه بسيطاً، ثم أضف زخرفة في كل إعادة، ثم انقل السطر نفسه إلى مقام ثانٍ. ويدرّس محمد ناصر ذلك أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، ولديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)."])
P["music-theory-for-singers"]=("Music Theory for Singers","النظرية الموسيقية للمغنين","Music theory for singers: what actually helps a voice","النظرية الموسيقية للمغنين: ما يفيد الصوت فعلاً",
 "Music theory for singers: intervals, keys, transposition and chord tones, and what a singer can skip without losing anything.",
 "النظرية الموسيقية للمغنين: المسافات والمقامات والنقل ونغمات الكورد، وما يستطيع المغني تجاوزه دون أن يخسر شيئاً.",
 ["A singer does not need theory to sing well, and a singer with a little theory works faster. The useful part is small: intervals by ear and by name, what a key is, what the numbers of a scale mean, and which note in a chord a melody can sit on.",
  "Intervals come first because they are what a singer actually manipulates. A third, a fifth and an octave sound different and behave differently, and a singer who can name what they hear can learn a melody from a single hearing instead of twenty.",
  "A key is a home note plus a set of notes that sound settled around it. Singers change keys constantly, and the reason is practical: a song written for one voice can sit too high or too low for another, and moving the whole song keeps it the same song.",
  "The numbers of the scale are the shortest useful language a singer can learn. Calling the notes 1 to 7 makes a melody easy to transpose, easy to harmonise and easy to discuss with a pianist, and it is how singers talk to accompanists in a rehearsal when there is no time to write anything down.",
  "Chord tones are where a melody rests. The third and the fifth of a chord are stable places for a sustained note, and the notes between them are the ones that want to move. That single idea explains why some notes in a song feel like arrivals and others feel like passing.",
  "What a singer can skip for a long time: four-part harmony, counterpoint, score reading at speed, and the whole apparatus of written analysis. None of it makes a voice better, and all of it is easier to learn once the ear already knows what the words mean.",
  "Theory and maqam are two systems in one head, and they fit better than they look. The neutral intervals of Arabic music have no Western name, which is exactly why a singer needs the Arabic system to name what they hear, and the Western one to talk to a pianist.",
  "The work is done at the instrument and by ear rather than on paper: name the interval you hear, sing the numbers of a scale, find the third and fifth of any note. Moha teaches theory alongside voice, piano, oud and guitar, online or in person in Cairo by arrangement, in Arabic or English."],
 ["المغني لا يحتاج النظرية ليغني جيداً، والمغني الذي يعرف قليلاً منها يعمل أسرع. والجزء المفيد صغير: المسافات بالسمع وبالاسم، وما هو المقام، وماذا تعني أرقام السلم، وعلى أي نغمة في الكورد تستقر الجملة.",
  "المسافات أولاً لأنها ما يتعامل معه المغني فعلاً. الثالثة والخامسة والأوكتاف تبدو مختلفة وتتصرف بشكل مختلف، ومن يستطيع تسمية ما يسمعه يتعلم لحناً من سماع واحد لا من عشرين.",
  "المقام هو نغمة بيت مع مجموعة نغمات تبدو مستقرة حولها. والمغنون يغيرون المقام باستمرار، والسبب عملي: أغنية كُتبت لصوت قد تكون عالية أو منخفضة جداً لصوت آخر، ونقل الأغنية كلها يحفظها أغنية واحدة.",
  "أرقام السلم أقصر لغة مفيدة يتعلمها المغني. تسمية النغمات من 1 إلى 7 تجعل اللحن سهل النقل وسهل المزج وسهل النقاش مع عازف البيانو، وهي طريقة حديث المغنين مع العازفين في بروفة لا وقت فيها للكتابة.",
  "نغمات الكورد هي حيث تستريح الجملة. الثالثة والخامسة في الكورد موضعان مستقران لنغمة ممتدة، والنغمات بينهما هي التي تريد الحركة. وهذه الفكرة وحدها تفسر لماذا تبدو بعض النغمات وصولاً وأخرى مروراً.",
  "ما يستطيع المغني تجاوزه طويلاً: الهارموني الرباعي، والكونتربوينت، وقراءة الحزمة بسرعة، وجهاز التحليل المكتوب كله. لا شيء منه يجعل الصوت أفضل، وكله أسهل تعلماً حين تعرف الأذن معنى الكلمات.",
  "النظرية والمقام نظامان في رأس واحد، ويتناسبان أكثر مما يبدوان. المسافات المحايدة في الموسيقى العربية بلا اسم غربي، ولهذا يحتاج المغني النظام العربي ليسمي ما يسمع، والغربي ليتحدث مع عازف البيانو.",
  "العمل يجري على الآلة وبالسمع لا على الورق: سمِّ المسافة التي تسمعها، وغنِّ أرقام السلم، وجد الثالثة والخامسة لأي نغمة. ويدرّس محمد ناصر النظرية مع الغناء والبيانو والعود والجيتار، أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية."])
ART["how-to-sing-a-mawwal"]=("How to Sing a Mawwal","كيف تغني موالاً","How to sing a mawwal","كيف تغني موالاً",
 "How to sing a mawwal: choosing the maqam, singing the first line plainly, adding one ornament per repetition, and where to breathe.",
 "كيف تغني موالاً: اختيار المقام، وغناء السطر الأول بسيطاً، وإضافة زخرفة في كل إعادة، وأين تأخذ نفسك.",
 ["A mawwal is one line of words, sung alone, in one maqam, and repeated with a different ornament each time. Everything about singing it well follows from that shape: one line, one maqam, one ornament at a time.",
  "Choose the maqam before the words. Sing the home note and stay on it until it is boring, then sing the first line of the mawwal ending on that note. If the ending does not feel finished, the maqam is wrong for the words, and no amount of ornament will fix it.",
  "Sing the first statement plainly. No turns, no slides, no decoration: the listener has to understand the words once before the ornament can mean anything. Most mawwals that fail fail here, with a first line that is already covered in ornament.",
  "Then repeat the line and add one ornament, in one place. The second statement is where the first turn goes, usually at the end of the phrase rather than in the middle. The third repetition can add a second, and by then the shape of the mawwal is set.",
  "Vary the ending rather than the beginning. A phrase that starts differently every time sounds like someone searching; a phrase that starts the same and ends somewhere new sounds like someone thinking.",
  "Breathe at the end of phrases, never inside a word. A mawwal has no bar lines to plan around, so mark the breaths by meaning before singing it, and keep one breath in reserve for the last line, which is the one that has to arrive.",
  "End by coming home. Slow down, land on the home note, and stop. A flourish at the end of a mawwal is the one ornament that almost never helps, because the listener has already been given the ending they wanted.",
  "Practise one line for a week rather than five lines once: sing it in Bayati, then move the same line to Rast, and record both. Listening back is where rushing becomes audible, and rushing is what removes tarab from a mawwal faster than any wrong note."],
 ["الموال سطر واحد من الكلمات، يُغنى منفرداً، في مقام واحد، ويعود بزخرفة مختلفة في كل مرة. وكل ما يجعل غناءه جيداً يتبع هذا الشكل: سطر واحد، ومقام واحد، وزخرفة واحدة في المرة.",
  "اختر المقام قبل الكلمات. غنِّ نغمة البيت وابقَ عليها حتى تملّ، ثم غنِّ سطر الموال الأول منتهياً على تلك النغمة. وإن لم يبدُ الانتهاء مكتملاً، فالمقام غير مناسب للكلمات، ولا زخرفة تصلح ذلك.",
  "غنِّ الإلقاء الأول بسيطاً. لا لفتات ولا انزلاقات ولا زخرفة: على المستمع أن يفهم الكلمات مرة قبل أن تعني الزخرفة شيئاً. ومعظم المواويل التي تفشل تفشل هنا، بسطر أول مغطى بالزخرفة أصلاً.",
  "ثم أعد السطر وأضف زخرفة واحدة في موضع واحد. الإعادة الثانية هي موضع اللفتة الأولى، في نهاية الجملة عادةً لا في وسطها. والإعادة الثالثة تضيف ثانية، وحينها يكون شكل الموال قد استقر.",
  "نوّع النهاية لا البداية. الجملة التي تبدأ مختلفة كل مرة تبدو كمن يبحث؛ والجملة التي تبدأ بالشيء نفسه وتنتهي في مكان جديد تبدو كمن يفكر.",
  "خذ نفسك في نهاية الجمل، ولا داخل كلمة أبداً. الموال لا مازورات فيه للتخطيط، فحدد الأنفاس بالمعنى قبل الغناء، واحفظ نفساً للاحتياط في السطر الأخير، فهو الذي يجب أن يصل.",
  "أنهِ بالعودة إلى البيت. أبطئ، واستقر على نغمة البيت، وتوقف. والزخرفة في نهاية الموال هي الزخرفة التي لا تساعد تقريباً أبداً، لأن المستمع أخذ النهاية التي أرادها بالفعل.",
  "تدرّب على سطر واحد أسبوعاً لا على خمسة أسطر مرة: غنِّه في البياتي، ثم انقل السطر نفسه إلى الراست، وسجّل الاثنين. والسماع مرة أخرى هو حيث يصبح الاستعجال مسموعاً، والاستعجال هو ما يزيل الطرب من الموال أسرع من أي نغمة خاطئة."])
P["how-to-sing-a-mawwal"]=ART["how-to-sing-a-mawwal"]
_LB_SLUGS|={"tarab-and-mawwal-singing","music-theory-for-singers"}
_REL33={
"tarab-and-mawwal-singing":('<p>Related: <a href="/how-to-sing-a-mawwal/">How to sing a mawwal</a> · <a href="/maqam-basics-for-beginners/">Maqam basics</a> · <a href="/arabic-diction-for-singers/">Arabic diction for singers</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-a-mawwal/">كيف تغني موالاً</a> · <a href="/ar/maqam-basics-for-beginners/">أساسيات المقام</a> · <a href="/ar/arabic-diction-for-singers/">الإلقاء العربي للمغنين</a></p>'),
"music-theory-for-singers":('<p>Related: <a href="/music-theory/">Music theory lessons</a> · <a href="/ear-training-for-singers/">Ear training for singers</a> · <a href="/intervals-and-chord-function-for-intermediate-musicians/">Intervals and chord function</a></p>','<p>صفحات ذات صلة: <a href="/ar/music-theory/">دروس النظرية الموسيقية</a> · <a href="/ar/ear-training-for-singers/">التدريب السمعي للمغنين</a> · <a href="/ar/intervals-and-chord-function-for-intermediate-musicians/">المسافات ووظيفة الكورد</a></p>'),
"how-to-sing-a-mawwal":('<p>Related: <a href="/tarab-and-mawwal-singing/">Tarab and mawwal singing</a> · <a href="/rast-and-bayati-for-singers-and-oud-players/">Rast and Bayati</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/tarab-and-mawwal-singing/">الغناء بالطرب والموال</a> · <a href="/ar/rast-and-bayati-for-singers-and-oud-players/">راست وبياتي</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"maqam-basics-for-beginners":('<p>Related: <a href="/tarab-and-mawwal-singing/">Tarab and mawwal singing</a> · <a href="/online-maqam-lessons/">Online maqam lessons</a> · <a href="/ear-training-maqam-intervals-for-oud-and-voice/">Maqam intervals by ear</a></p>','<p>صفحات ذات صلة: <a href="/ar/tarab-and-mawwal-singing/">الغناء بالطرب والموال</a> · <a href="/ar/online-maqam-lessons/">دروس مقام أونلاين</a> · <a href="/ar/ear-training-maqam-intervals-for-oud-and-voice/">مسافات المقام بالسمع</a></p>'),
"music-theory":('<p>Related: <a href="/music-theory-for-singers/">Music theory for singers</a> · <a href="/music-theory-basics/">Theory basics</a> · <a href="/online-music-theory-lessons/">Online theory lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/music-theory-for-singers/">النظرية الموسيقية للمغنين</a> · <a href="/ar/music-theory-basics/">أساسيات النظرية</a> · <a href="/ar/online-music-theory-lessons/">دروس نظرية أونلاين</a></p>'),
"rast-and-bayati-for-singers-and-oud-players":('<p>Related: <a href="/how-to-sing-a-mawwal/">How to sing a mawwal</a> · <a href="/tarab-and-mawwal-singing/">Tarab and mawwal singing</a> · <a href="/maqam-basics-for-beginners/">Maqam basics</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-a-mawwal/">كيف تغني موالاً</a> · <a href="/ar/tarab-and-mawwal-singing/">الغناء بالطرب والموال</a> · <a href="/ar/maqam-basics-for-beginners/">أساسيات المقام</a></p>'),
"arabic-diction-for-singers":('<p>Related: <a href="/tarab-and-mawwal-singing/">Tarab and mawwal singing</a> · <a href="/how-to-sing-a-mawwal/">How to sing a mawwal</a> · <a href="/arabic-vocal-coach/">Arabic vocal coach</a></p>','<p>صفحات ذات صلة: <a href="/ar/tarab-and-mawwal-singing/">الغناء بالطرب والموال</a> · <a href="/ar/how-to-sing-a-mawwal/">كيف تغني موالاً</a> · <a href="/ar/arabic-vocal-coach/">مدرب صوت عربي</a></p>')}
_pw33=_HW2.write
class _Cap33:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write33(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw33(s,t)
    cap=_Cap33(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw33(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s21=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s21 in _REL33 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL33[_s21]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s21 in ("tarab-and-mawwal-singing","music-theory-for-singers"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write33


# --- Depth edit 34: stage-fright guide + sight-singing guide get real sections (2026-12-03) ---
_DEEP34={
"stage-fright-and-performance-anxiety-for-singers":{
 "en":[("h2","What nerves actually do to the voice"),
  ("p","Nerves are a physical event before they are a feeling. The breath goes shallow and high in the chest, the throat dries, the muscles around the larynx tighten, and the hands shake. The voice follows: pitch drifts sharp, the top of the range feels further away than it did in the lesson, and a sustained note starts to wobble."),
  ("p","None of that is a sign of poor training. It is the same response that makes a person faster and stronger in danger, applied to a situation where fine control is what is needed. Knowing the list is half the work, because a singer who recognises a dry mouth as physiology stops treating it as evidence that they cannot sing."),
  ("h2","The first line is the whole problem"),
  ("p","Almost all performance panic happens in the eight seconds before the first note. Once the song has started, attention has somewhere to go. So the first line deserves more preparation than any other part of the song: the exact starting note, the exact first word, and the breath taken before it."),
  ("p","Count in at the tempo you can actually manage, which is usually a little slower than rehearsal, and let the first phrase be plain. Singers who start with an ornament are gambling on the first note; singers who start plainly are settling into it."),
  ("h2","The shaky note"),
  ("p","A sustained note shakes when the airflow is held rather than kept moving. The instinct is to grip and hold the note still, which makes it worse. Keep the breath moving, let the note sit on the airstream rather than on the throat, and the tremor usually settles within a bar or two."),
  ("p","The same applies to a note that comes out thin. It is usually a breath that was taken too high and too short, not a loss of range."),
  ("h2","When the words go"),
  ("p","Memory slips are common and almost never noticed. The useful preparation is a restart point: one line in each verse that the singer knows cold and can jump to from anywhere. Words come back when the melody is allowed to continue, so humming to the next line and rejoining is a technique, not a failure."),
  ("p","Stopping is the only mistake an audience registers. Everything else is recoverable inside two seconds."),
  ("h2","Practice that transfers to a performance"),
  ("p","Rehearse the song once, standing, from beginning to end, with no stopping and no correcting. That single rule is what separates practice from performance, because most singers never once sing a song whole before they have to."),
  ("p","Then add small pressures in order: record it, sing it to one person, sing it in a different room, sing it after a break without warming up fully. Each one is a little exposure, and the point is not comfort but familiarity with the discomfort."),
  ("h2","On the day"),
  ("p","Arrive early enough to stop rushing, warm up gently rather than fully (a full warm-up an hour before is wasted, and over-singing before a performance is worse than a short one), keep water nearby, and go easy on coffee, which tightens a dry throat further."),
  ("p","Check the practical things that cause avoidable panic: where the monitor or the backing track comes from, whether the key is the one rehearsed, and where to stand. Most of what singers call stage fright on the day is one of those three being wrong."),
  ("h2","When it is more than nerves"),
  ("p","There is a line between performance nerves and something that needs more than a singing lesson. If the fear stops someone singing in front of anyone at all, if it comes with panic symptoms well before the event, or if it is part of a wider pattern of anxiety, a singing teacher is the wrong professional to rely on alone, and saying so is part of teaching honestly.")],
 "ar":[("h2","ما تفعله الرهبة بالصوت فعلاً"),
  ("p","الرهبة حدث جسدي قبل أن تكون شعوراً. النفس يصبح سطحياً وعالياً في الصدر، والحلق يجف، والعضلات حول الحنجرة تتشنج، واليدان ترتجفان. والصوت يتبع: النغمة تميل إلى الحدة، وأعلى المدى يبدو أبعد مما كان في الدرس، والنغمة الممتدة تبدأ في الاهتزاز."),
  ("p","لا شيء من ذلك علامة على تدريب ضعيف. إنه الاستجابة نفسها التي تجعل الإنسان أسرع وأقوى في الخطر، مطبقة على موقف يحتاج فيه التحكم الدقيق. ومعرفة القائمة نصف العمل، لأن المغني الذي يعرف أن جفاف الفم فسيولوجيا يتوقف عن اعتباره دليلاً على أنه لا يستطيع الغناء."),
  ("h2","السطر الأول هو المشكلة كلها"),
  ("p","معظم ذعر الأداء يحدث في الثواني الثماني قبل النغمة الأولى. وحين تبدأ الأغنية يكون للانتباه مكان يذهب إليه. فالسطر الأول يستحق تحضيراً أكثر من أي جزء آخر: النغمة الأولى بالضبط، والكلمة الأولى بالضبط، والنفس المأخوذ قبلها."),
  ("p","عدّ الإيقاع بالسرعة التي تستطيعها فعلاً، وهي عادةً أبطأ قليلاً من البروفة، واترك الجملة الأولى بسيطة. من يبدأ بزخرفة يقامر على النغمة الأولى؛ ومن يبدأ بسيطاً يستقر عليها."),
  ("h2","النغمة المرتجفة"),
  ("p","النغمة الممتدة ترتجف حين يُمسك النفس بدل أن يبقى متحركاً. والغريزة أن تُقبض النغمة وتُثبَّت، وهذا يزيدها سوءاً. أبقِ النفس متحركاً، ودع النغمة تستند إلى الهواء لا إلى الحلق، ويهدأ الارتجاف عادةً في مازورة أو مازورتين."),
  ("p","والشيء نفسه ينطبق على نغمة تخرج رقيقة. السبب عادةً نفسٌ أُخذ عالياً وقصيراً، لا فقدان مدى."),
  ("h2","حين تذهب الكلمات"),
  ("p","نسيان الكلمات شائع ولا يلاحظه أحد تقريباً. والتحضير المفيد هو نقطة عودة: سطر واحد في كل مقطع يعرفه المغني جيداً ويستطيع القفز إليه من أي موضع. والكلمات تعود حين يُسمح للحن بالاستمرار، فالدندنة حتى السطر التالي والعودة معه تقنية لا فشل."),
  ("p","التوقف هو الخطأ الوحيد الذي يلاحظه الجمهور. وما عداه يُستدرك في ثانيتين."),
  ("h2","تدريب ينتقل إلى الأداء"),
  ("p","تدرّب على الأغنية مرة واحدة، واقفاً، من البداية إلى النهاية، دون توقف ودون تصحيح. هذه القاعدة وحدها هي ما يفصل التدريب عن الأداء، لأن معظم المغنين لا يغنون أغنية كاملة مرة واحدة قبل أن يضطروا."),
  ("p","ثم أضف ضغوطاً صغيرة بالترتيب: سجّلها، وغنِّها لشخص واحد، وغنِّها في غرفة مختلفة، وغنِّها بعد استراحة دون إحماء كامل. كل واحدة تعريض صغير، والهدف ليس الراحة بل الألفة مع عدم الراحة."),
  ("h2","في اليوم نفسه"),
  ("p","اوصل مبكراً بما يكفي للتوقف عن الاستعجال، وأحمِ صوتك بلطف لا بشكل كامل (الإحماء الكامل قبل ساعة يضيع، والإفراط في الغناء قبل الأداء أسوأ من إحماء قصير)، وأبقِ الماء قريباً، وقلل القهوة التي تزيد الحلق الجاف جفافاً."),
  ("p","تحقق من الأمور العملية التي تصنع ذعراً يمكن تجنبه: من أين يأتي المونيتور أو الموسيقى، وهل المقام هو نفسه الذي تدرّبت عليه، وأين تقف. ومعظم ما يسميه المغانون رهبة المسرح يوم الأداء هو واحد من هذه الثلاثة في غير موضعه."),
  ("h2","حين يكون الأمر أكثر من رهبة"),
  ("p","هناك خط بين رهبة الأداء وبين شيء يحتاج أكثر من درس غناء. فإن كان الخوف يمنع الغناء أمام أي أحد إطلاقاً، أو جاءت معه أعراض هلع قبل الحدث بوقت طويل، أو كان جزءاً من قلق أوسع، فمدرّب الغناء هو المهني الخطأ الذي يُعتمد عليه وحده، وقول ذلك جزء من التعليم الصادق.")]},
"sight-singing-for-beginners":{
 "en":[("h2","Solfege or numbers"),
  ("p","Both systems work and mixing them does not. Solfege syllables are easier to sing and easier to keep in tune, because a vowel carries pitch better than a consonant does. Numbers are easier to transpose and easier to think about, because 1 to 7 do not move when the key does."),
  ("p","Pick one and stay with it for a few months. A singer who switches every week never gets fluent in either, and fluency is the whole point."),
  ("h2","Rhythm before pitch, in practice"),
  ("p","Clap the line first, counting the subdivisions out loud, with the foot keeping the beat. Then clap it again with the metronome at half the target speed. Only then sing it."),
  ("p","Reading rhythm is a separate skill from reading pitch, and it is the one that stalls beginners, because a wrong rhythm makes a right note sound wrong while a wrong note in the right rhythm still sounds like the tune."),
  ("h2","Finding the first note"),
  ("p","Sight-singing starts before the first note: find the tonic from a reference, sing the tonic quietly, then measure the first note as an interval from it. Singers who hunt for the first note by trial and error are guessing, and guessing is what makes reading feel impossible."),
  ("p","The same applies at every leap. Name the interval before singing it, then sing it. Naming first is slower for a week and much faster afterwards."),
  ("h2","Look ahead of your voice"),
  ("p","The eyes should be a beat or two in front of the sound. Before starting a line, scan it for the two things that cause accidents: the biggest leap and any accidental. Those two are worth five seconds and save the line."),
  ("p","Looking back at a note just sung is the most common reading habit to break, because it means the next note arrives unseen."),
  ("h2","The mistakes that keep beginners stuck"),
  ("p","Stopping at a wrong note instead of continuing. Guessing intervals instead of measuring them. Reading the pitches and ignoring the key signature. And practising the same line until it is memorised, which trains memory rather than reading."),
  ("p","The fix for the last one is simple and unpopular: read something new every session, even badly, and keep the old lines for a warm-up."),
  ("h2","How fast it improves"),
  ("p","Five to ten minutes daily for three or four months changes reading from a struggle into a skill, and the change is not gradual: most singers find that intervals start arriving by name somewhere in the second month."),
  ("p","What improves first is rhythm and the ability to keep going through a mistake. What improves last is speed on material with accidentals, which is a normal order and not a sign of being stuck.")],
 "ar":[("h2","السولفيج أم الأرقام"),
  ("p","النظامان يعملان، وخلطهما لا يعمل. مقاطع السولفيج أسهل في الغناء وأسهل في الضبط، لأن الحرف الممدود يحمل النغمة أفضل من الساكن. والأرقام أسهل في النقل وأسهل في التفكير، لأن 1 إلى 7 لا تتحرك حين يتحرك المقام."),
  ("p","اختر واحداً وابقَ عليه أشهراً. ومن يبدّل كل أسبوع لا يتقن أياً منهما، والإتقان هو الهدف كله."),
  ("h2","الإيقاع قبل النغمة، عملياً"),
  ("p","صفّق السطر أولاً، وعُدّ التقسيمات بصوت عالٍ، والقدم تحفظ النبض. ثم صفّقه مرة أخرى مع المترونوم بنصف السرعة المطلوبة. وبعدها فقط غنِّه."),
  ("p","قراءة الإيقاع مهارة منفصلة عن قراءة النغمة، وهي التي توقف المبتدئين، لأن الإيقاع الخاطئ يجعل النغمة الصحيحة تبدو خاطئة، بينما النغمة الخاطئة في الإيقاع الصحيح تبقى تبدو لحناً."),
  ("h2","إيجاد النغمة الأولى"),
  ("p","الغناء من النوتة يبدأ قبل النغمة الأولى: جد نغمة الأساس من مرجع، وغنِّها بهدوء، ثم قِس النغمة الأولى كمسافة منها. ومن يبحث عن النغمة الأولى بالتجربة والخطأ يخمّن، والتخمين هو ما يجعل القراءة تبدو مستحيلة."),
  ("p","والشيء نفسه عند كل قفزة. سمِّ المسافة قبل غنائها، ثم غنِّها. التسمية أولاً أبطأ لأسبوع وأسرع كثيراً بعدها."),
  ("h2","انظر أمام صوتك"),
  ("p","يجب أن تكون العينان نبضة أو نبضتين قبل الصوت. وقبل بدء السطر، امسحه بحثاً عن الأمرين اللذين يسببان الحوادث: أكبر قفزة، وأي علامة تحويل. هذان يستحقان خمس ثوانٍ ويوفران السطر."),
  ("p","والنظر إلى الوراء إلى نغمة غُنّيت للتو أكثر عادة قراءة يجب كسرها، لأنها تعني أن النغمة التالية تصل دون أن تُرى."),
  ("h2","أخطاء تُبقي المبتدئ مكانه"),
  ("p","التوقف عند نغمة خاطئة بدل الاستمرار. وتخمين المسافات بدل قياسها. وقراءة النغمات وإهمال علامة المقام. والتدرب على السطر نفسه حتى يُحفظ، وهذا يدرّب الذاكرة لا القراءة."),
  ("p","وحل الأخير بسيط وغير محبوب: اقرأ شيئاً جديداً في كل جلسة، ولو بشكل سيئ، واحفظ الأسطر القديمة للإحماء."),
  ("h2","كم يتحسن بسرعة"),
  ("p","خمس إلى عشر دقائق يومياً لثلاثة أو أربعة أشهر تحوّل القراءة من صراع إلى مهارة، والتحول ليس تدريجياً: معظم المغنين يجدون أن المسافات تبدأ بالوصول بأسمائها في الشهر الثاني تقريباً."),
  ("p","أول ما يتحسن هو الإيقاع والقدرة على الاستمرار بعد خطأ. وآخر ما يتحسن هو السرعة في مواد فيها علامات تحويل، وهذا ترتيب طبيعي لا علامة على التوقف.")]}}
_pw34=_HW2.write
class _Cap34:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write34(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw34(s,t)
    cap=_Cap34(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw34(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s22=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s22 in _DEEP34 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP34[_s22]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write34


# --- Batch 35: arabic singing lessons + oud lessons for adults + how to sing with a microphone guide (2026-12-03) ---
P["arabic-singing-lessons"]=("Arabic Singing Lessons","دروس الغناء العربي","Arabic singing lessons online and in Cairo","دروس غناء عربي أونلاين وفي القاهرة",
 "Arabic singing lessons: classical Arabic song, tarab, maqam and diction, for Arabic speakers and for singers learning the style.",
 "دروس غناء عربي: الأغنية العربية الكلاسيكية والطرب والمقام والإلقاء، للناطقين بالعربية ولمن يتعلم الأسلوب.",
 ["Arabic singing is a repertoire and a set of habits, not only a language. A singer can be fluent in Arabic and still sing an Arabic song like a Western ballad, because the style asks for things that pop singing does not: a phrase that lands on a specific note rather than a general area, ornament that belongs to the maqam, and words that are understood before they are decorated.",
  "The work starts with the maqam. Rast, Bayati, Hijaz and Nahawand carry most of the repertoire, and a singer who can hear where the phrase must end can learn a song from a recording in an evening instead of a month.",
  "Then diction, which in Arabic is most of the style. Long vowels held on the note, consonants placed clearly without breaking the line, and the difference between the way a word is spoken and the way it is sung. Colloquial and formal Arabic behave differently, and the choice is part of the interpretation rather than a detail.",
  "Repertoire is chosen by voice, not by fame. A song recorded by a large voice can be transposed, simplified at the ornament, and sung by a smaller one, and it will still sound like the song. Singing it in the recorded key and copying every ornament is how a singer loses their own voice while learning someone else's.",
  "For singers who do not speak Arabic, the order is different: the sounds first, then the meaning, then the ornament. A non-Arab singer who learns the ornament before the words sings something that sounds approximately Arabic and means nothing, and audiences hear the difference immediately.",
  "Lessons work on one phrase at a time: hear it, sing it plainly, fix the vowels, then add ornament. Reading the transliteration is allowed for the first weeks and discouraged after that, because the words have to arrive from meaning rather than from letters.",
  "Moha is a native Arabic speaker who teaches in Arabic or English, online or in person in Cairo by arrangement, and has 10 years of teaching experience with a Bachelor of Music Education from Helwan University (2020)."],
 ["الغناء العربي ريبرتوار وعادات، لا لغة فقط. قد يكون المغني فصيحاً في العربية ويغني أغنية عربية كأنها أغنية غربية، لأن الأسلوب يطلب ما لا يطلبه البوب: جملة تنتهي على نغمة محددة لا على منطقة عامة، وزخرفة تنتمي إلى المقام، وكلمات تُفهم قبل أن تُزخرف.",
  "العمل يبدأ بالمقام. الراست والبياتي والحجاز والنهاوند تحمل معظم الريبرتوار، ومن يسمع أين يجب أن تنتهي الجملة يتعلم أغنية من تسجيل في ليلة لا في شهر.",
  "ثم الإلقاء، وهو في العربية معظم الأسلوب. الحروف الممدودة تُمسك على النغمة، والحروف الساكنة تُوضع بوضوح دون كسر الخط، وهناك فرق بين نطق الكلمة في الكلام ونطقها في الغناء. والعامية والفصحى تتصرفان بشكل مختلف، والاختيار جزء من التفسير لا تفصيل.",
  "الريبرتوار يُختار بحسب الصوت لا بحسب الشهرة. أغنية سُجلت بصوت كبير يمكن نقلها وتبسيط زخرفتها وغناءها بصوت أصغر، وستبقى تبدو الأغنية نفسها. غناؤها في المقام المسجل وتقليد كل زخرفة هو كيف يفقد المغني صوته وهو يتعلم صوت غيره.",
  "ولمن لا يتحدث العربية، الترتيب مختلف: الأصوات أولاً، ثم المعنى، ثم الزخرفة. ومن يتعلم الزخرفة قبل الكلمات يغني شيئاً يشبه العربية تقريباً ولا يعني شيئاً، والجمهور يسمع الفرق فوراً.",
  "الدروس تعمل على جملة واحدة في المرة: اسمعها، وغنِّها بسيطة، وأصلح الحروف الممدودة، ثم أضف الزخرفة. القراءة من النقل الحرفي مسموحة في الأسابيع الأولى ومشجعة على تركها بعدها، لأن الكلمات يجب أن تأتي من المعنى لا من الحروف.",
  "محمد ناصر متحدث أصلي بالعربية ويدرّس بالعربية أو الإنجليزية، أونلاين أو حضورياً في القاهرة بالاتفاق، ولديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)."])
P["oud-lessons-for-adults"]=("Oud Lessons for Adults","دروس العود للكبار","Oud lessons for adults: starting as a grown beginner","دروس العود للكبار: البداية في سن الرشد",
 "Oud lessons for adults: choosing an instrument that fits your hands, the first maqam, practice that fits a working week, and why adults move fast on oud.",
 "دروس العود للكبار: اختيار آلة تناسب يدك، وأول مقام، وتدريب يناسب أسبوعاً مليئاً بالعمل، ولماذا يتقدم الكبار بسرعة على العود.",
 ["Adults start the oud for a specific reason, usually a song they want to be able to accompany, and that reason is worth building the first months around. An adult with a goal learns faster than a child with a timetable, because the practice has somewhere to go.",
  "The instrument has to fit the player. An oud with a very large body and a long scale is hard work for smaller hands, and a beginner does not need the most expensive instrument in the shop: a well set up oud that stays in tune and has a comfortable neck is what makes the first year possible.",
  "The first month is one maqam, one position and one phrase. Rast is the usual starting point because it is close to a major scale and forgiving of small tuning errors. The right hand learns a single stroke pattern, and the left hand learns where the notes live in first position before it is asked to move.",
  "Adults usually move faster than they expect. The ear is already full of Arabic music, the fingers are stronger than a child's, and the analytical side of an adult can understand why a phrase works rather than only copying it. What adults lack is time, and that is a scheduling problem rather than a talent problem.",
  "Practice fits in twenty minutes: five minutes of open strings and strokes, ten on the phrase being learned, five playing something that is already enjoyable. Daily is better than long, and an oud left in its case for a week costs more than a week of progress.",
  "Sore fingertips are normal for the first two weeks and pass. So does the wrist ache that comes from holding the neck too tightly; both are technique signals rather than reasons to stop.",
  "Lessons cover the strokes, the maqamat that the repertoire actually uses, taqsim as a way of learning to move between phrases, and accompanying a singer if that is the goal. Moha teaches oud online or in person in Cairo by arrangement, in Arabic or English, and has 10 years of teaching experience."],
 ["يبدأ الكبار العود لسبب محدد، عادةً أغنية يريدون أن يستطيعوا مصاحبتها، وهذا السبب يستحق أن تُبنى عليه الشهور الأولى. الكبير الذي لديه هدف يتعلم أسرع من طفل لديه جدول، لأن التدريب له وجهة.",
  "الآلة يجب أن تناسب العازف. العود ذو الجسم الكبير جداً والمقاس الطويل متعب لليدين الصغيرتين، والمبتدئ لا يحتاج أغلى آلة في المحل: عود مضبوط جيداً يبقى في الضبط ورقبته مريحة هو ما يجعل السنة الأولى ممكنة.",
  "الشهر الأول مقام واحد ووضع واحد وجملة واحدة. والراست هو نقطة البداية المعتادة لأنه قريب من سلم كبير ومتسامح مع أخطاء الضبط الصغيرة. اليد اليمنى تتعلم نمط ضربة واحداً، واليد اليسرى تتعلم أين تسكن النغمات في الوضع الأول قبل أن يُطلب منها الحركة.",
  "الكبار عادةً يتقدمون أسرع مما يتوقعون. الأذن ممتلئة بالموسيقى العربية أصلاً، والأصابع أقوى من أصابع طفل، والجانب التحليلي عند الكبير يستطيع فهم لماذا تعمل الجملة لا تقليدها فقط. ما يفتقده الكبار هو الوقت، وهذه مشكلة تنظيم لا مشكلة موهبة.",
  "التدريب يدخل في عشرين دقيقة: خمس دقائق أوتار مفتوحة وضربات، وعشر على الجملة التي تُتعلم، وخمس على شيء ممتع أصلاً. اليومي أفضل من الطويل، وعود يبقى في حقيبته أسبوعاً يكلف أكثر من أسبوع من التقدم.",
  "ألم أطراف الأصابع طبيعي في الأسبوعين الأولين ويزول. وكذلك وجع الرسغ الذي يأتي من الإمساك بالرقبة بشدة؛ وكلاهما إشارة تقنية لا سبب للتوقف.",
  "تشمل الدروس الضربات، والمقامات التي يستخدمها الريبرتوار فعلاً، والتقسيم كطريق لتعلم الانتقال بين الجمل، ومصاحبة المغني إن كان ذلك الهدف. ويدرّس محمد ناصر العود أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، ولديه 10 سنوات من خبرة التدريس."])
ART["how-to-sing-with-a-microphone"]=("How to Sing With a Microphone","كيف تغني بالميكروفون","How to sing with a microphone","كيف تغني بالميكروفون",
 "How to sing with a microphone: distance, plosives, monitoring, feedback, and why a mic changes how you should sing.",
 "كيف تغني بالميكروفون: المسافة، والحروف المتفجرة، والمراقبة، والصدى، ولماذا يغيّر الميكروفون طريقة غنائك.",
 ["A microphone is not a louder version of your voice. It hears the close sound, the breath, the consonants and the room, and it rewards a different technique from the one that works in a lesson with no amplification.",
  "Distance is the first control. Close enough to hear the chest in the tone, far enough that consonants do not explode. Most singers work at a hand's width, and move in for quiet passages rather than getting louder.",
  "Plosives are the commonest problem: p, b and t push a burst of air straight into the capsule and produce a thump. The fix is angle and distance, not less diction. Sing slightly across the mic rather than straight into it, and back off a few centimetres on the letters that pop.",
  "Proximity effect is the useful side of being close: the low end gets fuller as you approach. That is why a singer can sound warm on a ballad by staying close and thinner on an upbeat song by stepping back, without changing anything about the voice itself.",
  "Monitoring changes everything. If you cannot hear yourself, you will push, and pushing is what makes singers lose pitch and run out of breath in the second half of a set. Ask for the voice in the monitor before the first song, and ask for it again if the room changes.",
  "Feedback is a technical problem, not a vocal one: the mic is hearing the speaker. Step behind the speaker rather than in front of it, and never point the mic at a monitor. No amount of technique fixes a mic that is aimed at its own output.",
  "Handheld or stand: a stand lets the breath and the body work properly and is the better choice for anything demanding. A handheld gives freedom and lets a singer control distance with the hand, which is worth having for a wedding or a front-of-band set, but the hand has to stay steady and the mic has to stay off the mouth.",
  "Practise with a mic before you need one: record yourself close and at a distance, listen for the pops and the breath noise, and find the distance where your voice sounds like you rather than like a louder version of you. Moha teaches this as part of performance preparation, online or in person in Cairo by arrangement."],
 ["الميكروفون ليس نسخة أعلى من صوتك. هو يسمع الصوت القريب والنفس والحروف الساكنة والغرفة، ويكافئ تقنية مختلفة عن التي تنجح في درس بلا تضخيم.",
  "المسافة هي التحكم الأول. قريب بما يكفي لتُسمع الصدر في النبرة، وبعيد بما يكفي ألا تنفجر الحروف الساكنة. ومعظم المغنين يعملون على مسافة كف، ويقتربون في المقاطع الهادئة بدل أن يعلوا.",
  "الحروف المتفجرة هي المشكلة الأشهر: الباء والتاء والپاء تدفع دفعة هواء مباشرة إلى الكبسولة فتُنتج طرقعة. والحل هو الزاوية والمسافة لا تقليل الإلقاء. غنِّ عبر الميكروفون قليلاً لا فيه مباشرة، وابتعد سنتيمترات عند الحروف التي تفرقع.",
  "تأثير القرب هو الوجه المفيد للاقتراب: الطرف المنخفض يصبح أمتلأ كلما اقتربت. ولهذا يستطيع المغني أن يبدو دافئاً في أغنية هادئة بالبقاء قريباً، وأن يبدو أخف في أغنية سريعة بالتراجع خطوة، دون تغيير شيء في الصوت نفسه.",
  "المراقبة تغيّر كل شيء. إن لم تسمع نفسك ستدفع، والدفع هو ما يجعل المغنين يفقدون الضبط وينفد نفسهم في النصف الثاني من الوصلة. اطلب الصوت في المونيتور قبل الأغنية الأولى، واطلبه مرة أخرى إن تغيّرت الغرفة.",
  "الصدى مشكلة تقنية لا صوتية: الميكروفون يسمع السماعة. قف خلف السماعة لا أمامها، ولا توجّه الميكروفون نحو مونيتور أبداً. ولا تقنية تصلح ميكروفوناً موجهاً إلى مخرجه.",
  "محمول أم على حامل: الحامل يترك النفس والجسم يعملان بشكل صحيح وهو الخيار الأفضل لكل ما يحتاج جهداً. والمحمول يعطي حرية ويترك للمغني التحكم في المسافة بيده، وهو مفيد في فرح أو حفلة أمام فرقة، لكن اليد يجب أن تبقى ثابتة والميكروفون بعيداً عن الفم.",
  "تدرّب بالميكروفون قبل أن تحتاجه: سجّل نفسك قريباً وعلى مسافة، واستمع إلى الطرقعة وضجيج النفس، وجد المسافة التي يبدو فيها صوتك صوتك لا نسخة أعلى منه. ويدرّس محمد ناصر ذلك ضمن التحضير للأداء، أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-sing-with-a-microphone"]=ART["how-to-sing-with-a-microphone"]
_LB_SLUGS|={"arabic-singing-lessons","oud-lessons-for-adults"}
_REL35={
"arabic-singing-lessons":('<p>Related: <a href="/arabic-diction-for-singers/">Arabic diction for singers</a> · <a href="/tarab-and-mawwal-singing/">Tarab and mawwal singing</a> · <a href="/arabic-vocal-coach/">Arabic vocal coach</a></p>','<p>صفحات ذات صلة: <a href="/ar/arabic-diction-for-singers/">الإلقاء العربي للمغنين</a> · <a href="/ar/tarab-and-mawwal-singing/">الغناء بالطرب والموال</a> · <a href="/ar/arabic-vocal-coach/">مدرب صوت عربي</a></p>'),
"oud-lessons-for-adults":('<p>Related: <a href="/oud-lessons/">Oud lessons</a> · <a href="/oud-for-beginners/">Oud for beginners</a> · <a href="/how-to-tune-an-oud/">How to tune an oud</a></p>','<p>صفحات ذات صلة: <a href="/ar/oud-lessons/">دروس العود</a> · <a href="/ar/oud-for-beginners/">العود للمبتدئين</a> · <a href="/ar/how-to-tune-an-oud/">كيف تضبط العود</a></p>'),
"how-to-sing-with-a-microphone":('<p>Related: <a href="/performance-preparation-for-singers/">Performance preparation</a> · <a href="/singing-for-weddings-and-events/">Singing for weddings and events</a> · <a href="/recording-your-singing-at-home/">Recording your singing</a></p>','<p>صفحات ذات صلة: <a href="/ar/performance-preparation-for-singers/">التحضير للأداء</a> · <a href="/ar/singing-for-weddings-and-events/">الغناء في الأعراس والمناسبات</a> · <a href="/ar/recording-your-singing-at-home/">تسجيل غنائك في البيت</a></p>'),
"oud-lessons":('<p>Related: <a href="/oud-lessons-for-adults/">Oud lessons for adults</a> · <a href="/oud-for-beginners/">Oud for beginners</a> · <a href="/oud-teacher-cairo/">Oud teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/oud-lessons-for-adults/">دروس العود للكبار</a> · <a href="/ar/oud-for-beginners/">العود للمبتدئين</a> · <a href="/ar/oud-teacher-cairo/">مدرّس عود في القاهرة</a></p>'),
"arabic-vocal-coach":('<p>Related: <a href="/arabic-singing-lessons/">Arabic singing lessons</a> · <a href="/arabic-diction-for-singers/">Arabic diction</a> · <a href="/tarab-and-mawwal-singing/">Tarab and mawwal</a></p>','<p>صفحات ذات صلة: <a href="/ar/arabic-singing-lessons/">دروس الغناء العربي</a> · <a href="/ar/arabic-diction-for-singers/">الإلقاء العربي</a> · <a href="/ar/tarab-and-mawwal-singing/">الطرب والموال</a></p>'),
"performance-preparation-for-singers":('<p>Related: <a href="/how-to-sing-with-a-microphone/">Singing with a microphone</a> · <a href="/stage-fright-and-performance-anxiety-for-singers/">Stage fright</a> · <a href="/how-to-memorise-lyrics/">Memorising lyrics</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-with-a-microphone/">الغناء بالميكروفون</a> · <a href="/ar/stage-fright-and-performance-anxiety-for-singers/">رهبة المسرح</a> · <a href="/ar/how-to-memorise-lyrics/">حفظ الكلمات</a></p>'),
"singing-for-weddings-and-events":('<p>Related: <a href="/how-to-sing-with-a-microphone/">Singing with a microphone</a> · <a href="/arabic-singing-lessons/">Arabic singing lessons</a> · <a href="/performance-preparation-for-singers/">Performance preparation</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-with-a-microphone/">الغناء بالميكروفون</a> · <a href="/ar/arabic-singing-lessons/">دروس الغناء العربي</a> · <a href="/ar/performance-preparation-for-singers/">التحضير للأداء</a></p>')}
_pw35=_HW2.write
class _Cap35:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write35(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw35(s,t)
    cap=_Cap35(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw35(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s23=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s23 in _REL35 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL35[_s23]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s23 in ("arabic-singing-lessons","oud-lessons-for-adults"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write35


# --- Depth edit 36: vocal health guide + rhythm subdivision guide get real sections (2026-12-03) ---
_DEEP36={
"vocal-health-tips-for-singers":{
 "en":[("h2","What tires the voice, and what does not"),
  ("p","Singing tires a voice less than talking does in the wrong conditions. An hour of careful singing with warm-up is easier on the folds than twenty minutes of talking over a loud room, because singing has breath support behind it and shouting does not."),
  ("p","The habits that do the damage are unglamorous: talking over music in a car or a restaurant, shouting across a noisy room, whispering hard for a long time (which strains more than quiet speech), and singing high for a long stretch without a break."),
  ("h2","Water, honestly"),
  ("p","Water helps when it is drunk through the day, not in the ten minutes before singing. The vocal folds need surface moisture, and that is a slow process. A glass of water immediately before a lesson mostly makes a singer need the bathroom."),
  ("p","Steam and humid air help a dry throat faster than water does. Caffeine and alcohol dry the folds, which matters less for one coffee than for a day of both on a hot, dry day."),
  ("h2","The morning voice"),
  ("p","Most voices are lower and huskier on waking, because the folds hold fluid overnight. That is normal and it resolves with fifteen to twenty minutes of gentle use: humming, sliding, light speech. Trying to hit the top of the range before that is how singers decide they have lost notes they still have."),
  ("h2","Warm-up and cool-down"),
  ("p","Five to ten minutes of warm-up before heavy singing, ascending gradually, is enough for most voices. After a long or loud session, a cool-down of gentle humming and descending slides helps the voice settle instead of stopping abruptly."),
  ("h2","When to rest and when to keep singing"),
  ("p","A tired voice does not need total silence; it needs less volume and less range. Gentle speech is fine. What helps is a day of easy use, avoiding shouting, and staying out of the top of the range until the voice feels like itself again."),
  ("p","With a cold, light humming and gentle slides are usually safe if they do not hurt. Singing full voice through a cold, at volume, in the top of the range, is what turns a week off into a month off."),
  ("h2","The signs that need a doctor"),
  ("p","Hoarseness that lasts more than two or three weeks, pain when singing or speaking, a clear loss of range, a speaking voice that has changed and stayed changed, difficulty swallowing, or the feeling of a lump in the throat. Any of those is a reason to see a doctor rather than a teacher."),
  ("p","A singing teacher is not a medical professional and should not be diagnosing a voice. What a teacher can do is hear the habits that cause strain and change them, which is a different job from treating a voice that is already injured."),
  ("h2","Habits that protect the voice indirectly"),
  ("p","Sleep is the one singers underestimate most. So is smoking, including the second-hand kind. Clearing the throat hard is a habit worth replacing with a sip of water or a small swallow. And in a week with a performance, marking in rehearsals and saving the full voice and the top notes for the performance is what keeps the performance possible.")],
 "ar":[("h2","ما يُتعب الصوت وما لا يُتعبه"),
  ("p","الغناء يُتعب الصوت أقل من الكلام في ظروف سيئة. ساعة غناء بحذر مع إحماء أسهل على الأوتار من عشرين دقيقة كلام فوق مكان صاخب، لأن الغناء خلفه دعم نفسي والصراخ ليس خلفه شيء."),
  ("p","والعادات التي تؤذي غير لامعة: الكلام فوق الموسيقى في سيارة أو مطعم، والصراخ عبر غرفة صاخبة، والهمس بقوة لمدة طويلة (وهو أشد إجهاداً من الكلام الهادئ)، والغناء العالي لفترة متصلة دون راحة."),
  ("h2","الماء، بصراحة"),
  ("p","الماء يفيد حين يُشرب على مدى اليوم لا في الدقائق العشر قبل الغناء. الأوتار الصوتية تحتاج رطوبة سطحية، وهذا عملية بطيئة. وكوب ماء قبل الدرس مباشرة يجعل المغني يحتاج الحمام أكثر مما يريح صوته."),
  ("p","البخار والهواء الرطب يفيدان الحلق الجاف أسرع من الماء. والكافيين والكحول يجففان الأوتار، وهذا أقل أهمية لقهوة واحدة منه ليوم فيه الاثنان في جو حار جاف."),
  ("h2","صوت الصباح"),
  ("p","معظم الأصوات أخفض وأبحّ عند الاستيقاظ، لأن الأوتار تحتجز سوائل خلال الليل. هذا طبيعي ويزول باستخدام لطيف خمس عشرة إلى عشرين دقيقة: دندنة، وانزلاقات، وكلام خفيف. ومحاولة الوصول إلى أعلى المدى قبل ذلك هي كيف يستنتج المغني أنه فقد نغمات ما زالت موجودة."),
  ("h2","الإحماء والتبريد"),
  ("p","خمس إلى عشر دقائق إحماء قبل الغناء الثقيل، صعوداً بالتدريج، تكفي معظم الأصوات. وبعد جلسة طويلة أو عالية، تبريد بالدندنة اللطيفة والانزلاقات الهابطة يساعد الصوت على الاستقرار بدل التوقف المفاجئ."),
  ("h2","متى ترتاح ومتى تستمر في الغناء"),
  ("p","الصوت المتعب لا يحتاج صمتاً تاماً؛ يحتاج صوتاً أقل ومدى أقل. الكلام اللطيف لا يضر. والمفيد يوم من الاستخدام السهل، وتجنب الصراخ، والبقاء بعيداً عن أعلى المدى حتى يعود الصوت كما كان."),
  ("p","مع الزكام، الدندنة الخفيفة والانزلاقات اللطيفة آمنة عادةً إن لم تكن مؤلمة. أما الغناء بالصوت الكامل خلال الزكام، بصوت عالٍ وفي أعلى المدى، فهو ما يحول أسبوع راحة إلى شهر."),
  ("h2","علامات تحتاج طبيباً"),
  ("p","بحّة تستمر أكثر من أسبوعين أو ثلاثة، أو ألم عند الغناء أو الكلام، أو فقدان واضح للمدى، أو صوت كلام تغيّر وبقي متغيراً، أو صعوبة في البلع، أو إحساس بكتلة في الحلق. أي من هذه سبب لزيارة طبيب لا مدرّب."),
  ("p","مدرّب الغناء ليس مهنياً طبياً ولا يجب أن يشخّص صوتاً. ما يستطيعه المدرّب أن يسمع العادات التي تسبب الشد ويغيّرها، وهذا عمل مختلف عن علاج صوت مُصاب بالفعل."),
  ("h2","عادات تحمي الصوت بشكل غير مباشر"),
  ("p","النوم أكثر ما يقلل المغنون من أهميته. وكذلك التدخين، بما فيه التدخين السلبي. وتنظيف الحلق بقوة عادة تستحق الاستبدال برشفة ماء أو بلعة صغيرة. وفي أسبوع فيه أداء، التوفير في البروفات وحفظ الصوت الكامل والنغمات العالية للأداء هو ما يبقي الأداء ممكناً.")]},
"rhythm-subdivision-and-metronome-practice":{
 "en":[("h2","Why the metronome feels wrong at first"),
  ("p","The metronome does not follow, and that is the whole point. For the first week it will feel as though it is early or late, and what it is doing is showing the difference between the beat and the beat as played. That difference is the thing being trained."),
  ("p","Set it slow enough that you can be accurate, not slow enough to be bored. If a phrase is clean at 60 and falls apart at 70, the working tempo is 60, and the tempo is not the exercise."),
  ("h2","Subdivision, counted out loud"),
  ("p","One click per beat, then two notes inside each beat, then three, then four, counted aloud. Counting aloud is not a beginner habit to drop: it is how the subdivision gets internalised, and most timing problems disappear when a student is made to say the numbers."),
  ("p","Sing or play the phrase with each subdivision in turn. A phrase that is clean in eighths and muddy in triplets tells you something specific about where the hand or the breath is late."),
  ("h2","Move the click"),
  ("p","Once a phrase is steady with the click on every beat, put the click only on beats two and four, or on every second beat, and keep going. This forces the pulse to be carried internally instead of being collected from the machine."),
  ("p","The harder version is the click on the off-beats, which is uncomfortable for a week and then very useful: it is the same skill a singer needs when the band is not playing the beat they are counting."),
  ("h2","Diagnosing rushing and dragging"),
  ("p","Rushing is almost never even. It happens at a specific place: a leap, a bar with more notes, a chord change, a breath. Recording once and listening for where the tempo moves is worth more than an hour of playing the whole piece with a metronome."),
  ("p","Dragging usually means the technique is not secure at that tempo, not that the student is unmusical. Slow down until the place is clean, then rebuild the tempo from there rather than from the beginning of the piece."),
  ("h2","Tempo ladders"),
  ("p","Three clean repeats at a tempo, then up by four beats per minute, then three clean repeats again. When it breaks, note the tempo and the reason, because the reason is the exercise for tomorrow."),
  ("p","A tempo reached this way holds under pressure. A tempo reached by trying harder at the original speed does not survive a performance."),
  ("h2","Rhythm for singers specifically"),
  ("p","For a singer, consonants take time and breaths take time, and neither is written into the bar. A breath is a rhythmic event and should be planned as a rest rather than grabbed wherever it fits, which is why singers who breathe well sound steadier than singers who breathe often."),
  ("p","Words also move the rhythm: a cluster of consonants at the start of a phrase will arrive late unless the phrase starts slightly early. Marking those places in the score is faster than repeating the line twenty times."),
  ("h2","Practising without a metronome"),
  ("p","Count out loud, tap the beat with a foot or a hand, and sing against a drone or a backing track. The metronome is a check rather than a crutch, and a musician who can only keep time with a click has not yet learned to keep time.")],
 "ar":[("h2","لماذا يبدو المترونوم خاطئاً في البداية"),
  ("p","المترونوم لا يتبعك، وهذا هو المقصود كله. في الأسبوع الأول سيبدو كأنه متقدم أو متأخر، وهو في الحقيقة يُظهر الفرق بين النبض والنبض كما يُعزف. وهذا الفرق هو ما يُدرَّب."),
  ("p","اضبطه ببطء يكفي لتكون دقيقاً، لا ببطء يُصيبك بالملل. فإن كانت الجملة نظيفة على 60 وتنهار على 70، فالسرعة العاملة هي 60، والسرعة ليست التمرين."),
  ("h2","التقسيم، بالعدّ بصوت عالٍ"),
  ("p","نقرة واحدة لكل نبضة، ثم نغمتان داخل كل نبضة، ثم ثلاث، ثم أربع، بالعدّ بصوت عالٍ. والعدّ بصوت عالٍ ليس عادة مبتدئين يجب تركها: هو كيف يُستوعب التقسيم، ومعظم مشاكل الوقت تزول حين يُطلب من الطالب أن يقول الأرقام."),
  ("p","غنِّ أو اعزف الجملة بكل تقسيم بالترتيب. جملة نظيفة بالثمن وضبابية بالثلاثيات تخبرك شيئاً محدداً عن موضع تأخر اليد أو النفس."),
  ("h2","حرّك النقرة"),
  ("p","حين تستقر الجملة والنقرة على كل نبضة، اجعل النقرة على النبضتين الثانية والرابعة فقط، أو على كل نبضة ثانية، واستمر. هذا يفرض أن يُحمل النبض داخلياً بدل جمعه من الجهاز."),
  ("p","النسخة الأصعب هي النقرة على النبضات المضادة، وهي غير مريحة أسبوعاً ثم مفيدة جداً: إنها المهارة نفسها التي يحتاجها المغني حين لا تعزف الفرقة النبضة التي يعدّها."),
  ("h2","تشخيص الاستعجال والتأخر"),
  ("p","الاستعجال لا يكون منتظماً تقريباً أبداً. يحدث في موضع محدد: قفزة، أو مازورة فيها نغمات أكثر، أو تغيير كورد، أو نفس. وتسجيل واحد والاستماع إلى موضع تحرك السرعة أنفع من ساعة عزف للقطعة كلها مع المترونوم."),
  ("p","التأخر يعني عادةً أن التقنية غير مستقرة على تلك السرعة، لا أن الطالب غير موسيقي. أبطئ حتى ينظف الموضع، ثم أعد بناء السرعة من هناك لا من أول القطعة."),
  ("h2","سلالم السرعة"),
  ("p","ثلاث إعادات نظيفة على سرعة، ثم ارفع أربع نبضات في الدقيقة، ثم ثلاث إعادات نظيفة مرة أخرى. وحين ينكسر، سجّل السرعة والسبب، لأن السبب هو تمرين الغد."),
  ("p","السرعة التي تُبلَغ بهذه الطريقة تصمد تحت الضغط. والسرعة التي تُبلَغ بمحاولة أكبر على السرعة الأصلية لا تصمد في أداء."),
  ("h2","الإيقاع للمغنين خاصةً"),
  ("p","عند المغني، الحروف الساكنة تأخذ وقتاً والأنفاس تأخذ وقتاً، ولا شيء من ذلك مكتوب في المازورة. والنفس حدث إيقاعي يجب أن يُخطط كسكتة لا أن يُلتقط حيث يتيسر، ولهذا يبدو من يتنفس جيداً أثبت إيقاعاً ممن يتنفس كثيراً."),
  ("p","الكلمات تحرك الإيقاع أيضاً: تجمع الحروف الساكنة في بداية الجملة سيصل متأخراً إن لم تبدأ الجملة مبكراً قليلاً. وتعليم تلك المواضع في النوتة أسرع من تكرار السطر عشرين مرة."),
  ("h2","التدريب بلا مترونوم"),
  ("p","عُدّ بصوت عالٍ، ودقّ النبض بالقدم أو اليد، وغنِّ على درون أو موسيقى مصاحبة. المترونوم فحص لا عكاز، ومن لا يحفظ الوقت إلا مع نقرة لم يتعلم حفظ الوقت بعد.")]}}
_pw36=_HW2.write
class _Cap36:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write36(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw36(s,t)
    cap=_Cap36(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw36(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s24=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s24 in _DEEP36 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP36[_s24]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write36


# --- Batch 37: guitar lessons for adults + online sight-singing lessons + how to read a chord chart guide (2026-12-03) ---
P["guitar-lessons-for-adults"]=("Guitar Lessons for Adults","دروس الجيتار للكبار","Guitar lessons for adults: starting late, playing soon","دروس جيتار للكبار: البداية متأخراً والعزف سريعاً",
 "Guitar lessons for adults: the first chords, why barre chords come later, acoustic or electric, and practice that fits a working week.",
 "دروس جيتار للكبار: أول الكوردات، ولماذا تأتي كوردات البار لاحقاً، وأكوستيك أم كهربائي، وتدريب يناسب أسبوع العمل.",
 ["Adults come to the guitar with a song in mind, and the fastest route to that song is not the one in a beginner book. Three or four open chords in one key, one strumming pattern, and a song that uses them will teach more in a month than a page of exercises.",
  "Fingertips hurt for the first ten days and then stop. That is normal, it is the reason short daily practice beats one long session, and it is worth telling a beginner before it happens rather than after, because most adults who quit in the first month quit over pain they thought meant something was wrong.",
  "Barre chords are a milestone, not a starting point. They need hand strength that arrives through months of open chords, and an adult who is handed an F barre in week two usually concludes their hands are too small. They are not: the guitar's action is usually too high, or the string gauge is too heavy.",
  "Acoustic or electric is a practical question rather than an artistic one. Electric guitars are easier on the fingers and quieter unplugged, which matters in a flat; acoustics reward strumming and singing. A beginner who wants to accompany themselves should start acoustic, and a beginner who wants to play lead lines should start electric.",
  "Strumming and fingerstyle are two different right hands. Strumming comes first for most adults because it gets a song happening quickly. Fingerstyle suits anyone who wants to accompany quiet singing or play Arabic and classical repertoire, and it is easier to learn after a few months of strumming than instead of it.",
  "Practice fits in twenty minutes: five on chord changes with a metronome, ten on the song, five on whatever is hard in it. Changing between two chords in time is the skill that unlocks everything, and it is trained by changing between them slowly and in rhythm, not by playing them one at a time.",
  "Moha teaches guitar online or in person in Cairo by arrangement, in Arabic or English, for children and adults, and has 10 years of teaching experience with a Bachelor of Music Education from Helwan University (2020)."],
 ["يأتي الكبار إلى الجيتار ولديهم أغنية في ذهنهم، وأسرع طريق إليها ليس الطريق الذي في كتاب المبتدئين. ثلاثة أو أربعة كوردات مفتوحة في مقام واحد، ونمط ضرب واحد، وأغنية تستخدمها، تعلّم في شهر أكثر من صفحة تمارين.",
  "أطراف الأصابع تؤلم في الأيام العشرة الأولى ثم يتوقف الألم. هذا طبيعي، وهو سبب تفوق التدريب اليومي القصير على جلسة طويلة، ويستحق أن يُقال للمبتدئ قبل أن يحدث لا بعده، لأن معظم من يتوقفون في الشهر الأول يتوقفون بسبب ألم ظنوا أنه يعني خطأً ما.",
  "كوردات البار محطة لا نقطة بداية. تحتاج قوة يد تأتي بعد شهور من الكوردات المفتوحة، والكبير الذي يُعطى بار فا في الأسبوع الثاني يستنتج عادةً أن يديه صغيرتان. وليستا كذلك: المسافة في الجيتار عالية عادةً، أو الأوتار ثقيلة.",
  "أكوستيك أم كهربائي سؤال عملي لا فني. الكهربائي أسهل على الأصابع وأهدأ دون تضخيم، وهذا يهم في شقة؛ والأكوستيك يكافئ الضرب والغناء. ومن يريد مصاحبة نفسه يبدأ أكوستيك، ومن يريد عزف الخطوط يبدأ كهربائي.",
  "الضرب والأصابع يدان يمينان مختلفتان. الضرب أولاً لمعظم الكبار لأنه يجعل أغنية تحدث سريعاً. والأصابع تناسب من يريد مصاحبة غناء هادئ أو عزف ريبرتوار عربي وكلاسيكي، وهي أسهل تعلماً بعد شهور من الضرب لا بدلاً منه.",
  "التدريب يدخل في عشرين دقيقة: خمس على تغييرات الكوردات مع المترونوم، وعشر على الأغنية، وخمس على الصعب فيها. والانتقال بين كوردين في الوقت هو المهارة التي تفتح كل شيء، وتُدرَّب بالانتقال بينهما ببطء وفي إيقاع، لا بعزف كل منهما منفرداً.",
  "ويدرّس محمد ناصر الجيتار أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، للأطفال والكبار، ولديه 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية من جامعة حلوان (2020)."])
P["online-sight-singing-lessons"]=("Online Sight-Singing Lessons","دروس الغناء من النوتة أونلاين","Online sight-singing lessons: read music with your voice","دروس الغناء من النوتة أونلاين: اقرأ الموسيقى بصوتك",
 "Online sight-singing lessons: rhythm first, intervals by name, solfege or numbers, and reading new material every session.",
 "دروس الغناء من النوتة أونلاين: الإيقاع أولاً، والمسافات بالاسم، والسولفيج أو الأرقام، وقراءة مادة جديدة في كل جلسة.",
 ["Sight-singing is the skill that makes a singer independent of recordings. A singer who reads can learn a song from a page in an evening, join a choir or a studio session without being taught every line by ear, and hear what a melody does before singing it.",
  "Lessons start with rhythm, not pitch. The rhythm is clapped and counted out loud, then sung on a single note, before any melody is read. Most beginners who think they cannot sight-sing are reading rhythm badly, and pitch is not the problem at all.",
  "Then intervals, named and measured. A singer who can hear a third, a fifth and an octave and say which is which can find a melody line from a reference note instead of hunting for it. That is the whole mechanism of reading at sight, and it is trainable in a few months of short sessions.",
  "Solfege or numbers, but one of them. Movable-do solfege sings better because vowels carry pitch; numbers transpose more easily because 1 to 7 do not move with the key. The choice matters less than staying with it long enough to become fluent.",
  "Material is new every session. Reading is trained by reading unfamiliar lines, not by repeating the same one until it is memorised, and a lesson that only uses new material is the reason progress is visible from week to week.",
  "Lessons also cover the practical habits: scanning a line before starting for the biggest leap and the accidentals, keeping the eyes a beat ahead of the voice, and continuing through a wrong note instead of stopping, which is the habit that separates a reader from a student.",
  "It is taught alongside ear training and theory, because the three reinforce each other: the ear names what the eye reads, and the theory explains why the line goes where it goes. Moha teaches online, or in person in Cairo by arrangement, in Arabic or English."],
 ["الغناء من النوتة هو المهارة التي تجعل المغني مستقلاً عن التسجيلات. من يقرأ يستطيع تعلم أغنية من صفحة في ليلة، والانضمام إلى كورال أو جلسة تسجيل دون أن يُلقَّن كل سطر بالسمع، وسماع ما يفعله اللحن قبل غنائه.",
  "الدروس تبدأ بالإيقاع لا بالنغمة. الإيقاع يُصفَّق ويُعدّ بصوت عالٍ، ثم يُغنى على نغمة واحدة، قبل قراءة أي لحن. ومعظم المبتدئين الذين يظنون أنهم لا يستطيعون الغناء من النوتة يقرأون الإيقاع بشكل سيئ، والنغمة ليست المشكلة إطلاقاً.",
  "ثم المسافات، مسمّاة ومقيسة. من يسمع الثالثة والخامسة والأوكتاف ويقول أيها أي، يجد سطر اللحن من نغمة مرجعية بدل البحث عنه. وهذا هو أساس القراءة من النظرة الأولى كله، وهو قابل للتدريب في شهور من جلسات قصيرة.",
  "السولفيج أو الأرقام، لكن واحداً منهما. السولفيج المتحرك أسهل في الغناء لأن الحروف الممدودة تحمل النغمة؛ والأرقام أسهل في النقل لأن 1 إلى 7 لا تتحرك مع المقام. والاختيار أقل أهمية من البقاء عليه حتى يصبح تلقائياً.",
  "المادة جديدة في كل جلسة. القراءة تُدرَّب بقراءة أسطر غير مألوفة، لا بتكرار السطر نفسه حتى يُحفظ، والدرس الذي يستخدم مادة جديدة فقط هو سبب أن التقدم مرئي من أسبوع لآخر.",
  "تشمل الدروس العادات العملية أيضاً: مسح السطر قبل البدء بحثاً عن أكبر قفزة وعلامات التحويل، وإبقاء العينين نبضة قبل الصوت، والاستمرار بعد نغمة خاطئة بدل التوقف، وهي العادة التي تفصل القارئ عن الطالب.",
  "تُدرَّس مع التدريب السمعي والنظرية، لأن الثلاثة تعزز بعضها: الأذن تسمي ما تقرأه العين، والنظرية تفسر لماذا يذهب السطر حيث يذهب. ويدرّس محمد ناصر أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية."])
ART["how-to-read-a-chord-chart"]=("How to Read a Chord Chart","كيف تقرأ ورقة الكوردات","How to read a chord chart","كيف تقرأ ورقة الكوردات",
 "How to read a chord chart: what the symbols mean, slash chords, repeats, and how a singer or guitarist uses one in a rehearsal.",
 "كيف تقرأ ورقة الكوردات: ماذا تعني الرموز، وكوردات الشرطة المائلة، والتكرارات، وكيف يستخدمها المغني أو العازف في بروفة.",
 ["A chord chart is not sheet music and it is not meant to be complete. It gives the harmony and the shape of a song, and expects the player to supply the rhythm, the voicing and the accompaniment. That is why two musicians can follow the same chart and sound completely different.",
  "The letter is the chord, the small letters are its quality: C is major, Cm is minor, C7 adds a seventh, Cmaj7 is a different seventh, Csus4 replaces the third. Diminished and half-diminished chords appear mostly in jazz and in Arabic-influenced arrangements, and they are worth learning last rather than first.",
  "A slash is not division. C/G means a C chord with G in the bass, and it is there because the bass note matters to the harmony. Singers should read them, because the bass note is often the note a melody leans on at the end of a phrase.",
  "Repeats and structure are written in words rather than bars: intro, verse, chorus, bridge, tag, and a repeat sign meaning play that section again. A chart that says 4x means four times, and a chart with no structure marks at all is a chart someone wrote for themselves.",
  "The key signature tells you more than the chords do. In G major, G is home and D is the chord that wants to resolve back to it. Knowing which chord is home is what lets a singer find an ending, and what lets a guitarist hear when a substitution will work.",
  "Numbers are the faster language. If a chart is written in Nashville numbers (1 4 5 6m), the song can be moved to any key without rewriting it, which is exactly what a singer needs when the recorded key does not fit. Many players write numbers over the letters for that reason.",
  "In a rehearsal, the useful skill is reading ahead and marking. Find the chord that changes unexpectedly, write the count over it, and note where the song goes to the chorus. A chart marked up in pencil is worth more than a clean one, and a singer who can follow one can rehearse with a band on the first attempt."],
 ["ورقة الكوردات ليست نوتة موسيقية وليست كاملة. تعطي الهارموني وشكل الأغنية، وتتوقع من العازف أن يوفر الإيقاع والتوزيع الصوتي والمصاحبة. ولهذا يستطيع موسيقيان اتباع الورقة نفسها ويبدو كل منهما مختلفاً تماماً.",
  "الحرف هو الكورد، والحروف الصغيرة هي نوعه: C كبير، وCm صغير، وC7 يضيف سابعة، وCmaj7 سابعة مختلفة، وCsus4 يستبدل الثالثة. والكوردات الناقصة والنصف ناقصة تظهر غالباً في الجاز وفي التوزيعات المتأثرة بالموسيقى العربية، وتستحق التعلم أخيراً لا أولاً.",
  "الشرطة المائلة ليست قسماً. C/G تعني كورد C مع G في الباس، وهي موجودة لأن نغمة الباس تهم الهارموني. والمغني يجب أن يقرأها، لأن نغمة الباس هي غالباً النغمة التي تتكئ عليها الجملة في نهاية المقطع.",
  "التكرارات والبنية تُكتب بالكلمات لا بالمازورات: مقدمة، مقطع، كورس، جسر، ختام، وعلامة تكرار تعني أعِد ذلك القسم. والورقة التي تقول 4x تعني أربع مرات، والورقة الخالية من علامات البنية ورقة كتبها صاحبها لنفسه.",
  "علامة المقام تخبرك أكثر من الكوردات. في مقام صول الكبير، صول هي البيت وري هي الكورد الذي يريد العودة إليها. ومعرفة أي كورد هو البيت هي ما يتيح للمغني إيجاد نهاية، وللعازف سماع متى ينجح البديل.",
  "الأرقام لغة أسرع. فإن كانت الورقة بأرقام ناشفيل (1 4 5 6m)، يمكن نقل الأغنية إلى أي مقام دون إعادة كتابتها، وهذا بالضبط ما يحتاجه المغني حين لا يناسب المقام المسجل صوته. وكثير من العازفين يكتبون الأرقام فوق الحروف لهذا السبب.",
  "في البروفة، المهارة المفيدة هي القراءة المسبقة والتعليم. جد الكورد الذي يتغير بشكل غير متوقع، واكتب العدّ فوقه، وسجّل أين تنتقل الأغنية إلى الكورس. والورقة المعلّمة بالقلم أنفع من النظيفة، والمغني الذي يتابع واحدة يستطيع التمرين مع فرقة من المحاولة الأولى."])
P["how-to-read-a-chord-chart"]=ART["how-to-read-a-chord-chart"]
_LB_SLUGS|={"guitar-lessons-for-adults","online-sight-singing-lessons"}
_REL37={
"guitar-lessons-for-adults":('<p>Related: <a href="/guitar-lessons/">Guitar lessons</a> · <a href="/guitar-for-beginners/">Guitar for beginners</a> · <a href="/how-to-read-a-chord-chart/">How to read a chord chart</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-lessons/">دروس الجيتار</a> · <a href="/ar/guitar-for-beginners/">الجيتار للمبتدئين</a> · <a href="/ar/how-to-read-a-chord-chart/">كيف تقرأ ورقة الكوردات</a></p>'),
"online-sight-singing-lessons":('<p>Related: <a href="/sight-singing-for-beginners/">Sight-singing for beginners</a> · <a href="/online-ear-training-lessons/">Online ear training</a> · <a href="/music-theory-for-singers/">Music theory for singers</a></p>','<p>صفحات ذات صلة: <a href="/ar/sight-singing-for-beginners/">الغناء من النوتة للمبتدئين</a> · <a href="/ar/online-ear-training-lessons/">التدريب السمعي أونلاين</a> · <a href="/ar/music-theory-for-singers/">النظرية الموسيقية للمغنين</a></p>'),
"how-to-read-a-chord-chart":('<p>Related: <a href="/music-theory-for-singers/">Music theory for singers</a> · <a href="/guitar-lessons-for-adults/">Guitar lessons for adults</a> · <a href="/blog/">All guides</a></p>','<p>صفحات ذات صلة: <a href="/ar/music-theory-for-singers/">النظرية الموسيقية للمغنين</a> · <a href="/ar/guitar-lessons-for-adults/">دروس الجيتار للكبار</a> · <a href="/ar/blog/">كل المقالات</a></p>'),
"guitar-lessons":('<p>Related: <a href="/guitar-lessons-for-adults/">Guitar lessons for adults</a> · <a href="/guitar-for-beginners/">Guitar for beginners</a> · <a href="/how-to-read-a-chord-chart/">Reading a chord chart</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-lessons-for-adults/">دروس الجيتار للكبار</a> · <a href="/ar/guitar-for-beginners/">الجيتار للمبتدئين</a> · <a href="/ar/how-to-read-a-chord-chart/">قراءة ورقة الكوردات</a></p>'),
"online-ear-training-lessons":('<p>Related: <a href="/online-sight-singing-lessons/">Online sight-singing lessons</a> · <a href="/ear-training-for-singers/">Ear training for singers</a> · <a href="/music-theory-for-singers/">Music theory for singers</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-sight-singing-lessons/">دروس الغناء من النوتة أونلاين</a> · <a href="/ar/ear-training-for-singers/">التدريب السمعي للمغنين</a> · <a href="/ar/music-theory-for-singers/">النظرية الموسيقية للمغنين</a></p>'),
"music-theory-for-singers":('<p>Related: <a href="/online-sight-singing-lessons/">Online sight-singing lessons</a> · <a href="/how-to-read-a-chord-chart/">How to read a chord chart</a> · <a href="/ear-training-for-singers/">Ear training for singers</a></p>','<p>صفحات ذات صلة: <a href="/ar/online-sight-singing-lessons/">دروس الغناء من النوتة أونلاين</a> · <a href="/ar/how-to-read-a-chord-chart/">كيف تقرأ ورقة الكوردات</a> · <a href="/ar/ear-training-for-singers/">التدريب السمعي للمغنين</a></p>')}
_pw37=_HW2.write
class _Cap37:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write37(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw37(s,t)
    cap=_Cap37(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw37(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s25=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s25 in _REL37 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL37[_s25]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s25 in ("guitar-lessons-for-adults","online-sight-singing-lessons"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write37


# --- Depth edit 38: weekly practice plan guide + maqam ear training guide get real sections (2026-12-03) ---
_DEEP38={
"building-a-weekly-practice-plan-for-music-students":{
 "en":[("h2","Why most weekly plans fail"),
  ("p","Not because the student is lazy. They fail because the plan has five goals instead of one, because nothing is written down, because the tempo is never decided in advance, and because a missed day is treated as the end of the plan rather than as a day."),
  ("p","A plan that survives a bad week is worth more than a better plan that does not, and the difference between the two is usually how small the minimum version is."),
  ("h2","One goal, stated as an outcome"),
  ("p","A goal is not \"practise the second movement\". It is \"play bars 9 to 16 at 72 with no stops, three times in a row\". The second version can be failed and passed, which is what makes it useful: at the end of the week the student knows whether it happened."),
  ("p","Everything else in the week is maintenance. One goal, one outcome, and the rest of the time keeps the pieces alive."),
  ("h2","The session in three parts"),
  ("p","Five minutes of warm-up, most of the session on the goal, and a third of it on music the student enjoys and can already play. The last part is not a reward and it is not optional: it is what keeps the instrument associated with pleasure, and it is the part most students drop when they are busy, which is exactly when they need it."),
  ("h2","Slow practice, done properly"),
  ("p","Slow enough to be accurate, with a metronome, in segments short enough to repeat. Hands separately before together, one bar before four, and three clean repeats before any increase in tempo."),
  ("p","The common mistake is practising at a speed where the mistake happens, which teaches the mistake. The other is playing the passage from the beginning every time, which means the hard bar gets practised once and the easy bars get practised twenty times."),
  ("h2","Mixing and grinding"),
  ("p","When something is new, repeat it in isolation until it is roughly right. Once it is roughly right, mix it with the material around it, because that is the condition it has to survive. Intermediate students who only grind stay fluent in the practice room and fall apart in the piece."),
  ("h2","The review day"),
  ("p","One day a week, play through everything without stopping and record it. Then compare with the recording from last week, note one thing that improved and one thing to change, and write both down. The written note is what stops next week's plan from being a copy of this week's."),
  ("h2","Planning for a week that goes wrong"),
  ("p","Decide in advance what the ten-minute version of the session is: the warm-up, the goal at a slow tempo, and nothing else. A student who has a ten-minute version keeps the habit through a bad week; a student whose plan requires forty minutes loses the habit and then the month."),
  ("h2","When progress stalls"),
  ("p","Change one variable, not all of them: the tempo, the size of the segment, hands separately, or the metronome on a different beat. A stall is usually a sign that the same approach has been repeated long enough to stop working, rather than a sign that the student has reached a limit.")],
 "ar":[("h2","لماذا تفشل معظم الخطط الأسبوعية"),
  ("p","ليس لأن الطالب كسول. تفشل لأن الخطة فيها خمسة أهداف لا هدف واحد، ولأن شيئاً لا يُكتب، ولأن السرعة لا تُحدد مسبقاً، ولأن يوماً فائتاً يُعامل كنهاية الخطة لا كيوم."),
  ("p","الخطة التي تصمد في أسبوع سيئ أنفع من خطة أفضل لا تصمد، والفرق بينهما عادةً هو حجم النسخة الدنيا."),
  ("h2","هدف واحد مكتوب كنتيجة"),
  ("p","الهدف ليس \"تدرّب على الحركة الثانية\". الهدف هو \"اعزف المازورات 9 إلى 16 على سرعة 72 دون توقف، ثلاث مرات متتالية\". النسخة الثانية يمكن أن تفشل وتنجح، وهذا ما يجعلها مفيدة: بنهاية الأسبوع يعرف الطالب هل حدث الأمر."),
  ("p","كل ما عدا ذلك في الأسبوع صيانة. هدف واحد ونتيجة واحدة، وباقي الوقت يبقي القطع حية."),
  ("h2","الجلسة في ثلاثة أجزاء"),
  ("p","خمس دقائق إحماء، ومعظم الجلسة على الهدف، وثلثها على موسيقى يستمتع بها الطالب ويستطيع عزفها بالفعل. والجزء الأخير ليس مكافأة وليس اختيارياً: هو ما يبقي الآلة مرتبطة بالمتعة، وهو الجزء الذي يتركه معظم الطلاب حين ينشغلون، وهو بالضبط الوقت الذي يحتاجونه فيه."),
  ("h2","التدريب البطيء، بشكل صحيح"),
  ("p","بطيء بما يكفي للدقة، مع المترونوم، في مقاطع قصيرة تكفي للتكرار. اليدان منفصلتين قبل الاجتماع، ومازورة قبل أربع، وثلاث إعادات نظيفة قبل أي زيادة في السرعة."),
  ("p","الخطأ الشائع أن يتدرب الطالب على سرعة تحدث فيها الأخطاء، فيعلّم الخطأ. والآخر أن يعزف المقطع من بدايته كل مرة، فيتدرب الصعب مرة ويتدرب السهل عشرين مرة."),
  ("h2","الخلط والتكرار الممل"),
  ("p","حين يكون الشيء جديداً، كرره منفرداً حتى يصبح مقبولاً تقريباً. وحين يصبح مقبولاً، اخلطه بالمادة المحيطة به، لأن تلك هي الحالة التي يجب أن يصمد فيها. والطلاب المتوسطون الذين يكررون فقط يبقون طلقاء في غرفة التدريب وينهارون في القطعة."),
  ("h2","يوم المراجعة"),
  ("p","يوماً واحداً في الأسبوع، اعزف كل شيء دون توقف وسجّله. ثم قارن بتسجيل الأسبوع الماضي، وسجّل شيئاً واحداً تحسن وشيئاً واحداً يجب تغييره، واكتب الاثنين. والملاحظة المكتوبة هي ما يمنع خطة الأسبوع القادم من أن تكون نسخة من هذه."),
  ("h2","التخطيط لأسبوع يسوء"),
  ("p","حدد مسبقاً ما هي النسخة ذات العشر دقائق من الجلسة: الإحماء، والهدف بسرعة بطيئة، ولا شيء آخر. الطالب الذي لديه نسخة عشر دقائق يحفظ العادة خلال أسبوع سيئ؛ والطالب الذي تحتاج خطته أربعين دقيقة يفقد العادة ثم الشهر."),
  ("h2","حين يتوقف التقدم"),
  ("p","غيّر متغيراً واحداً لا كل شيء: السرعة، أو حجم المقطع، أو اليدين منفصلتين، أو النقرة على نبضة مختلفة. والتوقف عادةً علامة على أن الطريقة نفسها تكررت مدة كافية لتتوقف عن العمل، لا علامة على أن الطالب وصل حداً.")]},
"ear-training-maqam-intervals-for-oud-and-voice":{
 "en":[("h2","Why maqam intervals resist the piano"),
  ("p","A maqam uses intervals that sit between the ones a piano keyboard can produce. The neutral second and the neutral third are not out of tune and not approximations of the Western intervals: they are their own distances, and a fretted instrument or a keyboard will round them to the nearest key."),
  ("p","That is why the oud, which has no frets, and the voice, which has no keys, are the two instruments the tradition actually trusts. Ear training for maqam is training the ear to hear a distance that no fixed instrument can show you."),
  ("h2","Hearing the neutral interval"),
  ("p","Start against a drone on the tonic. Sing the second degree slightly lower than a major second and slightly higher than a minor second, and hold it. The sensation to learn is the one in between, and it takes a few sessions before the ear stops trying to pull it to one side or the other."),
  ("p","Then compare deliberately: sing the small second, the neutral second and the large second on the same two notes. Naming the three in order is what makes the neutral one recognisable afterwards."),
  ("h2","Sing it before you play it"),
  ("p","The order matters. Sing the note or phrase first, then find it on the oud and check. Playing first and singing after teaches the hand to lead the ear, which is the wrong direction for maqam, where the point is to hear the colour before reproducing it."),
  ("h2","One signature interval per maqam"),
  ("p","Each maqam is recognised by one or two intervals rather than by the whole scale. Bayati has its second degree, Rast its third, Hijaz its augmented second, Saba a fourth that behaves in its own way. Learn the signature interval of one maqam at a time and the rest of the scale follows it."),
  ("p","Trying to learn five maqamat at once produces a singer who can name them and cannot hear the difference, which is the failure mode worth avoiding."),
  ("h2","Drone practice, in steps"),
  ("p","First a drone on the tonic, singing the scale up and down slowly and listening for drift. Then a drone on the fifth, which is harder because the ear has to hold the tonic without hearing it. Then a drone and a short phrase from a real piece, sung against it."),
  ("h2","Transcribing by ear"),
  ("p","Take four bars of a recording, slow it down, and sing it until it is secure, then find it on the oud. Four bars is enough; a whole taqsim is not a beginner exercise. The transcription is where the ear training meets the repertoire, and it is the exercise that makes the maqam audible in a song rather than only in a scale."),
  ("h2","How long it takes"),
  ("p","A few minutes a day, one maqam every two or three weeks. The change is not dramatic from week to week, but after a few months a singer hears a maqam in a song they have never analysed and knows where home is, which is the point of the whole exercise.")],
 "ar":[("h2","لماذا تصعب مسافات المقام على البيانو"),
  ("p","المقام يستخدم مسافات تقع بين ما تستطيع لوحة البيانو إنتاجه. والثانية المحايدة والثالثة المحايدة ليستا نشازاً ولا تقريباً من المسافات الغربية: هما مسافتان بذاتهما، والآلة ذات الفريتات أو اللوحة ستقرّبهما إلى أقرب مفتاح."),
  ("p","ولهذا العود، الخالي من الفريتات، والصوت، الخالي من المفاتيح، هما الآلتان التي يثق بهما التقليد فعلاً. والتدريب السمعي للمقام هو تدريب الأذن على سماع مسافة لا تستطيع آلة ثابتة أن تُظهرها لك."),
  ("h2","سماع المسافة المحايدة"),
  ("p","ابدأ على درون على نغمة الأساس. غنِّ الدرجة الثانية أخفض قليلاً من الثانية الكبيرة وأعلى قليلاً من الثانية الصغيرة، وامسكها. والإحساس الذي يجب تعلمه هو ما بين الاثنين، ويحتاج بضع جلسات قبل أن تتوقف الأذن عن محاولة جذبها إلى أحد الطرفين."),
  ("p","ثم قارن بتعمد: غنِّ الثانية الصغيرة والمحايدة والكبيرة على النغمتين نفسيهما. وتسمية الثلاث بالترتيب هي ما يجعل المحايدة مميزة بعد ذلك."),
  ("h2","غنِّ قبل أن تعزف"),
  ("p","الترتيب مهم. غنِّ النغمة أو الجملة أولاً، ثم جدها على العود وتحقق. والعزف أولاً والغناء بعده يعلّم اليد أن تقود الأذن، وهذا الاتجاه الخطأ في المقام، حيث الهدف سماع اللون قبل إنتاجه."),
  ("h2","مسافة مميزة واحدة لكل مقام"),
  ("p","كل مقام يُعرف بمسافة أو مسافتين لا بالسلم كله. البياتي له درجته الثانية، والراست ثالثته، والحجاز مسافته الثانية المزيدة، والصبا رابعة تتصرف بطريقتها. تعلّم المسافة المميزة لمقام واحد في المرة، ويتبعها باقي السلم."),
  ("p","محاولة تعلم خمسة مقامات معاً تُنتج مغنياً يستطيع تسميتها ولا يسمع الفرق، وهذا هو الفشل الذي يستحق التجنب."),
  ("h2","التدريب على الدرون، خطوة بخطوة"),
  ("p","أولاً درون على نغمة الأساس، وغنِّ السلم صعوداً وهبوطاً ببطء واستمع إلى الانحراف. ثم درون على الخامسة، وهو أصعب لأن الأذن يجب أن تحمل نغمة الأساس دون سماعها. ثم درون وجملة قصيرة من قطعة حقيقية، تُغنى عليه."),
  ("h2","النقل بالسمع"),
  ("p","خذ أربع مازورات من تسجيل، وأبطئه، وغنِّها حتى تستقر، ثم جدها على العود. أربع مازورات تكفي؛ وتقسيم كامل ليس تمرين مبتدئ. والنقل هو حيث يلتقي التدريب السمعي بالريبرتوار، وهو التمرين الذي يجعل المقام مسموعاً في أغنية لا في سلم فقط."),
  ("h2","كم يستغرق"),
  ("p","دقائق قليلة يومياً، ومقام كل أسبوعين أو ثلاثة. والتغير ليس دراماتيكياً من أسبوع لآخر، لكن بعد شهور يسمع المغني مقاماً في أغنية لم يحللها قط ويعرف أين البيت، وهذا هو هدف التمرين كله.")]}}
_pw38=_HW2.write
class _Cap38:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write38(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw38(s,t)
    cap=_Cap38(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw38(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s26=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s26 in _DEEP38 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP38[_s26]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write38

exec(open("gen5.py",encoding="utf-8").read())

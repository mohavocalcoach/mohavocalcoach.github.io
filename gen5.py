def _ins_once(out, chunk):
    """Insert a block once. A page can be written twice in one run (a later pass
    re-reads the built page and adds to it), so without this guard the same
    sections get emitted twice on those pages."""
    if not chunk or chunk in out:
        return out
    return out.replace('<p class="cta">', chunk + '<p class="cta">', 1)

# --- Batch 39: drum lessons for adults + singing lessons for songwriters + how to sing in a band guide (2026-12-04) ---
P["drum-lessons-for-adults"]=("Drum Lessons for Adults","دروس الدرامز للكبار","Drum lessons for adults: coordination is learned","دروس الدرامز للكبار: التنسيق يُتعلم",
 "Drum lessons for adults: the first month, why coordination is learned rather than innate, electronic kit or practice pad, and hearing protection.",
 "دروس الدرامز للكبار: الشهر الأول، ولماذا التنسيق يُتعلم لا يوهب، وطقم إلكتروني أم بادة تدريب، وحماية السمع.",
 ["Adults assume they are too late for drums, and they are usually wrong. Coordination is learned rather than innate, and adult beginners often keep time better than children because they count out loud and understand why a bar has four beats.",
  "The body is the instrument, so the first month is about the body rather than about speed. How to hold the stick, where on the head to strike, wrist rather than whole arm, and a hi-hat foot that stays steady while the hands do something else. Speed arrives later and mostly by itself.",
  "Coordination is built one limb at a time. Each limb gets one job, then two are joined, then the third, and the tempo stays slow until the movement is automatic. A groove played at 60 that does not wobble is worth more than a fill at 120 that does.",
  "The practical limit for adults is usually the room rather than the talent. An electronic kit with headphones solves the neighbours, and a practice pad solves the flat: ten minutes of single strokes and one groove on a pad is a real session, and it is what keeps the hands improving in a week when the kit cannot be set up.",
  "Reading and playing by ear are both taught, and the choice depends on the goal: a drummer heading for a band or a church group needs to read a chart, and a drummer who wants to play along with songs needs the ear more. Most adults end up wanting both, and the order matters less than starting.",
  "Hearing protection is part of the instrument, not an accessory. Cymbals are loud enough to damage hearing over years, and a drummer who cannot hear the top end in ten years will not be able to tune a kit or mix a band. Earplugs made for musicians cut volume without turning the kit to mush.",
  "Lessons cover grip and stroke, the rudiments that are actually used, grooves in the styles the student wants, playing with a metronome and with songs, and reading rhythm. Moha teaches drums online or in person in Cairo by arrangement, in Arabic or English, and has 10 years of teaching experience."],
 ["يفترض الكبار أنهم تأخروا عن الدرامز، ويخطئون عادةً. التنسيق يُتعلم لا يُوهب، والمبتدئ الكبير يحفظ الوقت أفضل من الطفل غالباً لأنه يعدّ بصوت عالٍ ويفهم لماذا للمازورة أربع نبضات.",
  "الجسم هو الآلة، فالشهر الأول عن الجسم لا عن السرعة. كيف تمسك العصا، وأين تضرب على الرأس، والرسغ بدل الذراع كلها، وقدم هاي هات تبقى ثابتة واليدان تفعلان شيئاً آخر. والسرعة تأتي لاحقاً ومن نفسها تقريباً.",
  "التنسيق يُبنى طرفاً واحداً في المرة. كل طرف له مهمة واحدة، ثم يُضاف اثنان، ثم الثالث، والسرعة تبقى بطيئة حتى تصبح الحركة تلقائية. وجروف على 60 لا يهتز أنفع من فيل على 120 يهتز.",
  "الحد العملي عند الكبار هو الغرفة عادةً لا الموهبة. الطقم الإلكتروني بالسماعات يحل مشكلة الجيران، وبادة التدريب تحل الشقة: عشر دقائق من الضربات المفردة وجروف واحد على البادة جلسة حقيقية، وهي ما يجعل اليدين تتحسنان في أسبوع لا يمكن فيه تركيب الطقم.",
  "القراءة والعزف بالسمع يُدرَّسان، والاختيار يعتمد على الهدف: عازف متجه إلى فرقة أو خدمة كنيسة يحتاج قراءة ورقة، وعازف يريد العزف مع الأغاني يحتاج الأذن أكثر. ومعظم الكبار ينتهون إلى رغبة في الاثنين، والترتيب أقل أهمية من البدء.",
  "حماية السمع جزء من الآلة لا ملحق. الصنجات عالية بما يكفي لإتلاف السمع على مدى سنوات، وعازف لا يسمع الطرف العالي بعد عشر سنوات لن يستطيع ضبط طقم أو مزج فرقة. وسدادات الأذن المصنوعة للموسيقيين تقلل الصوت دون تحويل الطقم إلى عجينة.",
  "تشمل الدروس الإمساك والضربة، والروديمنت المستخدمة فعلاً، والجروف في الأنماط التي يريدها الطالب، والعزف مع المترونوم ومع الأغاني، وقراءة الإيقاع. ويدرّس محمد ناصر الدرامز أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، ولديه 10 سنوات من خبرة التدريس."])
P["singing-lessons-for-songwriters"]=("Singing Lessons for Songwriters","دروس غناء لكتّاب الأغاني","Singing lessons for songwriters","دروس غناء لكتّاب الأغاني",
 "Singing lessons for songwriters: finding the key a song belongs in, melodies that fit the voice, and demoing your own songs without damaging it.",
 "دروس غناء لكتّاب الأغاني: إيجاد المقام الذي تنتمي إليه الأغنية، وألحان تناسب الصوت، وتسجيل أعمالك دون إتلاف صوتك.",
 ["Writing a song and singing it are two different skills, and songwriters usually develop the first one and inherit the second. That is why so many good songs sit in a key the writer cannot sing comfortably, with a chorus that climbs to a note they can only reach on a good day.",
  "The first job is mapping the voice: where it is comfortable, where it is loud without effort, where it thins out. Most songwriters have never measured this, and once they have, the melodies they write change by themselves, because they stop writing for an imagined voice and start writing for theirs.",
  "The second is the key. A song is not in a key, it is in a key for a voice. Moving the whole song down two semitones keeps it the same song and often turns an unreachable chorus into a comfortable one, and it is the cheapest fix in songwriting.",
  "Tessitura matters more than range. A song can sit inside a singer's range and still be exhausting, because it spends too long near the top. Writing the verse lower and letting the chorus be the high point is what makes a song singable night after night.",
  "Demos are where voices get hurt. Singing a song twenty times in a row to get a take, at full voice, with no warm-up, is how songwriters lose a week. Three takes, warmed up, with the rest of the arrangement built around the voice take, is the professional habit.",
  "For songwriters who write for other singers, the work is different again: finding the key and the tessitura for someone else's voice, and making a demo that shows the song rather than the singer. A simple, in-tune, well-timed demo gets a song heard; a demo that shows off does not.",
  "Lessons cover range and tessitura, breathing through long phrases, phrasing and where to breathe without breaking the sense of a line, singing while playing guitar or piano, and recording a scratch vocal that is usable. Moha teaches online or in person in Cairo by arrangement, in Arabic or English."],
 ["كتابة الأغنية وغناءها مهارتان مختلفتان، وكتّاب الأغاني يطوّرون الأولى عادةً ويرثون الثانية. ولهذا تقع أغانٍ جيدة كثيرة في مقام لا يستطيع كاتبها غناءه بارتياح، بكورس يصعد إلى نغمة يصلها في يوم جيد فقط.",
  "المهمة الأولى رسم خريطة الصوت: أين هو مريح، وأين يكون عالياً دون جهد، وأين يرقّ. ومعظم الكتّاب لم يقيسوا ذلك قط، وحين يقيسونه تتغير الألحان التي يكتبونها تلقائياً، لأنهم يتوقفون عن الكتابة لصوت متخيل ويبدأون الكتابة لصوتهم.",
  "الثانية هي المقام. الأغنية ليست في مقام، بل في مقام بالنسبة لصوت. ونقل الأغنية كلها درجتين لأسفل يحفظها الأغنية نفسها ويحوّل كورساً بعيداً إلى كورس مريح غالباً، وهو أرخص حل في كتابة الأغاني.",
  "التسيتاتورا أهم من المدى. قد تقع الأغنية داخل مدى المغني وتبقى مُتعبة، لأنها تمضي وقتاً طويلاً قرب الأعلى. وكتابة المقطع أخفض وترك الكورس ليكون القمة هي ما يجعل الأغنية قابلة للغناء ليلة بعد ليلة.",
  "التسجيلات التجريبية هي حيث يُصاب الصوت. غناء الأغنية عشرين مرة متتالية للحصول على تيك، بالصوت الكامل، دون إحماء، هو كيف يفقد الكاتب أسبوعاً. ثلاث محاولات، بعد إحماء، ويُبنى باقي التوزيع حول تيك الصوت، هذه هي العادة المهنية.",
  "ولمن يكتبون لمغنين آخرين، العمل مختلف مرة أخرى: إيجاد المقام والتسيتاتورا لصوت غير صوتك، وتسجيل نسخة تُظهر الأغنية لا المغني. النسخة البسيطة المضبوطة الموزونة تصل إلى الأذن؛ والنسخة الاستعراضية لا تصل.",
  "تشمل الدروس المدى والتسيتاتورا، والتنفس في الجمل الطويلة، والتقسيم وأين تأخذ نفساً دون كسر المعنى، والغناء مع العزف على الجيتار أو البيانو، وتسجيل صوت مبدئي صالح للاستخدام. ويدرّس محمد ناصر أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية."])
ART["how-to-sing-in-a-band"]=("How to Sing in a Band","كيف تغني مع فرقة","How to sing in a band","كيف تغني مع فرقة",
 "How to sing in a band: agreeing the key, count-ins, arrangement, dynamics, monitoring and endings, and why the band has to come down.",
 "كيف تغني مع فرقة: الاتفاق على المقام، والعدّ للبدء، والتوزيع، والديناميكية، والمراقبة، والنهايات، ولماذا يجب أن تخفض الفرقة صوتها.",
 ["Most band problems are decided before anyone plays. The key is one of them: a song rehearsed in one key and played in another at the gig is the most common disaster in live music, and it is avoided by agreeing the key in writing before the rehearsal.",
  "A count-in is a decision rather than a formality. Someone counts, everyone agrees on the tempo, and the singer knows whether the count is for the band or for the vocal entry. Bands that count in badly also tend to end badly, because nobody is listening to the same thing.",
  "The arrangement has to leave a space for the voice. If two guitars and a keyboard are all playing the same chords at the same volume in the same register, the singer has nowhere to sit, and the instinct is to sing louder, which is the wrong fix. The fix is that somebody plays less in the verse.",
  "Dynamics are the singer's main instrument in a band. A chorus sounds big because the verse was small. If the band plays at full volume from the first bar, the singer has nothing left to open up into, and the set sounds flat however well everyone plays.",
  "Monitoring is not a luxury. A singer who cannot hear their own voice will sing flat and push, and pushing through a loud band for an hour is how voices get hurt. Ask for the voice in the monitor at soundcheck, ask for it again if the room fills up, and do not accept a mix where the vocal is buried under the drums.",
  "Cues keep a band together: eye contact before a change, a nod for the last chorus, a raised hand or a foot for the ending. Agreeing the ending in advance is worth ten minutes of rehearsal, because a band that ends together sounds professional even when the rest of the set was ordinary.",
  "Moha teaches this as part of performance preparation, including how to rehearse with a band, what to ask for at soundcheck and how to protect the voice across a long set. Lessons are online, or in person in Cairo by arrangement."],
 ["معظم مشاكل الفرقة تُحسم قبل أن يعزف أحد. المقام واحد منها: أغنية تدرّبت في مقام وعُزفت في آخر على المسرح هي أشهر كارثة في الموسيقى الحية، ويُتجنبها بالاتفاق على المقام كتابةً قبل البروفة.",
  "العدّ للبدء قرار لا إجراء شكلي. أحدهم يعدّ، والجميع يتفق على السرعة، والمغني يعرف هل العدّ للفرقة أم لدخول الصوت. والفرق التي تعدّ بشكل سيئ تنتهي بشكل سيئ أيضاً، لأن لا أحد يستمع إلى الشيء نفسه.",
  "التوزيع يجب أن يترك مساحة للصوت. فإن كانت جيتارتان وكيبورد تعزف الكوردات نفسها بالصوت نفسه وفي المنطقة نفسها، فالمغني بلا مكان، والغريزة أن يغني أعلى، وهذا حل خاطئ. والحل أن يعزف أحدهم أقل في المقطع.",
  "الديناميكية هي آلة المغني الأساسية في الفرقة. الكورس يبدو كبيراً لأن المقطع كان صغيراً. وإن عزفت الفرقة بأقصى صوتها من المازورة الأولى، لا يبقى للمغني ما يفتح عليه، وتصبح الوصلة مسطحة مهما كان العزف جيداً.",
  "المراقبة ليست رفاهية. المغني الذي لا يسمع صوته سيغني نشازاً ويدفع، والدفع خلال فرقة عالية لمدة ساعة هو كيف يُصاب الصوت. اطلب الصوت في المونيتور في الفحص، واطلبه مرة أخرى إن امتلأت القاعة، ولا تقبل مزيجاً يغرق فيه الصوت تحت الدرامز.",
  "الإشارات تحفظ الفرقة معاً: تواصل بالعين قبل التغيير، وإيماءة للكورس الأخير، ويد مرفوعة أو قدم للنهاية. والاتفاق على النهاية مسبقاً يستحق عشر دقائق بروفة، لأن فرقة تنتهي معاً تبدو مهنية حتى لو كان باقي الوصل عادياً.",
  "ويدرّس محمد ناصر ذلك ضمن التحضير للأداء، بما فيه كيف تتدرّب مع فرقة، وماذا تطلب في الفحص الصوتي، وكيف تحمي صوتك خلال وصلة طويلة. الدروس أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-sing-in-a-band"]=ART["how-to-sing-in-a-band"]
_LB_SLUGS|={"drum-lessons-for-adults","singing-lessons-for-songwriters"}
_REL39={
"drum-lessons-for-adults":('<p>Related: <a href="/drums-lessons/">Drum lessons</a> · <a href="/drum-rudiments-and-groove-practice/">Rudiments and groove practice</a> · <a href="/online-drum-lessons/">Online drum lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/drums-lessons/">دروس الدرامز</a> · <a href="/ar/drum-rudiments-and-groove-practice/">الروديمنت والجروف</a> · <a href="/ar/online-drum-lessons/">دروس درامز أونلاين</a></p>'),
"singing-lessons-for-songwriters":('<p>Related: <a href="/choosing-songs-that-fit-your-voice/">Choosing songs that fit your voice</a> · <a href="/singing-while-playing-guitar-or-piano/">Singing while playing</a> · <a href="/recording-your-singing-at-home/">Recording your singing</a></p>','<p>صفحات ذات صلة: <a href="/ar/choosing-songs-that-fit-your-voice/">اختيار أغانٍ تناسب صوتك</a> · <a href="/ar/singing-while-playing-guitar-or-piano/">الغناء مع العزف</a> · <a href="/ar/recording-your-singing-at-home/">تسجيل غنائك في البيت</a></p>'),
"how-to-sing-in-a-band":('<p>Related: <a href="/how-to-sing-with-a-microphone/">Singing with a microphone</a> · <a href="/performance-preparation-for-singers/">Performance preparation</a> · <a href="/singing-lessons-for-songwriters/">Singing for songwriters</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-with-a-microphone/">الغناء بالميكروفون</a> · <a href="/ar/performance-preparation-for-singers/">التحضير للأداء</a> · <a href="/ar/singing-lessons-for-songwriters/">الغناء لكتّاب الأغاني</a></p>'),
"drums-lessons":('<p>Related: <a href="/drum-lessons-for-adults/">Drum lessons for adults</a> · <a href="/drum-rudiments-and-groove-practice/">Rudiments and groove practice</a> · <a href="/drums-teacher-cairo/">Drum teacher in Cairo</a></p>','<p>صفحات ذات صلة: <a href="/ar/drum-lessons-for-adults/">دروس الدرامز للكبار</a> · <a href="/ar/drum-rudiments-and-groove-practice/">الروديمنت والجروف</a> · <a href="/ar/drums-teacher-cairo/">مدرّس درامز في القاهرة</a></p>'),
"performance-preparation-for-singers":('<p>Related: <a href="/how-to-sing-in-a-band/">Singing in a band</a> · <a href="/how-to-sing-with-a-microphone/">Singing with a microphone</a> · <a href="/stage-fright-and-performance-anxiety-for-singers/">Stage fright</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-sing-in-a-band/">الغناء مع فرقة</a> · <a href="/ar/how-to-sing-with-a-microphone/">الغناء بالميكروفون</a> · <a href="/ar/stage-fright-and-performance-anxiety-for-singers/">رهبة المسرح</a></p>'),
"choosing-songs-that-fit-your-voice":('<p>Related: <a href="/singing-lessons-for-songwriters/">Singing for songwriters</a> · <a href="/how-to-find-your-vocal-range/">Finding your vocal range</a> · <a href="/how-to-sing-in-a-band/">Singing in a band</a></p>','<p>صفحات ذات صلة: <a href="/ar/singing-lessons-for-songwriters/">الغناء لكتّاب الأغاني</a> · <a href="/ar/how-to-find-your-vocal-range/">إيجاد مدى صوتك</a> · <a href="/ar/how-to-sing-in-a-band/">الغناء مع فرقة</a></p>')}
_pw39=_HW2.write
class _Cap39:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write39(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw39(s,t)
    cap=_Cap39(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw39(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s27=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s27 in _REL39 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL39[_s27]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s27 in ("drum-lessons-for-adults","singing-lessons-for-songwriters"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write39


# --- Depth edit 40: intervals and chord function guide + ear training guide get real sections (2026-12-04) ---
_DEEP40={
"intervals-and-chord-function-for-intermediate-musicians":{
 "en":[("h2","Intervals, in the order that works"),
  ("p","Start with the octave, because it is the same note and the ear recognises it instantly. Then the fifth, then the third, then the second, then the sixth and seventh, and the fourth somewhere in the middle. The tritone goes last, because it is the one that needs a name before it can be heard."),
  ("p","Sing each interval up from a reference note, then check it on the instrument. Checking afterwards rather than before is what makes the ear do the work; playing first turns the exercise into copying."),
  ("h2","Size is not the whole story: quality"),
  ("p","A third can be major or minor, a fifth perfect, augmented or diminished, and the difference is one semitone. That semitone is the whole difference between a major and a minor chord, which is why interval quality is worth more to an intermediate musician than interval size alone."),
  ("p","Counting semitones is the reliable method and hearing the quality is the goal. Most musicians use the count until the sound takes over, and the count never fully goes away, which is fine."),
  ("h2","Chord function: three jobs, not twelve chords"),
  ("p","In any key, chords have jobs rather than identities. The first chord is home, the fifth is the one that pulls home, the fourth moves away from home, and the sixth is the soft substitute for home. Everything else is a variation on those four jobs."),
  ("p","The pull of the fifth comes from two notes: the seventh degree of the scale, which wants to rise to the tonic, and the fourth degree, which wants to fall to the third. Hearing those two notes move is hearing a cadence, and once a musician hears it, chord charts stop being lists."),
  ("h2","Numbers, in practice"),
  ("p","Writing a song as numbers (1 5 6 4) makes it transposable, comparable and easy to discuss. Two songs with the same numbers are the same harmonic shape, which is why so many songs feel familiar, and why a substitution that works in one usually works in the other."),
  ("p","The exercise worth doing once a week: take a song, write the numbers, play it in a second key, then try replacing one chord with its neighbour in the same function and listen to whether the melody still sits on it."),
  ("h2","Melody against the chord"),
  ("p","A melody note is either a chord tone or it is not. Chord tones sound settled, the notes between them sound like motion, and a note held across a chord change becomes tension that resolves when the harmony moves again. That single idea explains most of what sounds sophisticated in a pop song."),
  ("h2","Where theory stops helping"),
  ("p","Theory describes what happened; it does not decide what should happen next. Phrasing, style and the maqam systems of Arabic music all live outside the Western chord vocabulary, and a musician who applies theory as a rule book writes correct music that nobody wants to hear twice."),
  ("h2","Ten minutes of theory that changes playing"),
  ("p","Sing one interval up and down from a reference, name it, check it. Write the numbers of a song you already play. Try one substitution and decide whether it works. That is the whole exercise, and it is worth more than a chapter of a theory book read without an instrument in hand.")],
 "ar":[("h2","المسافات، بالترتيب الذي يعمل"),
  ("p","ابدأ بالأوكتاف، لأنه النغمة نفسها والأذن تعرفه فوراً. ثم الخامسة، ثم الثالثة، ثم الثانية، ثم السادسة والسابعة، والرابعة في مكان ما في الوسط. والتريتون أخيراً، لأنه المسافة التي تحتاج اسماً قبل أن تُسمع."),
  ("p","غنِّ كل مسافة صعوداً من نغمة مرجعية، ثم تحقق منها على الآلة. والتحقق بعد الغناء لا قبله هو ما يجعل الأذن تقوم بالعمل؛ والعزف أولاً يحوّل التمرين إلى تقليد."),
  ("h2","الحجم ليس كل شيء: النوع"),
  ("p","الثالثة قد تكون كبيرة أو صغيرة، والخامسة تامة أو مزيدة أو ناقصة، والفرق نصف درجة. وذلك النصف هو الفرق كله بين كورد كبير وصغير، ولهذا نوع المسافة أنفع للموسيقي المتوسط من حجمها وحده."),
  ("p","عدّ أنصاف الدرجات هو الطريقة الموثوقة، وسماع النوع هو الهدف. ومعظم الموسيقيين يستخدمون العدّ حتى يتولى السمع الأمر، والعدّ لا يختفي تماماً، وهذا لا بأس به."),
  ("h2","وظيفة الكورد: ثلاث وظائف لا اثنا عشر كورداً"),
  ("p","في أي مقام، للكوردات وظائف لا هويات. الكورد الأول هو البيت، والخامس هو الذي يشد إلى البيت، والرابع يبتعد عن البيت، والسادس بديل رقيق للبيت. وما عدا ذلك تنويع على هذه الوظائف الأربع."),
  ("p","شدّ الخامس يأتي من نغمتين: الدرجة السابعة من السلم، التي تريد الصعود إلى الأساس، والدرجة الرابعة، التي تريد الهبوط إلى الثالثة. وسماع هاتين النغمتين يتحركان هو سماع الكادنس، وحين يسمعه الموسيقي تتوقف أوراق الكوردات عن أن تكون قوائم."),
  ("h2","الأرقام، عملياً"),
  ("p","كتابة الأغنية بالأرقام (1 5 6 4) تجعلها قابلة للنقل والمقارنة وسهلة النقاش. وأي أغنيتين بالأرقام نفسها لهما الشكل الهارموني نفسه، ولهذا تبدو أغانٍ كثيرة مألوفة، ولهذا يعمل البديل الذي ينجح في واحدة عادةً في الأخرى."),
  ("p","التمرين الذي يستحق مرة أسبوعياً: خذ أغنية، واكتب أرقامها، واعزفها في مقام ثانٍ، ثم حاول استبدال كورد بجاره في الوظيفة نفسها واستمع هل يبقى اللحن عليه."),
  ("h2","اللحن أمام الكورد"),
  ("p","نغمة اللحن إما من نغمات الكورد أو ليست منها. نغمات الكورد تبدو مستقرة، والنغمات بينها تبدو حركة، والنغمة الممسوكة عبر تغيير الكورد تصبح شداً يزول حين تتحرك الهارموني مرة أخرى. وهذه الفكرة وحدها تفسر معظم ما يبدو متطوراً في أغنية بوب."),
  ("h2","حيث تتوقف النظرية عن المساعدة"),
  ("p","النظرية تصف ما حدث؛ ولا تقرر ما يجب أن يحدث بعده. والتقسيم والأسلوب وأنظمة المقام في الموسيقى العربية كلها خارج مفردات الكورد الغربية، والموسيقي الذي يستخدم النظرية كدفتر قواعد يكتب موسيقى صحيحة لا يريد أحد سماعها مرتين."),
  ("h2","عشر دقائق نظرية تغيّر العزف"),
  ("p","غنِّ مسافة واحدة صعوداً وهبوطاً من مرجع، وسمِّها، وتحقق منها. اكتب أرقام أغنية تعزفها بالفعل. جرّب بديلاً واحداً وقرر هل ينجح. هذا هو التمرين كله، وأنفع من فصل في كتاب نظرية يُقرأ دون آلة في اليد.")]},
"ear-training-for-singers":{
 "en":[("h2","What ear training actually trains"),
  ("p","Four separate things, usually mixed together: matching a pitch with the voice, recognising an interval, hearing harmony underneath a melody, and hearing a note in the head before singing it. The last one is the one that makes singers reliable, and it is trained last and least often."),
  ("p","Naming all four matters because progress is uneven. A singer can be excellent at matching and hopeless at harmony, and the practice that fixes one is not the practice that fixes the other."),
  ("h2","Pitch matching, precisely"),
  ("p","Play a note, listen until it is in the ear, then sing it softly on an open vowel. Soft matters: a quiet voice can be adjusted, a loud one is already committed. Then decide whether the note you sang was above, below or on the pitch, and slide towards it rather than jumping."),
  ("p","The glide is the technique that makes this work. Singing a slow slide from wherever you are to the target teaches the ear the distance, and after a few weeks the slide gets shorter until the note arrives directly."),
  ("h2","The reference habit"),
  ("p","Before singing a song, find its tonic: play it, sing it, and hold it for a moment. Singers who do this are in tune from the first note; singers who start from whatever note comes out of their mouth spend the first line finding the key in public."),
  ("p","A drone is the cheapest reference and the most useful. Singing a scale against a drone exposes every note that is slightly off, in a way that singing with a piano does not, because the piano gives you the answer."),
  ("h2","Intervals by name"),
  ("p","Learn intervals up from a reference note and name them out loud. Many singers use the opening of a familiar song as an anchor, which works and is worth using early, but the anchors should fade: an ear that needs a song to find a fifth is slower than one that just hears it."),
  ("h2","Singing back melodies"),
  ("p","Three or four notes at a time, steps before leaps, and without the instrument for the second attempt. The instrument is a check, not a support. Melodies that move by step teach the scale; melodies with leaps teach intervals, and both are needed."),
  ("h2","Hearing harmony"),
  ("p","Two exercises do most of the work: sing the third above a melody while it plays, and sing the root while a chord is held. Both are uncomfortable at first, because the ear is being asked to hold one note against another rather than follow the tune."),
  ("h2","Five minutes, every day"),
  ("p","Two minutes of matching, two of intervals, one of singing back a melody. Record one minute a week and keep the files: the improvement is invisible day to day and obvious over a month, and the recordings are the only way to hear it."),
  ("h2","When it is not improving"),
  ("p","Almost always one of three things: the material is too hard, the tempo of the exercise is too fast, or the singer is checking with the instrument before singing instead of after. All three are fixable, and none of them means the singer has no ear.")],
 "ar":[("h2","ما يدرّبه التدريب السمعي فعلاً"),
  ("p","أربعة أشياء منفصلة، تختلط عادةً: مطابقة نغمة بالصوت، وتمييز مسافة، وسماع الهارموني تحت اللحن، وسماع النغمة في الرأس قبل غنائها. والأخيرة هي ما يجعل المغنين موثوقين، وهي آخر ما يُدرَّب وأقل ما يُدرَّب."),
  ("p","تسمية الأربعة مهمة لأن التقدم متفاوت. قد يكون المغني ممتازاً في المطابقة وعاجزاً في الهارموني، والتمرين الذي يصلح واحدة ليس التمرين الذي يصلح الأخرى."),
  ("h2","مطابقة النغمة، بدقة"),
  ("p","اعزف نغمة، واستمع حتى تدخل الأذن، ثم غنِّها بهدوء على حرف ممدود. والهدوء مهم: الصوت الهادئ يمكن تعديله، والعالي محسوم بالفعل. ثم قرر هل خرجت النغمة أعلى أم أقل أم على الضبط، وانزلق نحوها بدل القفز."),
  ("p","الانزلاق هو التقنية التي تجعل ذلك يعمل. غناء انزلاق بطيء من حيث أنت إلى الهدف يعلّم الأذن المسافة، وبعد أسابيع يقصر الانزلاق حتى تصل النغمة مباشرة."),
  ("h2","عادة المرجع"),
  ("p","قبل غناء أغنية، جد نغمة أساسها: اعزفها، وغنِّها، وامسكها لحظة. والمغنون الذين يفعلون ذلك مضبوطون من النغمة الأولى؛ ومن يبدأ من النغمة التي تخرج من فمه يقضي السطر الأول في البحث عن المقام أمام الناس."),
  ("p","الدرون أرخص مرجع وأنفعها. غناء سلم على درون يكشف كل نغمة منحرفة قليلاً، بطريقة لا يفعلها الغناء مع بيانو، لأن البيانو يعطيك الجواب."),
  ("h2","المسافات بالاسم"),
  ("p","تعلّم المسافات صعوداً من نغمة مرجعية وسمِّها بصوت عالٍ. وكثير من المغنين يستخدمون افتتاحية أغنية مألوفة كمرتكز، وهذا يعمل ويستحق الاستخدام مبكراً، لكن المرتكزات يجب أن تخف: الأذن التي تحتاج أغنية لتجد خامسة أبطأ من التي تسمعها."),
  ("h2","إعادة غناء الألحان"),
  ("p","ثلاث أو أربع نغمات في المرة، بالدرجات قبل القفزات، ودون الآلة في المحاولة الثانية. الآلة فحص لا سند. والألحان التي تتحرك بالدرجات تعلّم السلم؛ والتي فيها قفزات تعلّم المسافات، والاثنان مطلوبان."),
  ("h2","سماع الهارموني"),
  ("p","تمرينان يقومان بمعظم العمل: غنِّ الثالثة فوق لحن وهو يُعزف، وغنِّ الأساس وكورد ممسوك. وكلاهما غير مريح في البداية، لأن الأذن يُطلب منها أن تحمل نغمة أمام أخرى بدل أن تتبع اللحن."),
  ("h2","خمس دقائق كل يوم"),
  ("p","دقيقتان مطابقة، ودقيقتان مسافات، ودقيقة إعادة لحن. سجّل دقيقة أسبوعياً واحفظ الملفات: التحسن غير مرئي يوماً بيوم وواضح على مدى شهر، والتسجيلات هي الطريقة الوحيدة لسماعه."),
  ("h2","حين لا يتحسن"),
  ("p","أحد ثلاثة دائماً تقريباً: المادة أصعب من اللازم، أو سرعة التمرين عالية، أو المغني يتحقق بالآلة قبل الغناء لا بعده. والثلاثة قابلة للإصلاح، ولا واحد منها يعني أن المغني بلا أذن.")]}}
_pw40=_HW2.write
class _Cap40:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write40(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw40(s,t)
    cap=_Cap40(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw40(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s28=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s28 in _DEEP40 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP40[_s28]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write40

# --- Batch 41: guitar lessons for teens + piano lessons for teens + how to practice guitar for beginners guide (2026-12-04) ---
P["guitar-lessons-for-teens"]=("Guitar Lessons for Teens","دروس الجيتار للمراهقين","Guitar lessons for teens: songs first, skills underneath","دروس جيتار للمراهقين: الأغاني أولاً والمهارة تحتها",
 "Guitar lessons for teens: starting with songs they care about, sore fingers, practice that fits a school week, and building real skills underneath.",
 "دروس الجيتار للمراهقين: البدء بأغانٍ يهتم بها الطالب، وألم الأصابع، وتدريب يناسب أسبوع المدرسة، وبناء مهارة حقيقية تحت الأغاني.",
 ["Teenagers rarely start guitar because they want to learn guitar. They start because of one song, one player or one friend, and the lessons that work are the ones that take that reason seriously instead of replacing it with a method book.",
  "The first goal is a song the student recognises, played in a simplified form within the first weeks. A few chords and a steady strum are enough for a surprising number of songs, and hearing the real thing come out of the guitar is what makes the student pick it up again on Wednesday.",
  "Skills go underneath the songs without being announced. Clean chord changes, a steady right hand, counting, and a little reading of chord charts are all taught through the repertoire the student chose, so the song becomes the exercise.",
  "Sore fingertips in the first two weeks are normal, and short sessions are kinder than long ones. Ten focused minutes on four days beats an hour on Saturday, because skin and muscle memory both build between sessions rather than during them.",
  "A school week is crowded, so the practice plan has to be small enough to survive exams. One chord change, one strumming pattern and one section of the song is a plan a teenager can finish, and finishing is what keeps the habit alive.",
  "Acoustic or electric depends on the music the student loves, and either works for learning. What matters more is that the guitar is playable: strings at a sensible height, tuned, and within reach, not in a case under the bed.",
  "Lessons cover chords and changes, strumming and rhythm, reading chord charts, playing along with recordings, and basic theory when it helps the song. Moha teaches guitar online, or in person in Cairo by arrangement, in Arabic or English, and has 10 years of teaching experience."],
 ["نادراً ما يبدأ المراهق الجيتار لأنه يريد تعلم الجيتار. يبدأ بسبب أغنية أو عازف أو صديق، والدروس التي تنجح هي التي تأخذ هذا السبب بجدية بدل أن تستبدله بكتاب منهج.",
  "الهدف الأول أغنية يعرفها الطالب، تُعزف بشكل مبسّط خلال الأسابيع الأولى. عدد قليل من الكوردات وضربة منتظمة يكفيان لعدد مدهش من الأغاني، وسماع الأغنية الحقيقية تخرج من الجيتار هو ما يجعل الطالب يعود إليه يوم الأربعاء.",
  "المهارة تذهب تحت الأغاني دون إعلان. تغيير الكوردات بنظافة، ويد يمنى ثابتة، والعدّ، وقدر من قراءة جداول الكوردات، كلها تُدرَّس من خلال الأغاني التي اختارها الطالب، فتصبح الأغنية هي التمرين.",
  "ألم أطراف الأصابع في الأسبوعين الأولين طبيعي، والجلسات القصيرة ألطف من الطويلة. عشر دقائق مركزة في أربعة أيام أفضل من ساعة يوم السبت، لأن الجلد وذاكرة العضلات يُبنيان بين الجلسات لا أثناءها.",
  "أسبوع المدرسة مزدحم، فيجب أن تكون خطة التدريب صغيرة بما يكفي لتصمد في الامتحانات. تغيير كورد واحد ونمط ضرب واحد ومقطع واحد من الأغنية خطة يستطيع المراهق إنهاءها، والإنهاء هو ما يُبقي العادة حية.",
  "أكوستيك أم كهربائي يعتمد على الموسيقى التي يحبها الطالب، وكلاهما يصلح للتعلم. الأهم أن يكون الجيتار صالحاً للعزف: الأوتار على ارتفاع معقول، ومضبوطاً، وفي متناول اليد، لا في علبته تحت السرير.",
  "تشمل الدروس الكوردات وتغييرها، والضرب والإيقاع، وقراءة جداول الكوردات، والعزف مع التسجيلات، ونظرية أساسية حين تفيد الأغنية. ويدرّس محمد ناصر الجيتار أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، ولديه 10 سنوات من خبرة التدريس."])
P["piano-lessons-for-teens"]=("Piano Lessons for Teens","دروس البيانو للمراهقين","Piano lessons for teens: playing what they actually listen to","دروس بيانو للمراهقين: عزف ما يستمعون إليه فعلاً",
 "Piano lessons for teens: playing music they like, reading without dread, chords and melody together, and a practice routine that fits a school week.",
 "دروس البيانو للمراهقين: عزف موسيقى يحبونها، وقراءة بلا رهبة، والكوردات واللحن معاً، وروتين تدريب يناسب أسبوع المدرسة.",
 ["A teenager who comes to piano after years of being told to practise needs a different lesson from a seven-year-old. The student has opinions about music, limited time and little patience for pieces that sound like exercises, and the lesson has to respect all three.",
  "Pieces are chosen together. Some come from the music the student listens to, some from the repertoire that builds the hands, and the mix shifts according to what keeps the student coming back. A student who plays one piece they love will tolerate a scale for the sake of it.",
  "Reading is taught without dread. Notes on the staff are learned in small groups, tied to pieces the student wants to play, and checked with short reading exercises rather than long drills. Fluent reading comes from reading something new every week, not from re-reading the same page.",
  "Chords and melody together are the skill most teenagers want and few are taught. A left hand that plays chord shapes under a right-hand tune turns a lead sheet into a full sound, and it is also the shortest route to accompanying a singer or a friend.",
  "Hands are checked early. Wrist height, curved fingers and relaxed shoulders prevent the tension that makes fast passages stall, and a teenager who sits growing taller at the same piano has to recheck seat height every few months.",
  "Practice has to fit a school week. Fifteen minutes on five days, with one clear target for each day, is more useful than an hour that never happens. A keyboard with weighted keys is enough at home, and a plain notebook for the week's targets is enough to keep it honest.",
  "Lessons cover repertoire, reading, chords and accompaniment, scales and technique in small doses, playing by ear, and basic theory. Moha teaches piano online, or in person in Cairo by arrangement, in Arabic or English, and has 10 years of teaching experience."],
 ["المراهق الذي يأتي إلى البيانو بعد سنوات من قول «تدرّب» يحتاج درساً مختلفاً عن طفل في السابعة. للطالب آراء في الموسيقى، ووقت محدود، وصبر قليل على مقطوعات تبدو كتمارين، والدرس يجب أن يحترم الثلاثة.",
  "تُختار المقطوعات معاً. بعضها من الموسيقى التي يستمع إليها الطالب، وبعضها من المقطوعات التي تبني اليدين، ويتغير المزيج بحسب ما يُبقي الطالب قادماً. والطالب الذي يعزف مقطوعة واحدة يحبها سيتحمل سلّماً من أجلها.",
  "القراءة تُدرَّس بلا رهبة. تُتعلم النغمات على المدرج في مجموعات صغيرة مرتبطة بمقطوعات يريد الطالب عزفها، وتُراجع بتمارين قراءة قصيرة لا بتدريبات طويلة. والقراءة الطلقة تأتي من قراءة شيء جديد كل أسبوع لا من إعادة الصفحة نفسها.",
  "الكوردات واللحن معاً هي المهارة التي يريدها معظم المراهقين ويُعلَّمها القليل. يد يسرى تعزف أشكال الكوردات تحت لحن اليد اليمنى تحوّل ورقة اللحن إلى صوت كامل، وهي أقصر طريق إلى مرافقة مغنٍّ أو صديق.",
  "تُفحص اليدان مبكراً. ارتفاع الرسغ والأصابع المقوسة والكتفان المرتخيان تمنع التوتر الذي يُوقف المقاطع السريعة، والمراهق الذي يطول على البيانو نفسه عليه أن يراجع ارتفاع المقعد كل بضعة أشهر.",
  "يجب أن يناسب التدريب أسبوع المدرسة. خمس عشرة دقيقة في خمسة أيام، بهدف واضح لكل يوم، أنفع من ساعة لا تحدث. وكيبورد بمفاتيح موزونة يكفي في البيت، ودفتر بسيط لأهداف الأسبوع يكفي ليبقي الأمر صادقاً.",
  "تشمل الدروس المقطوعات، والقراءة، والكوردات والمرافقة، والسلالم والتقنية بجرعات صغيرة، والعزف بالسمع، ونظرية أساسية. ويدرّس محمد ناصر البيانو أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية، ولديه 10 سنوات من خبرة التدريس."])
ART["how-to-practice-guitar-for-beginners"]=("How to Practice Guitar for Beginners","كيف تتدرب على الجيتار للمبتدئين","How to practice guitar as a beginner","كيف تتدرب على الجيتار كمبتدئ",
 "How to practice guitar as a beginner: short sessions, one change at a time, slow tempos, a metronome, and how to tell if practice is working.",
 "كيف تتدرب على الجيتار كمبتدئ: جلسات قصيرة، وتغيير واحد في المرة، وسرعات بطيئة، ومترونوم، وكيف تعرف أن التدريب يعمل.",
 ["Most beginners practise too long and too fast. Fifteen minutes with a clear target does more than an hour of strumming through songs, because the hands learn from repetition of one small movement and not from variety.",
  "Start with one chord change. Pick two chords, switch between them slowly, and count how many clean changes fit into a minute. The number is boring and exact, and it is the best measure a beginner has of whether practice is working.",
  "Slow is the working speed. A change that is clean at 50 beats per minute and sloppy at 90 should be practised at 50 until the fingers arrive together, then raised in small steps. Speed that is built on mistakes has to be unlearned later.",
  "Use a metronome, even a free phone one. It tells the truth about rushing and stopping at the hard change, and a beginner who plays a few minutes a day against a click develops steadier time than one who never does.",
  "Check the right hand as well. A steady down-and-up motion that continues even when the left hand is late is worth more than a perfect chord with a stopped strum, because songs are made of rhythm first.",
  "End each session by playing something you like, even badly. It keeps the reason for practising in view, and it separates the work from the enjoyment so that neither cancels the other.",
  "If practice is not improving, the cause is usually one of three: the target is too big, the tempo is too fast, or the guitar is hard to play because of high strings or poor tuning. All three can be fixed, and none of them means the student has no ability. Moha teaches this online, or in person in Cairo by arrangement."],
 ["معظم المبتدئين يتدربون طويلاً وبسرعة. خمس عشرة دقيقة بهدف واضح تفعل أكثر من ساعة من العزف السريع على الأغاني، لأن اليدين تتعلمان من تكرار حركة صغيرة واحدة لا من التنويع.",
  "ابدأ بتغيير كورد واحد. اختر كوردين، وبدّل بينهما ببطء، وعُدّ كم تغييراً نظيفاً يتسع له الدقيقة. الرقم مملّ ودقيق، وهو أفضل مقياس عند المبتدئ لمعرفة هل التدريب يعمل.",
  "البطء هو سرعة العمل. تغيير نظيف على 50 نبضة في الدقيقة ومهزوز على 90 يجب أن يُتدرَّب على 50 حتى تصل الأصابع معاً، ثم يُرفع بخطوات صغيرة. والسرعة المبنية على الأخطاء يجب نسيانها لاحقاً.",
  "استخدم مترونوم، ولو تطبيقاً مجانياً على الهاتف. هو يقول الحقيقة عن التسرع والتوقف عند التغيير الصعب، والمبتدئ الذي يعزف بضع دقائق يومياً مع النقر ينمّي وقتاً أثبت ممن لا يفعل.",
  "افحص اليد اليمنى أيضاً. حركة نزول وصعود ثابتة تستمر حتى حين تتأخر اليد اليسرى أنفع من كورد مثالي مع ضربة متوقفة، لأن الأغاني مصنوعة من الإيقاع أولاً.",
  "اختم كل جلسة بعزف شيء تحبه، ولو بشكل سيئ. هذا يُبقي سبب التدريب أمامك، ويفصل العمل عن المتعة فلا يلغي أحدهما الآخر.",
  "إن لم يتحسن التدريب فالسبب غالباً أحد ثلاثة: الهدف كبير جداً، أو السرعة عالية، أو الجيتار صعب العزف بسبب ارتفاع الأوتار أو سوء الضبط. والثلاثة قابلة للإصلاح، ولا واحد منها يعني أن الطالب بلا قدرة. ويدرّس محمد ناصر ذلك أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-practice-guitar-for-beginners"]=ART["how-to-practice-guitar-for-beginners"]
_LB_SLUGS|={"guitar-lessons-for-teens","piano-lessons-for-teens"}
_REL41={
"guitar-lessons-for-teens":('<p>Related: <a href="/guitar-lessons/">Guitar lessons</a> · <a href="/how-to-practice-guitar-for-beginners/">How to practice guitar</a> · <a href="/singing-lessons-for-teens/">Singing lessons for teens</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-lessons/">دروس الجيتار</a> · <a href="/ar/how-to-practice-guitar-for-beginners/">كيف تتدرب على الجيتار</a> · <a href="/ar/singing-lessons-for-teens/">دروس غناء للمراهقين</a></p>'),
"piano-lessons-for-teens":('<p>Related: <a href="/piano-lessons/">Piano lessons</a> · <a href="/how-to-practice-piano-for-beginners/">How to practice piano</a> · <a href="/singing-lessons-for-teens/">Singing lessons for teens</a></p>','<p>صفحات ذات صلة: <a href="/ar/piano-lessons/">دروس البيانو</a> · <a href="/ar/how-to-practice-piano-for-beginners/">كيف تتدرب على البيانو</a> · <a href="/ar/singing-lessons-for-teens/">دروس غناء للمراهقين</a></p>'),
"how-to-practice-guitar-for-beginners":('<p>Related: <a href="/guitar-for-beginners/">Guitar for beginners</a> · <a href="/guitar-clean-chord-changes-and-barre-chords/">Clean chord changes</a> · <a href="/how-to-read-a-chord-chart/">Reading a chord chart</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-for-beginners/">الجيتار للمبتدئين</a> · <a href="/ar/guitar-clean-chord-changes-and-barre-chords/">تغيير الكوردات بنظافة</a> · <a href="/ar/how-to-read-a-chord-chart/">قراءة جدول الكوردات</a></p>'),
"guitar-lessons":('<p>Related: <a href="/guitar-lessons-for-teens/">Guitar lessons for teens</a> · <a href="/guitar-lessons-for-adults/">Guitar lessons for adults</a> · <a href="/how-to-practice-guitar-for-beginners/">How to practice guitar</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-lessons-for-teens/">دروس الجيتار للمراهقين</a> · <a href="/ar/guitar-lessons-for-adults/">دروس الجيتار للكبار</a> · <a href="/ar/how-to-practice-guitar-for-beginners/">كيف تتدرب على الجيتار</a></p>'),
"piano-lessons":('<p>Related: <a href="/piano-lessons-for-teens/">Piano lessons for teens</a> · <a href="/piano-lessons-for-adults/">Piano lessons for adults</a> · <a href="/how-to-practice-piano-for-beginners/">How to practice piano</a></p>','<p>صفحات ذات صلة: <a href="/ar/piano-lessons-for-teens/">دروس البيانو للمراهقين</a> · <a href="/ar/piano-lessons-for-adults/">دروس البيانو للكبار</a> · <a href="/ar/how-to-practice-piano-for-beginners/">كيف تتدرب على البيانو</a></p>'),
"singing-lessons-for-teens":('<p>Related: <a href="/guitar-lessons-for-teens/">Guitar lessons for teens</a> · <a href="/piano-lessons-for-teens/">Piano lessons for teens</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-lessons-for-teens/">دروس الجيتار للمراهقين</a> · <a href="/ar/piano-lessons-for-teens/">دروس البيانو للمراهقين</a></p>'),
}
_pw41=_HW2.write
class _Cap41:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write41(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw41(s,t)
    cap=_Cap41(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw41(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s41=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s41 in _REL41 and "Related:" not in out and "صفحات ذات صلة" not in out:
        _en,_ar=_REL41[_s41]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    if _s41 in ("guitar-lessons-for-teens","piano-lessons-for-teens"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write41
_XL41={"guitar-lessons":(' · <a href="/guitar-lessons-for-teens/">Guitar lessons for teens</a> · <a href="/how-to-practice-guitar-for-beginners/">How to practice guitar</a>',' · <a href="/ar/guitar-lessons-for-teens/">دروس الجيتار للمراهقين</a> · <a href="/ar/how-to-practice-guitar-for-beginners/">كيف تتدرب على الجيتار</a>'),
"piano-lessons":(' · <a href="/piano-lessons-for-teens/">Piano lessons for teens</a>',' · <a href="/ar/piano-lessons-for-teens/">دروس البيانو للمراهقين</a>'),
"singing-lessons-for-teens":(' · <a href="/guitar-lessons-for-teens/">Guitar lessons for teens</a> · <a href="/piano-lessons-for-teens/">Piano lessons for teens</a>',' · <a href="/ar/guitar-lessons-for-teens/">دروس الجيتار للمراهقين</a> · <a href="/ar/piano-lessons-for-teens/">دروس البيانو للمراهقين</a>')}
_pw41b=_HW2.write
class _Cap41b:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write41b(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw41b(s,t)
    cap=_Cap41b(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw41b(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _sx=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _sx in _XL41 and "for-teens/" not in out.split("</main>")[0][-1500:] :
        _x=_XL41[_sx][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0 and (out.rfind("Related:")>0 or out.rfind("صفحات ذات صلة")>0):
            out=out[:_i]+_x+out[_i:]
    return s.f.write(out)
_HW2.write=_write41b

# --- Depth edit 42: music theory basics + how to read music get real sections (2026-12-04) ---
_DEEP42={
"music-theory-basics":{
 "en":[("h2","What theory is for"),
  ("p","Theory describes what musicians already do, so it is most useful when it follows the music rather than leads it. Learn a piece by ear or by hand first, then ask why it sounds the way it does, and the rule you find will stay because it explains something you have heard."),
  ("h2","Why the major scale is built that way"),
  ("p","The pattern whole, whole, half, whole, whole, whole, half is the shape that puts the half steps between the third and fourth notes and between the seventh and eighth. Those two half steps are what pull the ear towards the fourth note and the top note, and that pull is what makes a scale sound like it is going somewhere."),
  ("h2","Keys and the notes that belong"),
  ("p","A key is a set of seven notes that belong together, and a song in that key mostly stays inside them. Knowing the key tells a guitarist or pianist which chords are likely, tells a singer which notes are safe, and tells everyone which note will feel like home when the song ends."),
  ("h2","Chords come from the scale"),
  ("p","Stack every other note of a major scale and you get a chord on each step: three of them major, three minor and one diminished. The first, fourth and fifth are the major ones, which is why so many songs are built on just those three. Numbering chords by step rather than by name is also what lets a musician move a song to another key quickly."),
  ("h2","Major and minor"),
  ("p","The difference between a major and a minor chord is one note: the third is a semitone lower in the minor chord. That single semitone is the reason one sounds bright and the other darker, and it is why intervals are worth learning early."),
  ("h2","A sensible order to learn it in"),
  ("p","Notes and the staff, then rhythm and the time signature, then the major scale, then intervals, then chords in one key, then a second key. Each step uses the one before, and a student who skips ahead usually comes back for the gap. Ten minutes of theory next to ten minutes of playing works better than an hour of either."),
  ("h2","Theory for oud and Arabic voice"),
  ("p","Arabic music uses maqamat, which include intervals smaller than a semitone that the Western staff does not write, so the notation is a guide and the ear is the authority. The ideas of scale, interval and rhythm still carry over, and a student who knows both systems can read a lead sheet and still play a taqsim by feel. Moha teaches theory online, or in person in Cairo by arrangement.")],
 "ar":[("h2","ما فائدة النظرية"),
  ("p","النظرية تصف ما يفعله الموسيقيون أصلاً، فهي أنفع حين تتبع الموسيقى لا حين تقودها. تعلّم المقطوعة بالسمع أو باليد أولاً، ثم اسأل لماذا تبدو هكذا، والقاعدة التي تجدها ستبقى لأنها تفسر شيئاً سمعته."),
  ("h2","لماذا يُبنى السلم الكبير هكذا"),
  ("p","النمط: بعد كامل، كامل، نصف، كامل، كامل، كامل، نصف هو الشكل الذي يضع نصفي البعد بين النغمة الثالثة والرابعة وبين السابعة والثامنة. وهذان النصفان هما ما يشدّ الأذن نحو النغمة الرابعة والنغمة العليا، وهذا الشد هو ما يجعل السلم يبدو ذاهباً إلى مكان."),
  ("h2","المقامات والنغمات التي تنتمي إليها"),
  ("p","المقام الغربي (الـ key) مجموعة من سبع نغمات تنتمي معاً، والأغنية فيه تبقى غالباً داخلها. ومعرفته تخبر عازف الجيتار أو البيانو أي الكوردات محتملة، وتخبر المغني أي النغمات آمنة، وتخبر الجميع أي نغمة ستبدو كالبيت حين تنتهي الأغنية."),
  ("h2","الكوردات تأتي من السلم"),
  ("p","ضع فوق كل نغمة نغمة تخطّيها في السلم الكبير فيظهر كورد على كل درجة: ثلاثة كبيرة وثلاثة صغيرة وواحد منقوص. والأول والرابع والخامس هي الكبيرة، ولهذا تُبنى أغانٍ كثيرة على هذه الثلاثة فقط. وترقيم الكوردات بالدرجة لا بالاسم هو ما يتيح للموسيقي نقل الأغنية إلى مقام آخر بسرعة."),
  ("h2","الكبير والصغير"),
  ("p","الفرق بين الكورد الكبير والصغير نغمة واحدة: الثالثة أخفض بنصف بعد في الكورد الصغير. ونصف البعد هذا هو سبب أن أحدهما يبدو مشرقاً والآخر أغمق، ولهذا تستحق المسافات أن تُتعلم مبكراً."),
  ("h2","ترتيب معقول للتعلم"),
  ("p","النغمات والمدرج، ثم الإيقاع والميزان، ثم السلم الكبير، ثم المسافات، ثم الكوردات في مقام واحد، ثم مقام ثانٍ. كل خطوة تستخدم التي قبلها، والطالب الذي يقفز يعود عادةً لسدّ الفجوة. وعشر دقائق نظرية إلى جانب عشر دقائق عزف أنفع من ساعة من أيٍّ منهما."),
  ("h2","النظرية للعود والغناء العربي"),
  ("p","الموسيقى العربية تستخدم المقامات، وفيها مسافات أصغر من نصف البعد لا يكتبها المدرج الغربي، فالنوتة دليل والأذن هي المرجع. وتبقى أفكار السلم والمسافة والإيقاع صالحة، والطالب الذي يعرف النظامين يقرأ ورقة لحن ويعزف تقسيماً بإحساسه. ويدرّس محمد ناصر النظرية أونلاين أو حضورياً في القاهرة بالاتفاق.")]},
"how-to-read-music-for-beginners":{
 "en":[("h2","Learn the staff in small pieces"),
  ("p","Five lines and four spaces is a lot to take in at once, so learn a few notes at a time. Start with the notes around middle C, then widen. Anchor notes help: once you know where one note sits, its neighbours are a step above or below, and you can find the rest from there."),
  ("h2","Rhythm is half of reading"),
  ("p","Many beginners read the pitch and guess the rhythm, and that is the usual reason a piece sounds wrong. Read the rhythm on its own first: clap it while counting out loud, one-and-two-and, then add the notes. The time signature at the start tells you how many beats are in each bar and which note gets one beat."),
  ("h2","Sharps, flats and the key signature"),
  ("p","A sharp raises a note by a semitone and a flat lowers it by a semitone. The key signature at the start of the line lists the sharps or flats that apply to the whole piece, so check it before you play the first bar. A sharp or flat written beside a single note applies only until the end of that bar."),
  ("h2","Read ahead"),
  ("p","Fluent readers look slightly ahead of the note they are playing. Try keeping your eyes one beat in front of your hands, and when you stumble, keep going rather than going back. Stopping to correct every mistake teaches the habit of stopping."),
  ("h2","Something new every week"),
  ("p","Reading improves by reading new music, not by replaying the pieces you already know. Five minutes a day with something unfamiliar and easy, a bar or two at a time, builds more fluency than an hour on a single page that you eventually play from memory."),
  ("h2","Reading and playing by ear together"),
  ("p","Reading and playing by ear support each other. Ear helps you notice when what you read is wrong, and reading gives you music you could not have worked out alone. Moha teaches reading online, or in person in Cairo by arrangement, in Arabic or English.")],
 "ar":[("h2","تعلّم المدرج بقطع صغيرة"),
  ("p","خمسة خطوط وأربع مسافات كثير لتستوعبه دفعة واحدة، فتعلّم بضع نغمات في المرة. ابدأ بالنغمات حول دو الوسطى ثم توسّع. والنغمات المرجعية تساعد: حين تعرف مكان نغمة واحدة، فجيرانها درجة فوقها أو تحتها، وتجد الباقي منها."),
  ("h2","الإيقاع نصف القراءة"),
  ("p","كثير من المبتدئين يقرؤون الدرجة ويخمّنون الإيقاع، وهذا السبب المعتاد لأن المقطوعة تبدو خطأ. اقرأ الإيقاع وحده أولاً: صفّق مع العدّ بصوت عالٍ، واحد وإثنين و، ثم أضف النغمات. والميزان في البداية يخبرك كم نبضة في المازورة وأي نغمة تأخذ نبضة."),
  ("h2","الدييز والبيمول وإشارة المقام"),
  ("p","الدييز يرفع النغمة نصف بعد والبيمول يخفضها نصف بعد. وإشارة المقام في بداية السطر تسرد الدييزات أو البيمولات التي تنطبق على المقطوعة كلها، فراجعها قبل عزف المازورة الأولى. أما الدييز أو البيمول المكتوب بجانب نغمة واحدة فيسري حتى نهاية تلك المازورة فقط."),
  ("h2","اقرأ للأمام"),
  ("p","القارئ الطلق ينظر قليلاً أمام النغمة التي يعزفها. حاول إبقاء عينيك نبضة أمام يديك، وحين تتعثر فاستمر بدل الرجوع. التوقف لتصحيح كل خطأ يعلّم عادة التوقف."),
  ("h2","شيء جديد كل أسبوع"),
  ("p","القراءة تتحسن بقراءة موسيقى جديدة لا بإعادة ما تعرفه. خمس دقائق يومياً مع شيء غير مألوف وسهل، مازورة أو اثنتين في المرة، تبني طلاقة أكثر من ساعة على صفحة واحدة تعزفها في النهاية من الذاكرة."),
  ("h2","القراءة والعزف بالسمع معاً"),
  ("p","القراءة والعزف بالسمع يدعمان بعضهما. الأذن تنبهك حين تكون القراءة خطأ، والقراءة تعطيك موسيقى ما كنت لتستخرجها وحدك. ويدرّس محمد ناصر القراءة أونلاين أو حضورياً في القاهرة بالاتفاق، بالعربية أو الإنجليزية.")]}}
_pw42=_HW2.write
class _Cap42:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write42(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw42(s,t)
    cap=_Cap42(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw42(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s42=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s42 in _DEEP42 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP42[_s42]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write42

# --- Batch 43: guitar teacher in Egypt + drum teacher in Egypt + how to count rhythm guide (2026-12-04) ---
P["guitar-teacher-egypt"]=("Guitar Teacher in Egypt","مدرّس جيتار في مصر","Guitar teacher in Egypt: online lessons in Arabic or English","مدرّس جيتار في مصر: دروس أونلاين بالعربية أو الإنجليزية",
 "Guitar teacher for students in Egypt: online lessons in Arabic or English, beginners to intermediate, acoustic or electric, and in person in Cairo by arrangement.",
 "مدرّس جيتار لطلاب في مصر: دروس أونلاين بالعربية أو الإنجليزية، من المبتدئ إلى المتوسط، أكوستيك أو كهربائي، وحضورياً في القاهرة بالاتفاق.",
 ["Students in Egypt looking for a guitar teacher usually want one of three things: a first guitar and a first song, a clear way out of chords that never quite sound clean, or help with playing along with a band or a singer. Lessons are built around whichever of these the student came for.",
  "Lessons are online, one-to-one, in Arabic or English, so the student can be anywhere in Egypt and the teacher does not have to be in the same city. For students in Cairo, in-person lessons are also possible by arrangement.",
  "The first lessons cover how to hold the guitar, tuning, a handful of open chords and a steady strum. The goal of the first month is a simple song played from start to finish at a slow, steady tempo, not a long list of half-learned chords.",
  "Acoustic and electric are both taught. A student who only has an acoustic guitar can learn everything in the early months on it, and a student with an electric one needs a small amp or headphones and a cable. The guitar should be easy to play: low enough strings and in tune.",
  "Online lessons need a phone, tablet or laptop with a camera angle that shows the left hand and the strumming hand, and a quiet corner. Moha helps set this up in the first lesson, and students are encouraged to record a short clip between lessons so progress can be heard.",
  "Beyond beginner level, lessons cover barre chords, chord charts, rhythm and strumming variety, simple soloing and basic theory when it helps the song. Students who sing as well as play can work on both together.",
  "Moha has 10 years of teaching experience and holds a Bachelor of Music Education (2020). To book a first lesson, write on WhatsApp or by email."],
 ["الطلاب في مصر الباحثون عن مدرّس جيتار يريدون عادةً واحداً من ثلاثة: جيتار أول وأغنية أولى، أو طريقاً واضحاً للخروج من كوردات لا تخرج نظيفة، أو مساعدة في العزف مع فرقة أو مغنٍّ. وتُبنى الدروس حول ما جاء الطالب من أجله.",
  "الدروس أونلاين وفردية بالعربية أو الإنجليزية، فيمكن للطالب أن يكون في أي مكان في مصر دون أن يكون المدرّس في المدينة نفسها. ولطلاب القاهرة تتوفر أيضاً دروس حضورية بالاتفاق.",
  "تشمل الدروس الأولى كيف تمسك الجيتار، والضبط، وعدداً قليلاً من الكوردات المفتوحة، وضربة منتظمة. وهدف الشهر الأول أغنية بسيطة تُعزف من أولها إلى آخرها بسرعة بطيئة وثابتة، لا قائمة طويلة من الكوردات نصف المتعلَّمة.",
  "يُدرَّس الأكوستيك والكهربائي كلاهما. الطالب الذي لديه جيتار أكوستيك فقط يستطيع تعلم كل شيء في الأشهر الأولى عليه، والذي لديه كهربائي يحتاج مضخماً صغيراً أو سماعات وكابلاً. ويجب أن يكون الجيتار سهل العزف: أوتار منخفضة بما يكفي ومضبوطة.",
  "تحتاج الدروس أونلاين إلى هاتف أو تابلت أو لابتوب بزاوية كاميرا تُظهر اليد اليسرى ويد الضرب، وإلى ركن هادئ. ويساعد محمد في ضبط ذلك في الدرس الأول، ويُشجَّع الطلاب على تسجيل مقطع قصير بين الدروس ليُسمع التقدم.",
  "بعد مستوى المبتدئ تشمل الدروس الكوردات المعقوفة (البار)، وجداول الكوردات، والإيقاع وتنويع الضرب، وعزفاً منفرداً بسيطاً، ونظرية أساسية حين تفيد الأغنية. والطلاب الذين يغنون ويعزفون يمكنهم العمل على الاثنين معاً.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية (2020). ولحجز أول درس اكتب على واتساب أو بالبريد."])
P["drums-teacher-egypt"]=("Drum Teacher in Egypt","مدرّس درامز في مصر","Drum teacher in Egypt: online lessons in Arabic or English","مدرّس درامز في مصر: دروس أونلاين بالعربية أو الإنجليزية",
 "Drum teacher for students in Egypt: online lessons with a practice pad or an electronic kit, grooves and rudiments, reading rhythm, and in person in Cairo by arrangement.",
 "مدرّس درامز لطلاب في مصر: دروس أونلاين ببادة تدريب أو طقم إلكتروني، وجروف وروديمنت، وقراءة الإيقاع، وحضورياً في القاهرة بالاتفاق.",
 ["Drums is the instrument most people in Egypt assume they cannot learn online, because the kit is loud and takes up a room. In practice, a lot of the real learning happens on a practice pad, and a teacher can watch grip, stroke and posture on camera well enough to correct them.",
  "Lessons are online, one-to-one, in Arabic or English, for students anywhere in Egypt. For students in Cairo, in-person lessons are also possible by arrangement.",
  "A student does not need a full kit to start. A practice pad and a pair of sticks cover grip, single and double strokes, accents and the basics of timing, and an electronic kit with headphones adds grooves and fills without disturbing the neighbours.",
  "The first month covers how to hold the sticks, where to strike, wrist rather than whole arm, a steady hi-hat foot and one basic groove played slowly against a metronome. Speed comes later, and mostly comes by itself once the movement is automatic.",
  "From there, lessons build coordination one limb at a time, add the rudiments that are actually used, and move on to grooves in the styles the student wants. Reading rhythm is taught alongside playing, so a student can follow a chart in a band when the time comes.",
  "Online lessons need a camera angle that shows the hands and, when there is a kit, the feet. Moha helps set this up in the first lesson. Students should protect their hearing from the start, as cymbals are loud over years of playing.",
  "Moha has 10 years of teaching experience and holds a Bachelor of Music Education (2020). To book a first lesson, write on WhatsApp or by email."],
 ["الدرامز هو الآلة التي يظن معظم الناس في مصر أنه لا يمكن تعلمها أونلاين لأن الطقم عالٍ ويأخذ غرفة. وفي الواقع يحدث جزء كبير من التعلم الحقيقي على بادة التدريب، ويستطيع المدرّس مشاهدة الإمساك والضربة ووضعية الجلوس عبر الكاميرا بما يكفي لتصحيحها.",
  "الدروس أونلاين وفردية بالعربية أو الإنجليزية لطلاب في أي مكان في مصر. ولطلاب القاهرة تتوفر أيضاً دروس حضورية بالاتفاق.",
  "لا يحتاج الطالب طقماً كاملاً ليبدأ. بادة تدريب وعصوان تغطيان الإمساك والضربات المفردة والمزدوجة والتشديد وأساسيات الوقت، وطقم إلكتروني بسماعات يضيف الجروف والفيل دون إزعاج الجيران.",
  "يغطي الشهر الأول كيف تمسك العصا، وأين تضرب، والرسغ بدل الذراع كلها، وقدم هاي هات ثابتة، وجروفاً أساسياً واحداً يُعزف ببطء مع المترونوم. والسرعة تأتي لاحقاً ومن نفسها تقريباً حين تصبح الحركة تلقائية.",
  "بعد ذلك تبني الدروس التنسيق طرفاً واحداً في المرة، وتضيف الروديمنت المستخدمة فعلاً، وتنتقل إلى جروف في الأنماط التي يريدها الطالب. وتُدرَّس قراءة الإيقاع مع العزف، فيستطيع الطالب متابعة ورقة في فرقة حين يحين الوقت.",
  "تحتاج الدروس أونلاين إلى زاوية كاميرا تُظهر اليدين، وعند وجود طقم القدمين أيضاً. ويساعد محمد في ضبط ذلك في الدرس الأول. وعلى الطالب حماية سمعه من البداية، فالصنجات عالية على مدى سنوات العزف.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس وبكالوريوس التربية الموسيقية (2020). ولحجز أول درس اكتب على واتساب أو بالبريد."])
ART["how-to-count-rhythm"]=("How to Count Rhythm","كيف تعدّ الإيقاع","How to count rhythm out loud","كيف تعدّ الإيقاع بصوت عالٍ",
 "How to count rhythm out loud: the beat, counting eighth notes, rests, and the habit of clapping before you play.",
 "كيف تعدّ الإيقاع بصوت عالٍ: النبضة، وعدّ الأثمان، والسكتات، وعادة التصفيق قبل العزف.",
 ["Counting out loud is the quickest way to find out whether you understand a rhythm. If you can say it, you can usually play it, and if you cannot say it, playing it faster will not help.",
  "Start with the beat. Tap your foot or a finger at a steady speed and count one, two, three, four in time with it. The beat does not change while the rhythm on top of it does, and a beginner who loses the beat has nothing to measure the rhythm against.",
  "Quarter notes land on the numbers. Eighth notes, which are twice as fast, land on the numbers and on the word and between them: one-and-two-and-three-and-four-and. Say the and as clearly as the number, because the and is where most students rush.",
  "Rests are counted like notes. A rest is silence for the same length as the note, so say its number in your head or out loud and keep the beat going. Students who skip the counting of rests tend to come in early after them.",
  "Clap before you play. Clapping the rhythm while counting separates the timing problem from the finger problem, and a bar that fails on the instrument often turns out to be fine on the hands. Once the clapping is steady, add the notes.",
  "Slow down until it is correct, then move up in small steps with a metronome. If the count falls apart at a faster speed, that speed is the limit for now, and the next session starts a few clicks below it.",
  "Moha teaches counting and reading rhythm as part of lessons on any instrument, online or in person in Cairo by arrangement."],
 ["العدّ بصوت عالٍ أسرع طريقة لمعرفة هل تفهم إيقاعاً ما. إن استطعت قوله فغالباً تستطيع عزفه، وإن لم تستطع قوله فعزفه أسرع لن يفيد.",
  "ابدأ بالنبضة. اضرب بقدمك أو بإصبعك بسرعة ثابتة وعُدّ واحد، إثنين، ثلاثة، أربعة معها. النبضة لا تتغير بينما يتغير الإيقاع فوقها، والمبتدئ الذي يفقد النبضة لا يجد ما يقيس عليه الإيقاع.",
  "الأرباع تقع على الأرقام. والأثمان، وهي أسرع بمرتين، تقع على الأرقام وعلى كلمة «و» بينها: واحد و إثنين و ثلاثة و أربعة و. انطق «و» بوضوح كالرقم، لأن «و» هي موضع تسرّع معظم الطلاب.",
  "السكتات تُعدّ كالنغمات. السكتة صمت بطول النغمة نفسها، فقل رقمها في رأسك أو بصوت عالٍ وأبقِ النبضة تسير. والطلاب الذين يتركون عدّ السكتات يدخلون مبكراً بعدها.",
  "صفّق قبل أن تعزف. التصفيق مع العدّ يفصل مشكلة الوقت عن مشكلة الأصابع، والمازورة التي تفشل على الآلة كثيراً ما تتضح سليمة على اليدين. وحين يثبت التصفيق أضف النغمات.",
  "أبطئ حتى يصح، ثم ارفع بخطوات صغيرة مع المترونوم. وإن انهار العدّ عند سرعة أعلى فهذه السرعة هي الحد حالياً، وتبدأ الجلسة التالية أقل منها ببضع نقرات.",
  "ويدرّس محمد ناصر العدّ وقراءة الإيقاع ضمن الدروس على أي آلة، أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-count-rhythm"]=ART["how-to-count-rhythm"]
_LB_SLUGS|={"guitar-teacher-egypt","drums-teacher-egypt"}
_REL43={
"guitar-teacher-egypt":('<p>Related: <a href="/guitar-teacher-cairo/">Guitar teacher in Cairo</a> · <a href="/online-guitar-lessons/">Online guitar lessons</a> · <a href="/how-to-practice-guitar-for-beginners/">How to practice guitar</a></p>','<p>صفحات ذات صلة: <a href="/ar/guitar-teacher-cairo/">مدرّس جيتار في القاهرة</a> · <a href="/ar/online-guitar-lessons/">دروس جيتار أونلاين</a> · <a href="/ar/how-to-practice-guitar-for-beginners/">كيف تتدرب على الجيتار</a></p>'),
"drums-teacher-egypt":('<p>Related: <a href="/drums-teacher-cairo/">Drum teacher in Cairo</a> · <a href="/online-drum-lessons/">Online drum lessons</a> · <a href="/drum-rudiments-and-groove-practice/">Rudiments and groove practice</a></p>','<p>صفحات ذات صلة: <a href="/ar/drums-teacher-cairo/">مدرّس درامز في القاهرة</a> · <a href="/ar/online-drum-lessons/">دروس درامز أونلاين</a> · <a href="/ar/drum-rudiments-and-groove-practice/">الروديمنت والجروف</a></p>'),
"how-to-count-rhythm":('<p>Related: <a href="/rhythm-subdivision-and-metronome-practice/">Rhythm subdivision and metronome practice</a> · <a href="/how-to-read-music-for-beginners/">How to read music</a> · <a href="/music-theory-basics/">Music theory basics</a></p>','<p>صفحات ذات صلة: <a href="/ar/rhythm-subdivision-and-metronome-practice/">تقسيم الإيقاع وتدريب المترونوم</a> · <a href="/ar/how-to-read-music-for-beginners/">كيف تقرأ النوتة</a> · <a href="/ar/music-theory-basics/">أساسيات النظرية</a></p>'),
}
_XL43={"guitar-teacher-cairo":(' · <a href="/guitar-teacher-egypt/">Guitar teacher in Egypt</a>',' · <a href="/ar/guitar-teacher-egypt/">مدرّس جيتار في مصر</a>',"guitar-teacher-egypt/"),
"drums-teacher-cairo":(' · <a href="/drums-teacher-egypt/">Drum teacher in Egypt</a>',' · <a href="/ar/drums-teacher-egypt/">مدرّس درامز في مصر</a>',"drums-teacher-egypt/"),
"rhythm-subdivision-and-metronome-practice":(' · <a href="/how-to-count-rhythm/">How to count rhythm</a>',' · <a href="/ar/how-to-count-rhythm/">كيف تعدّ الإيقاع</a>',"how-to-count-rhythm/"),
"how-to-read-music-for-beginners":(' · <a href="/how-to-count-rhythm/">How to count rhythm</a>',' · <a href="/ar/how-to-count-rhythm/">كيف تعدّ الإيقاع</a>',"how-to-count-rhythm/")}
_REL43["rhythm-subdivision-and-metronome-practice"]=('<p>Related: <a href="/how-to-count-rhythm/">How to count rhythm</a> · <a href="/how-to-read-music-for-beginners/">How to read music</a> · <a href="/music-theory-basics/">Music theory basics</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-count-rhythm/">كيف تعدّ الإيقاع</a> · <a href="/ar/how-to-read-music-for-beginners/">كيف تقرأ النوتة</a> · <a href="/ar/music-theory-basics/">أساسيات النظرية</a></p>')
_pw43=_HW2.write
class _Cap43:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write43(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw43(s,t)
    cap=_Cap43(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw43(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s43=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s43 in _REL43 and not _has:
        _en,_ar=_REL43[_s43]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s43 in _XL43 and _has and _XL43[_s43][2] not in out:
        _x=_XL43[_s43][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s43 in ("guitar-teacher-egypt","drums-teacher-egypt"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write43

# --- Depth edit 44: pitch accuracy exercises + vibrato and sustained notes get real sections (2026-12-04) ---
_DEEP44={
"pitch-accuracy-exercises-for-singers":{
 "en":[("h2","Flat, sharp and wandering are different problems"),
  ("p","Singing flat usually points to low energy or too little breath, and singing sharp to pushing or tension. Drifting during a long note points to breath that is not steady. Naming which one you do is half the fix, because each has a different exercise."),
  ("h2","Match, then hold"),
  ("p","Play a note, sing it, and hold it for four seconds while listening for beating, the slow wobble you hear when two close pitches rub together. When the wobble stops, you have matched it. Do this on five notes in your comfortable range before moving outside it."),
  ("h2","Small steps before big leaps"),
  ("p","Practise a half step and a whole step up and down from a held note, then a third, then a fifth. Leaps are where most intonation is lost, and the usual mistake is to aim for the new note while still thinking about the old one. Hear the target in your head before you sing it."),
  ("h2","Inner hearing"),
  ("p","Sing a note, then hear the next one silently before singing it. A singer who can imagine the pitch accurately lands on it more often than one who relies on feeling the throat. Check the result against an instrument afterwards, not before."),
  ("h2","Vowels and pitch"),
  ("p","Pitch often slips when the vowel changes. Sing the same note on ah, eh, ee, oh and oo and listen for one that sits lower or higher than the rest. That vowel is the one to practise slowly."),
  ("h2","Tuner apps: useful, with limits"),
  ("p","A tuner shows what you did, which is useful for checking, but it can teach you to watch the screen instead of listening. Use it after a phrase, not during it, and trust the drone for the way notes sit against each other."),
  ("h2","Maqam and small intervals"),
  ("p","Arabic singing uses intervals that are not on a piano, so a keyboard is only a rough reference. A drone on the tonic and listening to the sound of each degree against it is the reliable method, and a teacher who works in maqam can say whether a note is where it belongs.")],
 "ar":[("h2","النشاز نزولاً وصعوداً والتذبذب مشاكل مختلفة"),
  ("p","الغناء أخفض من النغمة يشير عادةً إلى طاقة منخفضة أو هواء قليل، والأعلى منها إلى دفع أو توتر. والانجراف أثناء النغمة الطويلة يشير إلى هواء غير ثابت. وتسمية ما تفعله نصف الحل، لأن لكل منها تمريناً مختلفاً."),
  ("h2","طابق ثم أمسك"),
  ("p","اعزف نغمة، وغنّها، وأمسكها أربع ثوانٍ وأنت تصغي إلى الارتجاف، وهو التموج البطيء الذي تسمعه حين تحتك نغمتان متقاربتان. وحين يتوقف التموج تكون قد طابقتها. افعل ذلك على خمس نغمات في مداك المريح قبل الخروج منه."),
  ("h2","خطوات صغيرة قبل القفزات الكبيرة"),
  ("p","تدرّب على نصف بعد وبعد كامل صعوداً ونزولاً من نغمة ممسوكة، ثم الثالثة، ثم الخامسة. القفزات هي موضع ضياع معظم الدقة، والخطأ المعتاد أن تصوّب نحو النغمة الجديدة وأنت لا تزال تفكر في القديمة. اسمع الهدف في رأسك قبل أن تغنّيه."),
  ("h2","السمع الداخلي"),
  ("p","غنِّ نغمة، ثم اسمع التالية صامتاً قبل أن تغنّيها. المغني الذي يتخيل الدرجة بدقة يصيبها أكثر ممن يعتمد على إحساس الحنجرة. وتحقق من النتيجة على آلة بعد الغناء لا قبله."),
  ("h2","الحروف المتحركة والدرجة"),
  ("p","كثيراً ما تنزلق الدرجة حين يتغير الحرف. غنِّ النغمة نفسها على آ وإ وإي وأو وأو ولاحظ أيها يقع أخفض أو أعلى من الباقي. ذلك الحرف هو الذي يستحق التدرب عليه ببطء."),
  ("h2","تطبيقات الضبط: مفيدة بحدود"),
  ("p","يُظهر المضبط ما فعلته، وهذا مفيد للتحقق، لكنه قد يعلّمك مراقبة الشاشة بدل الإصغاء. استخدمه بعد العبارة لا أثناءها، وثق بالنغمة الممسوكة (الدرون) في معرفة كيف تقع النغمات بعضها من بعض."),
  ("h2","المقام والمسافات الصغيرة"),
  ("p","الغناء العربي يستخدم مسافات ليست على البيانو، فالكيبورد مرجع تقريبي فقط. والدرون على الأساس والإصغاء إلى صوت كل درجة أمامه هو الطريقة الموثوقة، والمدرّس الذي يعمل في المقام يستطيع القول هل النغمة في مكانها.")]},
"vibrato-and-sustained-notes-for-singers":{
 "en":[("h2","What vibrato is and is not"),
  ("p","Natural vibrato is a regular, small movement in pitch, usually a little under a semitone wide, at a speed that is fairly consistent from singer to singer. It comes from a free voice and steady breath, which is why trying to make it by hand rarely works."),
  ("h2","Why a straight note comes first"),
  ("p","A singer who cannot hold a steady pitch cannot tell vibrato from drifting. Sing one comfortable note on ah at an even volume and check on a recording that the pitch stays where you put it. A straight tone is also a useful colour in its own right, so it is not a lesser skill."),
  ("h2","Breath that does not push"),
  ("p","Sustained notes fail most often because the breath is spent too quickly at the start. Aim for a steady flow rather than a big push. If the note gets louder and sharper in the first second and then dies, the push was too big."),
  ("h2","Jaw, tongue and neck"),
  ("p","Tension in the jaw or the root of the tongue stops the voice moving freely. Check in a mirror: the jaw should hang loose, the tongue should rest and the neck should stay long. Gentle yawning before the exercise often releases what the mirror shows."),
  ("h2","Exercises that help"),
  ("p","Sing a long note and let a gentle pulse of breath ride on it, slowly and evenly. Then repeat on different vowels and in different parts of your range. The goal is a movement you can allow rather than operate."),
  ("h2","Straight tone and vibrato in style"),
  ("p","Different styles use vibrato differently. Pop and jazz singers often use a straight tone and add vibrato at the ends of phrases, and classical singers use it more continuously. Choose by the music, and be able to do both."),
  ("h2","When vibrato is a problem"),
  ("p","A very fast, tight shake or a very wide, slow wobble usually comes from tension or too much pressure, not from the voice being bad. Reduce the push, relax the jaw and the tongue, and check again. If it stays, a teacher can hear what is happening. Moha teaches this online, or in person in Cairo by arrangement.")],
 "ar":[("h2","ما هو الفيبراتو وما ليس هو"),
  ("p","الفيبراتو الطبيعي حركة صغيرة منتظمة في الدرجة، وعادةً أقل من نصف بعد عرضاً، بسرعة متقاربة نسبياً بين المغنين. وهو ينبع من صوت حر وهواء ثابت، ولهذا نادراً ما ينجح صنعه باليد."),
  ("h2","لماذا تأتي النغمة المستقيمة أولاً"),
  ("p","المغني الذي لا يستطيع إمساك درجة ثابتة لا يميّز الفيبراتو من الانجراف. غنِّ نغمة مريحة على آ بصوت متساوٍ وتحقق في تسجيل أن الدرجة تبقى حيث وضعتها. والصوت المستقيم لون مفيد بحد ذاته، فليس مهارة أقل."),
  ("h2","هواء لا يدفع"),
  ("p","تفشل النغمات الممتدة غالباً لأن الهواء يُستهلك بسرعة في البداية. اهدف إلى تدفق ثابت لا إلى دفعة كبيرة. فإن ارتفع الصوت وعلا في الثانية الأولى ثم مات، فالدفعة كانت كبيرة."),
  ("h2","الفك واللسان والرقبة"),
  ("p","التوتر في الفك أو جذر اللسان يمنع الصوت من الحركة الحرة. تحقق في المرآة: الفك مرتخٍ، واللسان مستريح، والرقبة طويلة. والتثاؤب اللطيف قبل التمرين كثيراً ما يحرر ما تُظهره المرآة."),
  ("h2","تمارين تساعد"),
  ("p","غنِّ نغمة طويلة واترك نبضة هواء لطيفة تركبها، ببطء وبانتظام. ثم كرر على حروف مختلفة وفي أجزاء مختلفة من مداك. الهدف حركة تسمح بها لا تشغّلها."),
  ("h2","الصوت المستقيم والفيبراتو بحسب الأسلوب"),
  ("p","تستخدم الأساليب المختلفة الفيبراتو بشكل مختلف. مغنو البوب والجاز كثيراً ما يستخدمون صوتاً مستقيماً ويضيفون الفيبراتو في نهايات العبارات، والكلاسيكيون يستخدمونه بشكل أكثر استمراراً. اختر بحسب الموسيقى، وكن قادراً على الاثنين."),
  ("h2","حين يكون الفيبراتو مشكلة"),
  ("p","الهزّة السريعة الضيقة جداً أو التموج البطيء الواسع جداً تأتي عادةً من التوتر أو الضغط الزائد، لا من أن الصوت سيئ. خفّف الدفع، وأرخِ الفك واللسان، وتحقق مرة أخرى. فإن بقيت فالمدرّس يستطيع أن يسمع ما يحدث. ويدرّس محمد ناصر ذلك أونلاين أو حضورياً في القاهرة بالاتفاق.")]}}
_pw44=_HW2.write
class _Cap44:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write44(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw44(s,t)
    cap=_Cap44(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw44(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s44=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s44 in _DEEP44 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP44[_s44]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write44

# --- Batch 45: music theory teacher in Egypt + singing teacher in Egypt + how to choose a music teacher guide (2026-12-04) ---
P["music-theory-teacher-egypt"]=("Music Theory Teacher in Egypt","مدرّس نظريات موسيقى في مصر","Music theory teacher in Egypt: online lessons in Arabic or English","مدرّس نظريات موسيقى في مصر: دروس أونلاين بالعربية أو الإنجليزية",
 "Music theory teacher for students in Egypt: online lessons in Arabic or English, reading music, scales and chords, school and exam support, and in person in Cairo by arrangement.",
 "مدرّس نظريات موسيقى لطلاب في مصر: دروس أونلاين بالعربية أو الإنجليزية، وقراءة النوتة والسلالم والكوردات، ودعم المدرسة والامتحانات، وحضورياً في القاهرة بالاتفاق.",
 ["Music theory in Egypt is often taught as a subject to memorise, and students who learn it that way tend to forget it. Lessons here connect each idea to something the student can hear or play, so the rule has a reason to stay.",
  "Lessons are online, one-to-one, in Arabic or English, for students anywhere in Egypt. For students in Cairo, in-person lessons are also possible by arrangement.",
  "Beginners start with the staff, note lengths, rhythm and the time signature, then the major scale and key signatures. The order matters, because each step uses the one before, and a gap early on shows up months later as confusion about chords.",
  "Students who already play an instrument or sing can use theory to understand what they are doing: why a chord sounds the way it does, how intervals build a scale, how to transpose a song, and how to read a lead sheet.",
  "Lessons also support school work. A student with a class syllabus or a school assessment can bring it to the lesson, and the work is arranged around what the school asks for, with practice questions and reading exercises.",
  "Arabic music theory is covered as well, including maqam and the intervals that the Western staff does not write. Students who sing or play oud can see how the two systems relate and where they do not.",
  "Moha has 10 years of teaching experience, has taught in international schools and holds a Bachelor of Music Education (2020). To book a first lesson, write on WhatsApp or by email."],
 ["تُدرَّس نظريات الموسيقى في مصر كثيراً كمادة للحفظ، والطلاب الذين يتعلمونها هكذا ينسونها غالباً. وتربط الدروس هنا كل فكرة بشيء يستطيع الطالب سماعه أو عزفه، فيكون للقاعدة سبب لتبقى.",
  "الدروس أونلاين وفردية بالعربية أو الإنجليزية لطلاب في أي مكان في مصر. ولطلاب القاهرة تتوفر أيضاً دروس حضورية بالاتفاق.",
  "يبدأ المبتدئون بالمدرج وأطوال النغمات والإيقاع والميزان، ثم السلم الكبير وإشارات المقام. والترتيب مهم لأن كل خطوة تستخدم التي قبلها، والفجوة المبكرة تظهر بعد أشهر كارتباك في الكوردات.",
  "الطلاب الذين يعزفون آلة أو يغنون يستطيعون استخدام النظرية لفهم ما يفعلونه: لماذا يبدو كورد ما هكذا، وكيف تبني المسافات السلم، وكيف تنقل أغنية إلى مقام آخر، وكيف تقرأ ورقة لحن.",
  "وتدعم الدروس العمل المدرسي أيضاً. يستطيع الطالب الذي لديه منهج صف أو تقييم مدرسي أن يحضره إلى الدرس، ويُرتَّب العمل حول ما تطلبه المدرسة، مع أسئلة تدريبية وتمارين قراءة.",
  "وتُغطّى نظرية الموسيقى العربية أيضاً، بما فيها المقام والمسافات التي لا يكتبها المدرج الغربي. ويستطيع من يغني أو يعزف العود أن يرى كيف يرتبط النظامان وأين يفترقان.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس، ودرّس في مدارس دولية، وهو حاصل على بكالوريوس التربية الموسيقية (2020). ولحجز أول درس اكتب على واتساب أو بالبريد."])
P["singing-teacher-egypt"]=("Singing Teacher in Egypt","مدرّس غناء في مصر","Singing teacher in Egypt: online lessons in Arabic or English","مدرّس غناء في مصر: دروس أونلاين بالعربية أو الإنجليزية",
 "Singing teacher for students in Egypt: online lessons in Arabic or English, breathing, pitch and tone, Arabic and international songs, and in person in Cairo by arrangement.",
 "مدرّس غناء لطلاب في مصر: دروس أونلاين بالعربية أو الإنجليزية، وتنفس ودرجة وجودة صوت، وأغانٍ عربية وعالمية، وحضورياً في القاهرة بالاتفاق.",
 ["Students in Egypt come to a singing teacher for different reasons: they want to sing in tune, to stop their voice from tiring, to prepare for an audition or a school performance, or simply to enjoy singing more. Lessons start from the reason, not from a fixed method.",
  "Lessons are online, one-to-one, in Arabic or English, for students anywhere in Egypt. For students in Cairo, in-person lessons are also possible by arrangement.",
  "A first lesson is a conversation and a listen: what the student wants to sing, how the voice sounds today, where the breath runs out. From that, the teacher builds a short plan of exercises for the week.",
  "The work covers breathing and posture, warming up, pitch, tone and volume, and singing in a way that does not strain the voice. Students can work on Arabic songs, international songs, or the basics of Arabic vocal style and maqam.",
  "Beginners are welcome, including adults who think they cannot sing. Most pitch problems are trainable, and the first improvements usually come from listening and breath rather than from anything complicated.",
  "Online lessons need a phone, tablet or laptop, headphones if possible, and a quiet room. Moha helps set this up in the first lesson and suggests recording a short clip between lessons so progress can be heard.",
  "Moha has 10 years of teaching experience, has taught in international schools and has worked as a voice coach at the opera. To book a first lesson, write on WhatsApp or by email."],
 ["يأتي الطلاب في مصر إلى مدرّس الغناء لأسباب مختلفة: يريدون الغناء بدرجة صحيحة، أو ألا يتعب صوتهم، أو التحضير لاختبار أداء أو حفلة مدرسية، أو ببساطة الاستمتاع أكثر بالغناء. وتبدأ الدروس من السبب لا من منهج ثابت.",
  "الدروس أونلاين وفردية بالعربية أو الإنجليزية لطلاب في أي مكان في مصر. ولطلاب القاهرة تتوفر أيضاً دروس حضورية بالاتفاق.",
  "الدرس الأول حديث واستماع: ماذا يريد الطالب أن يغني، وكيف يبدو الصوت اليوم، وأين ينفد النفَس. ومن ذلك يبني المدرّس خطة قصيرة من التمارين للأسبوع.",
  "يشمل العمل التنفس ووضعية الجسم والإحماء والدرجة وجودة الصوت وشدته، والغناء بطريقة لا ترهق الصوت. ويمكن للطلاب العمل على أغانٍ عربية أو عالمية أو على أساسيات الأسلوب الصوتي العربي والمقامات.",
  "المبتدئون مرحَّب بهم، ومنهم الكبار الذين يظنون أنهم لا يستطيعون الغناء. معظم مشاكل الدرجة قابلة للتدريب، والتحسن الأول يأتي عادةً من الإصغاء والتنفس لا من شيء معقد.",
  "تحتاج الدروس أونلاين إلى هاتف أو تابلت أو لابتوب، وسماعات إن أمكن، وغرفة هادئة. ويساعد محمد في ضبط ذلك في الدرس الأول، ويقترح تسجيل مقطع قصير بين الدروس ليُسمع التقدم.",
  "لدى محمد ناصر 10 سنوات من خبرة التدريس، ودرّس في مدارس دولية، وقد عمل كمدرب صوت في الأوبرا. ولحجز أول درس اكتب على واتساب أو بالبريد."])
ART["how-to-choose-a-music-teacher"]=("How to Choose a Music Teacher","كيف تختار مدرّس موسيقى","How to choose a music teacher","كيف تختار مدرّس موسيقى",
 "How to choose a music teacher: what to ask, what a good first lesson looks like, red flags, and when to change teacher.",
 "كيف تختار مدرّس موسيقى: ماذا تسأل، وكيف يبدو الدرس الأول الجيد، وعلامات التحذير، ومتى تغيّر المدرّس.",
 ["The best predictor of progress in music is whether the student keeps going, and the teacher has a large effect on that. A good match is worth more than a famous name, so it helps to know what you are looking for before the first lesson.",
  "Ask what the first month will look like. A good teacher can describe it plainly: what you will play or sing by the end of it, what you will practise in between, and how they will tell whether it is working. A vague answer is a sign that the lessons will be vague too.",
  "Ask about experience with students like you. A teacher who has taught adult beginners, children or exam students knows the usual problems of that group and will not be surprised by them. Teaching experience and playing experience are different skills.",
  "Look for a first lesson that includes listening. The teacher should hear you play or sing before deciding what to do, and the plan should change according to what they hear. A lesson that follows the same book for every student does not do that.",
  "Check that you can practise what you are given. A plan you cannot do in the time you have is a poor plan, however good the material. A teacher who adjusts the amount rather than blaming the student is worth keeping.",
  "Watch for warning signs: lessons that are mostly the teacher playing, no feedback you can act on, no recording or notes to take home, pressure to buy equipment that is not needed, or a student who feels worse about music after each lesson.",
  "It is fine to change teacher. If the lessons stop feeling useful after a few months, say so first, and if nothing changes, move on without guilt. Moha is happy to do a first lesson as a trial for the match, online or in person in Cairo by arrangement."],
 ["أفضل مؤشر على التقدم في الموسيقى هو هل يستمر الطالب، والمدرّس له أثر كبير في ذلك. والتوافق الجيد أثمن من الاسم الشهير، فمن المفيد أن تعرف ما تبحث عنه قبل الدرس الأول.",
  "اسأل كيف سيبدو الشهر الأول. المدرّس الجيد يستطيع وصفه ببساطة: ماذا ستعزف أو تغني بنهايته، وماذا ستتدرب عليه بين الدروس، وكيف سيعرف هل ينجح. والجواب الغامض علامة على أن الدروس ستكون غامضة أيضاً.",
  "اسأل عن الخبرة مع طلاب مثلك. المدرّس الذي درّس مبتدئين كباراً أو أطفالاً أو طلاب امتحانات يعرف المشاكل المعتادة لهذه الفئة ولن تفاجئه. وخبرة التدريس وخبرة العزف مهارتان مختلفتان.",
  "ابحث عن درس أول فيه إصغاء. على المدرّس أن يسمعك تعزف أو تغني قبل أن يقرر ماذا يفعل، وأن تتغير الخطة بحسب ما يسمع. والدرس الذي يتبع الكتاب نفسه لكل طالب لا يفعل ذلك.",
  "تأكد أنك تستطيع التدرب على ما يُعطى لك. خطة لا تستطيع تنفيذها في الوقت المتاح خطة ضعيفة مهما كانت المادة جيدة. والمدرّس الذي يعدّل الكمية بدل لوم الطالب يستحق أن تبقى معه.",
  "انتبه لعلامات التحذير: دروس يعزف فيها المدرّس معظم الوقت، ولا ملاحظات تستطيع العمل بها، ولا تسجيل أو ملاحظات تأخذها إلى البيت، وضغط لشراء معدات غير لازمة، أو طالب يشعر بسوء تجاه الموسيقى بعد كل درس.",
  "لا بأس بتغيير المدرّس. فإن توقفت الدروس عن الفائدة بعد بضعة أشهر فقل ذلك أولاً، وإن لم يتغير شيء فانتقل دون ذنب. ويسعد محمد ناصر بإجراء درس أول تجريبي لاختبار التوافق، أونلاين أو حضورياً في القاهرة بالاتفاق."])
P["how-to-choose-a-music-teacher"]=ART["how-to-choose-a-music-teacher"]
_LB_SLUGS|={"music-theory-teacher-egypt","singing-teacher-egypt"}
_REL45={
"music-theory-teacher-egypt":('<p>Related: <a href="/music-theory-teacher-cairo/">Music theory teacher in Cairo</a> · <a href="/online-music-theory-lessons/">Online music theory lessons</a> · <a href="/music-theory-basics/">Music theory basics</a></p>','<p>صفحات ذات صلة: <a href="/ar/music-theory-teacher-cairo/">مدرّس نظريات موسيقى في القاهرة</a> · <a href="/ar/online-music-theory-lessons/">دروس نظريات موسيقى أونلاين</a> · <a href="/ar/music-theory-basics/">أساسيات النظرية</a></p>'),
"singing-teacher-egypt":('<p>Related: <a href="/singing-teacher-cairo/">Singing teacher in Cairo</a> · <a href="/online-singing-lessons/">Online singing lessons</a> · <a href="/how-to-practice-singing-every-day/">How to practice singing every day</a></p>','<p>صفحات ذات صلة: <a href="/ar/singing-teacher-cairo/">مدرّس غناء في القاهرة</a> · <a href="/ar/online-singing-lessons/">دروس غناء أونلاين</a> · <a href="/ar/how-to-practice-singing-every-day/">كيف تتدرب على الغناء كل يوم</a></p>'),
"how-to-choose-a-music-teacher":('<p>Related: <a href="/how-to-choose-an-online-singing-teacher/">Choosing an online singing teacher</a> · <a href="/building-a-weekly-practice-plan-for-music-students/">Building a weekly practice plan</a> · <a href="/online-lessons/">Online lessons</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-choose-an-online-singing-teacher/">اختيار مدرّس غناء أونلاين</a> · <a href="/ar/building-a-weekly-practice-plan-for-music-students/">بناء خطة تدريب أسبوعية</a> · <a href="/ar/online-lessons/">الدروس أونلاين</a></p>'),
}
_XL45={"music-theory-teacher-cairo":(' · <a href="/music-theory-teacher-egypt/">Music theory teacher in Egypt</a>',' · <a href="/ar/music-theory-teacher-egypt/">مدرّس نظريات موسيقى في مصر</a>',"music-theory-teacher-egypt/"),
"singing-teacher-cairo":(' · <a href="/singing-teacher-egypt/">Singing teacher in Egypt</a>',' · <a href="/ar/singing-teacher-egypt/">مدرّس غناء في مصر</a>',"singing-teacher-egypt/"),
"building-a-weekly-practice-plan-for-music-students":(' · <a href="/how-to-choose-a-music-teacher/">How to choose a music teacher</a>',' · <a href="/ar/how-to-choose-a-music-teacher/">كيف تختار مدرّس موسيقى</a>',"how-to-choose-a-music-teacher/"),
"how-to-choose-an-online-singing-teacher":(' · <a href="/how-to-choose-a-music-teacher/">How to choose a music teacher</a>',' · <a href="/ar/how-to-choose-a-music-teacher/">كيف تختار مدرّس موسيقى</a>',"how-to-choose-a-music-teacher/")}
_REL45["building-a-weekly-practice-plan-for-music-students"]=('<p>Related: <a href="/how-to-choose-a-music-teacher/">How to choose a music teacher</a> · <a href="/online-lessons/">Online lessons</a> · <a href="/how-to-practice-singing-every-day/">How to practice singing every day</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-choose-a-music-teacher/">كيف تختار مدرّس موسيقى</a> · <a href="/ar/online-lessons/">الدروس أونلاين</a> · <a href="/ar/how-to-practice-singing-every-day/">كيف تتدرب على الغناء كل يوم</a></p>')
_REL45["how-to-choose-an-online-singing-teacher"]=('<p>Related: <a href="/how-to-choose-a-music-teacher/">How to choose a music teacher</a> · <a href="/online-lessons/">Online lessons</a> · <a href="/how-to-practice-singing-every-day/">How to practice singing every day</a></p>','<p>صفحات ذات صلة: <a href="/ar/how-to-choose-a-music-teacher/">كيف تختار مدرّس موسيقى</a> · <a href="/ar/online-lessons/">الدروس أونلاين</a> · <a href="/ar/how-to-practice-singing-every-day/">كيف تتدرب على الغناء كل يوم</a></p>')
_pw45=_HW2.write
class _Cap45:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write45(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw45(s,t)
    cap=_Cap45(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw45(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s45=_pth[:-11] if _pth.endswith("/index.html") else ""
    _has=("Related:" in out) or ("صفحات ذات صلة" in out)
    if _s45 in _REL45 and not _has:
        _en,_ar=_REL45[_s45]
        out=out.replace("</main>",(_ar if _a else _en)+"</main>",1)
    elif _s45 in _XL45 and _has and _XL45[_s45][2] not in out:
        _x=_XL45[_s45][1 if _a else 0]
        _i=out.find("</p>",max(out.rfind("Related:"),out.rfind("صفحات ذات صلة")))
        if _i>0:
            out=out[:_i]+_x+out[_i:]
    if _s45 in ("music-theory-teacher-egypt","singing-teacher-egypt"):
        out=out.replace("From $20 per hour internationally, 600 EGP per hour in Egypt and 50 AED or SAR per hour in the Gulf.","Ask for the current rate when you book.")
        out=out.replace("من 20 دولاراً للساعة دولياً، و600 جنيه للساعة في مصر، و50 درهماً أو ريالاً للساعة في الخليج.","اسأل عن السعر الحالي عند الحجز.")
    return s.f.write(out)
_HW2.write=_write45

# --- Depth edit 46: drum rudiments and groove practice + oud right-hand technique get real sections (2026-12-04) ---
_DEEP46={
"drum-rudiments-and-groove-practice":{
 "en":[("h2","Why rudiments, and which ones"),
  ("p","Rudiments are the small patterns that drumming is built from. There are dozens, but a player who is working on a kit needs only a handful at first: single strokes, double strokes, the paradiddle and the flam. Learn those well rather than many badly."),
  ("h2","Grip and stroke height"),
  ("p","A loose fulcrum between the thumb and first finger lets the stick bounce back off the head. If the stick is held tightly, the bounce is lost and the arm does the work. Keep the stroke height the same for every note at a given volume, and change height, not force, when you change volume."),
  ("h2","Double strokes from the bounce"),
  ("p","The second stroke of a double should come from the stick bouncing, not from a second hit. Start slowly with two even notes, let the stick rebound, and only raise the tempo when the second note sounds as full as the first."),
  ("h2","Moving rudiments to the kit"),
  ("p","A paradiddle on the snare is a pattern. The same pattern moved between snare and toms, or between hi-hat and snare, is a fill or a groove. Play the paradiddle on the pad, then orchestrate it slowly around the kit, keeping the accent on the same note."),
  ("h2","What makes a groove feel good"),
  ("p","A groove feels good when the kick, snare and hi-hat are tied to the same steady pulse and the volume of each is balanced. Ghost notes are quiet and the backbeat is clear. Most grooves that feel wrong are rushing in the hi-hat hand or hitting the snare too lightly."),
  ("h2","Metronome, and then without it"),
  ("p","Practise with a click at a slow tempo until the groove sits in the middle of it. Then lower the click's volume or drop every other beat so you have to hold the time yourself. A player who can keep time when the click is quiet has learned more than one who only plays with it."),
  ("h2","Noise, neighbours and a practice pad"),
  ("p","In a flat, an hour on a pad with a fixed routine is real practice. Rudiments, stick control and reading rhythm all work on a pad, and an electronic kit with headphones covers grooves. Moha teaches drums online, or in person in Cairo by arrangement.")],
 "ar":[("h2","لماذا الروديمنت وأي منها"),
  ("p","الروديمنت أنماط صغيرة يُبنى منها العزف على الدرامز. وهي عشرات، لكن من يعمل على طقم يحتاج في البداية إلى عدد قليل: الضربات المفردة والمزدوجة والباراديدل والفلام. تعلّمها جيداً بدل أن تتعلم كثيراً بشكل سيئ."),
  ("h2","الإمساك وارتفاع الضربة"),
  ("p","نقطة ارتكاز مرتخية بين الإبهام والسبابة تدع العصا ترتد عن الرأس. وإن أُمسكت العصا بإحكام ضاع الارتداد وتولّت الذراع العمل. أبقِ ارتفاع الضربة نفسه لكل نغمة عند شدة معينة، وغيّر الارتفاع لا القوة حين تغيّر الشدة."),
  ("h2","الضربات المزدوجة من الارتداد"),
  ("p","الضربة الثانية في المزدوجة يجب أن تأتي من ارتداد العصا لا من ضربة ثانية. ابدأ ببطء بنغمتين متساويتين، ودع العصا ترتد، ولا ترفع السرعة إلا حين تبدو الثانية ممتلئة كالأولى."),
  ("h2","نقل الروديمنت إلى الطقم"),
  ("p","الباراديدل على السنير نمط. والنمط نفسه منقولاً بين السنير والتومات، أو بين الهاي هات والسنير، يصبح فيلاً أو جروفاً. اعزف الباراديدل على البادة، ثم وزّعه ببطء حول الطقم مع إبقاء التشديد على النغمة نفسها."),
  ("h2","ما الذي يجعل الجروف مريحاً"),
  ("p","يبدو الجروف جيداً حين ترتبط الكيك والسنير والهاي هات بنبضة ثابتة واحدة وتتوازن شدة كل منها. النغمات الشبحية هادئة والباك بيت واضح. ومعظم الجروفات التي تبدو خاطئة تتسرع في يد الهاي هات أو تضرب السنير بخفة زائدة."),
  ("h2","مع المترونوم ثم بدونه"),
  ("p","تدرّب مع نقرة على سرعة بطيئة حتى يستقر الجروف في وسطها. ثم اخفض صوت النقرة أو أسقط كل نبضة ثانية لتحتفظ بالوقت بنفسك. فمن يحفظ الوقت والنقرة هادئة تعلّم أكثر ممن لا يعزف إلا معها."),
  ("h2","الضجيج والجيران والبادة"),
  ("p","في شقة، ساعة على بادة بروتين ثابت تدريب حقيقي. الروديمنت والتحكم بالعصا وقراءة الإيقاع كلها تُعمل على البادة، والطقم الإلكتروني بالسماعات يغطي الجروفات. ويدرّس محمد ناصر الدرامز أونلاين أو حضورياً في القاهرة بالاتفاق.")]},
"oud-right-hand-technique-for-intermediate-players":{
 "en":[("h2","The right hand makes the sound"),
  ("p","On the oud the left hand chooses the note and the right hand decides how it sounds: its attack, its length, its colour. Two players with the same left-hand skill can sound very different because of the right hand."),
  ("h2","The pick and the wrist"),
  ("p","The pick is held between the thumb and first finger, with enough grip to stay put and enough freedom to move. The motion comes mainly from the wrist and a little from the forearm, not from the fingers or the whole arm. If the hand tires quickly, the grip is usually too tight."),
  ("h2","Down and up are not the same"),
  ("p","A down stroke and an up stroke feel and sound a little different, and learning to match them is the main work of the right hand. Practise alternating strokes on an open course and listen for the same volume and the same tone in both directions."),
  ("h2","Where you strike"),
  ("p","The sound changes with where the pick meets the strings. Closer to the bridge the tone is brighter and thinner, and nearer the end of the neck or over the soundhole it is rounder and softer. Choose the place on purpose, and keep it consistent within a phrase unless you want the colour to change."),
  ("h2","Playing a course, not one string"),
  ("p","Each course has two strings, and the pick has to meet both cleanly. A stroke that catches one string before the other gives a dull, split sound. Check this slowly on open courses before speeding up."),
  ("h2","Rhythm patterns and stroke direction"),
  ("p","Choose a stroke direction for each note of a phrase and keep it the same each time you play it. Strong beats often take the down stroke, and consistency lets the hand learn the phrase as a movement. Repeated notes and fast passages need a pattern the wrist can keep up."),
  ("h2","Ornaments and tremolo"),
  ("p","Ornaments in Arabic music depend on a controlled right hand as much as the left. Tremolo, a fast repeated stroke on one note, only sounds good if the strokes are even, and practising it slowly and increasing the speed in small steps is how it becomes even. Moha teaches oud online, or in person in Cairo by arrangement.")],
 "ar":[("h2","اليد اليمنى تصنع الصوت"),
  ("p","على العود تختار اليد اليسرى النغمة وتقرر اليد اليمنى كيف تبدو: هجومها وطولها ولونها. عازفان لهما مهارة اليسرى نفسها قد يبدوان مختلفين تماماً بسبب اليد اليمنى."),
  ("h2","الريشة والرسغ"),
  ("p","تُمسك الريشة بين الإبهام والسبابة، بقبضة تكفي لتثبتها وحرية تكفي لتتحرك. والحركة تأتي أساساً من الرسغ وقليلاً من الساعد، لا من الأصابع ولا من الذراع كلها. فإن تعبت اليد سريعاً فالقبضة غالباً مشدودة أكثر مما يلزم."),
  ("h2","النزول والصعود ليسا متماثلين"),
  ("p","ضربة النزول وضربة الصعود تختلفان قليلاً في الإحساس والصوت، وتعلّم مطابقتهما هو العمل الأساسي لليد اليمنى. تدرّب على ضربات متبادلة على زوج مفتوح وأصغِ إلى الشدة نفسها واللون نفسه في الاتجاهين."),
  ("h2","أين تضرب"),
  ("p","يتغير الصوت بتغير موضع التقاء الريشة بالأوتار. فكلما اقتربت من المشط كان اللون أسطع وأرق، وكلما اقتربت من نهاية الزند أو فوق فتحة الصوت صار أدفأ وأنعم. اختر الموضع عن قصد، وأبقِه ثابتاً في العبارة الواحدة ما لم تُرد تغيير اللون."),
  ("h2","عزف الزوج لا وتر واحد"),
  ("p","لكل زوج وتران، والريشة يجب أن تلاقيهما معاً بنظافة. والضربة التي تلتقط وتراً قبل الآخر تعطي صوتاً مبهماً منقسماً. افحص ذلك ببطء على الأزواج المفتوحة قبل التسريع."),
  ("h2","أنماط الإيقاع واتجاه الضربة"),
  ("p","اختر اتجاه ضربة لكل نغمة في العبارة وأبقِه نفسه كلما عزفتها. والنبضات القوية تأخذ غالباً ضربة النزول، والثبات يتيح لليد أن تتعلم العبارة كحركة. والنغمات المتكررة والمقاطع السريعة تحتاج نمطاً يستطيع الرسغ مجاراته."),
  ("h2","الزخارف والتريمولو"),
  ("p","الزخارف في الموسيقى العربية تعتمد على يد يمنى متحكَّمة كما تعتمد على اليسرى. والتريمولو، ضربة سريعة متكررة على نغمة واحدة، لا يبدو جيداً إلا إذا تساوت الضربات، وتدريبه ببطء ورفع السرعة بخطوات صغيرة هو ما يجعله متساوياً. ويدرّس محمد ناصر العود أونلاين أو حضورياً في القاهرة بالاتفاق.")]}}
_pw46=_HW2.write
class _Cap46:
    def write(s2,t):
        s2.buf=t; return len(t) if isinstance(t,str) else 0
    def __getattr__(s2,n): return lambda *a,**k: None
def _write46(s,t):
    if not isinstance(t,str) or "<main" not in t:
        return _pw46(s,t)
    cap=_Cap46(); cap.buf=None
    _origf=s.f
    s.f=cap
    try:
        _pw46(s,t)
    finally:
        s.f=_origf
    out=cap.buf if isinstance(cap.buf,str) else t
    _pth=_os.path.relpath(str(getattr(s,"_p",""))).replace("\\","/")
    _a=_pth.startswith("ar/")
    if _a: _pth=_pth[3:]
    _s46=_pth[:-11] if _pth.endswith("/index.html") else ""
    if _s46 in _DEEP46 and '<p class="cta">' in out:
        parts=[]
        for tag,txt in _DEEP46[_s46]["ar" if _a else "en"]:
            parts.append("<%s>%s</%s>"%(tag,txt,tag))
        out=_ins_once(out,"".join(parts))
    return s.f.write(out)
_HW2.write=_write46

exec(open("gen6.py",encoding="utf-8").read())

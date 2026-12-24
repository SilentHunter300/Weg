# جرامر A1 إضافي — شرح وتمارين أصلية
GRAMMAR_A1X = [
 {"t":"mein / dein: الملكية","r":"mein بتاعي، dein بتاعك، sein بتاعه، ihr بتاعها، unser بتاعنا، euer بتاعكم، Ihr بتاع حضرتك.\nبتاخد نفس نهايات ein: mein Vater، meine Mutter، mein Kind، meine Eltern.\nفي الـ Akkusativ المذكر بس بيتغير: meinen Vater.",
  "ex":[["Das ist mein Bruder.","ده أخويا."],["Wo ist deine Tasche?","شنطتك فين؟"],["Ich besuche meinen Onkel.","بزور عمي."]]},
 {"t":"dürfen / sollen / wollen","r":"dürfen = مسموح. nicht dürfen = ممنوع.\nsollen = حد تاني طالب مني (الدكتور، المدير).\nwollen = أنا عايز بقوة (أقوى من möchten).\nكلهم: الفعل التاني يروح آخر الجملة.",
  "ex":[["Hier darf man nicht rauchen.","ممنوع التدخين هنا."],["Der Arzt sagt, ich soll viel trinken.","الدكتور بيقول أشرب كتير."],["Ich will Deutsch lernen.","عايز أتعلم ألماني."]]},
 {"t":"الأمر مع du و ihr","r":"du: شيل -st من الفعل: du kommst ← Komm!\nلو الفعل بيغير a ← ä بيرجع: du fährst ← Fahr!\nihr: زي المضارع من غير ihr: ihr kommt ← Kommt!\nsein شاذ: Sei! / Seid!",
  "ex":[["Komm bitte her!","تعالى هنا لو سمحت."],["Sei leise!","اسكت / وطّي صوتك."],["Kommt, wir gehen!","يلا بينا."]]},
 {"t":"mich / mir: الضماير","r":"Akkusativ: mich، dich، ihn، sie، es، uns، euch، sie/Sie.\nDativ: mir، dir، ihm، ihr، ihm، uns، euch، ihnen/Ihnen.\nihn للمذكر بس في الـ Akkusativ: Ich sehe ihn.",
  "ex":[["Kannst du mich anrufen?","ممكن تكلمني؟"],["Ich helfe dir.","هساعدك."],["Der Film gefällt mir.","الفيلم عاجبني."]]},
 {"t":"حروف الجر مع Dativ","r":"aus، bei، mit، nach، seit، von، zu ← دايماً Dativ.\nder ← dem، die ← der، das ← dem، الجمع ← den (+n).\nاختصارات: zu dem = zum، zu der = zur، bei dem = beim، von dem = vom.",
  "ex":[["Ich fahre mit dem Bus.","بركب الأتوبيس."],["Ich gehe zum Arzt.","رايح للدكتور."],["Sie kommt aus der Türkei.","هي من تركيا."]]},
 {"t":"war و hatte: الماضي السريع","r":"مع sein و haben بنستخدم الماضي البسيط بدل Perfekt.\nich war، du warst، er war، wir waren، ihr wart، sie waren.\nich hatte، du hattest، er hatte، wir hatten، ihr hattet، sie hatten.",
  "ex":[["Gestern war ich müde.","امبارح كنت تعبان."],["Wir hatten keine Zeit.","مكانش عندنا وقت."],["Wo warst du?","كنت فين؟"]]},
 {"t":"man: الناس / الواحد","r":"man = أي حد / الناس عموماً.\nالفعل معاه زي er: man spricht، man kann.\nمفيدة في القواعد والتعليمات.",
  "ex":[["In Deutschland trinkt man viel Kaffee.","في ألمانيا الناس بتشرب قهوة كتير."],["Wie sagt man das auf Deutsch?","بتتقال إزاي بالألماني؟"],["Hier kann man gut essen.","هنا ينفع تاكل كويس."]]},
 {"t":"und / aber / oder / denn","r":"الأدوات دي بتربط جملتين ومش بتغير ترتيب الكلام: الفعل يفضل في المكان التاني.\nund = و، aber = بس، oder = ولا، denn = عشان (السبب).\nفرق denn عن weil: مع weil الفعل بيروح الآخر.",
  "ex":[["Ich bleibe zu Hause, denn ich bin krank.","هقعد في البيت عشان أنا عيان."],["Er ist nett, aber er redet viel.","هو لطيف بس بيتكلم كتير."],["Trinkst du Tee oder Kaffee?","بتشرب شاي ولا قهوة؟"]]},
 {"t":"welcher? / dieser","r":"welcher؟ = أنهي؟ dieser = ده / دي.\nنهاياتهم زي der: welcher Mann، welche Frau، welches Kind، welche Leute.\nAkkusativ مذكر: welchen / diesen.",
  "ex":[["Welche Jacke nimmst du?","هتاخد أنهي جاكيت؟"],["Dieser Pullover ist schön.","البلوفر ده حلو."],["Ich nehme diesen.","هاخد ده."]]},
 {"t":"wer / wen / wem","r":"wer؟ = مين (اللي بيعمل).\nwen؟ = مين (Akkusativ).\nwem؟ = لمين / مع مين (Dativ).\nwas؟ = إيه.",
  "ex":[["Wer kommt heute?","مين جاي النهارده؟"],["Wen besuchst du?","بتزور مين؟"],["Wem gehört das Handy?","الموبايل ده بتاع مين؟"]]},
]

DRILLS_A1X = {
 "mein / dein: الملكية":[
  ["Das ist ___ Schwester. (بتاعتي)",["mein","meine","meinen"],1,"Schwester مؤنث ← meine"],
  ["Ich suche ___ Schlüssel. (بتاعي)",["mein","meine","meinen"],2,"Akkusativ مذكر ← meinen"],
  ["Wie heißt ___ Bruder? (بتاعك)",["dein","deine","deinen"],0,"Nominativ مذكر ← dein"],
  ["Das sind ___ Kinder. (بتاعتنا)",["unser","unsere","unseren"],1,"الجمع ← unsere"]],
 "dürfen / sollen / wollen":[
  ["Im Kino ___ man nicht telefonieren.",["darf","soll","will"],0,"ممنوع ← nicht dürfen"],
  ["Der Chef sagt, ich ___ den Bericht schicken.",["darf","soll","will"],1,"طلب من حد تاني ← sollen"],
  ["Ich ___ nächstes Jahr nach Berlin fahren.",["darf","soll","will"],2,"نيتي أنا ← wollen"],
  ["___ ich hier parken?",["Darf","Soll","Will"],0,"بسأل مسموح ولا لا ← dürfen"]],
 "الأمر مع du و ihr":[
  ["(du / kommen) ___ schnell!",["Kommst","Komm","Kommt"],1,"du ← شيل -st"],
  ["(ihr / warten) ___ bitte!",["Wartet","Wart","Warten"],0,"ihr ← زي المضارع"],
  ["(du / sein) ___ ruhig!",["Bist","Sei","Seid"],1,"sein مع du ← Sei"],
  ["(du / fahren) ___ langsam!",["Fähr","Fahr","Fahrst"],1,"ä بترجع a ← Fahr"]],
 "mich / mir: الضماير":[
  ["Ich liebe ___. (هو)",["er","ihn","ihm"],1,"Akkusativ مذكر ← ihn"],
  ["Kannst du ___ helfen? (أنا)",["mich","mir","ich"],1,"helfen + Dativ ← mir"],
  ["Ich rufe ___ morgen an. (انت)",["dich","dir","du"],0,"anrufen + Akkusativ ← dich"],
  ["Das Essen schmeckt ___. (احنا)",["uns","euch","wir"],0,"schmecken + Dativ ← uns"]],
 "حروف الجر مع Dativ":[
  ["Ich fahre mit ___ Zug.",["der","dem","den"],1,"der Zug ← mit dem"],
  ["Sie wohnt bei ___ Eltern.",["den","dem","der"],0,"جمع Dativ ← den"],
  ["Ich gehe ___ Bank.",["zum","zur","zu"],1,"die Bank ← zur"],
  ["Er kommt gerade ___ Arbeit.",["von der","vom","von den"],0,"die Arbeit ← von der"]],
 "war و hatte: الماضي السريع":[
  ["Gestern ___ ich krank.",["war","hatte","bin"],0,"sein ← war"],
  ["Wir ___ viel Spaß.",["waren","hatten","hattet"],1,"haben مع wir ← hatten"],
  ["___ du im Urlaub?",["Warst","War","Wart"],0,"du ← warst"],
  ["Ihr ___ keine Zeit.",["hattet","hatten","hattest"],0,"ihr ← hattet"]],
 "man: الناس / الواحد":[
  ["Hier ___ man Deutsch.",["sprechen","spricht","sprichst"],1,"man زي er ← spricht"],
  ["Wie ___ man das?",["schreibt","schreiben","schreibst"],0,"man ← schreibt"],
  ["Man ___ hier nicht laut sein.",["darf","dürfen","darfst"],0,"man ← darf"],
  ["Was ___ man in Kairo?",["isst","essen","esst"],0,"man ← isst"]],
 "und / aber / oder / denn":[
  ["Ich lerne Deutsch, ___ ich arbeite in einer deutschen Firma.",["denn","aber","oder"],0,"السبب ← denn"],
  ["Das Hotel ist schön, ___ teuer.",["denn","aber","oder"],1,"عكس ← aber"],
  ["Kommst du heute ___ morgen?",["und","oder","denn"],1,"اختيار ← oder"],
  ["Ich bin müde, denn ___",["ich habe schlecht geschlafen","ich schlecht geschlafen habe","habe ich schlecht geschlafen"],0,"بعد denn الترتيب عادي"]],
 "welcher? / dieser":[
  ["___ Buch liest du?",["Welcher","Welche","Welches"],2,"das Buch ← welches"],
  ["Ich kaufe ___ Rock.",["dieser","diesen","dieses"],1,"Akkusativ مذكر ← diesen"],
  ["___ Farbe magst du?",["Welche","Welcher","Welches"],0,"die Farbe ← welche"],
  ["___ Tisch ist frei.",["Dieser","Diesen","Diese"],0,"Nominativ مذكر ← dieser"]],
 "wer / wen / wem":[
  ["___ hat angerufen?",["Wer","Wen","Wem"],0,"اللي عمل ← wer"],
  ["___ hast du gesehen?",["Wer","Wen","Wem"],1,"sehen + Akkusativ ← wen"],
  ["Mit ___ gehst du ins Kino?",["wer","wen","wem"],2,"mit + Dativ ← wem"],
  ["___ machst du am Wochenende?",["Wer","Was","Wem"],1,"حاجة مش شخص ← was"]],
}

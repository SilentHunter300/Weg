# اختبارات قصيرة على شكل Goethe — محتوى أصلي (مش من امتحانات حقيقية)
# h = Hören (الموبايل بينطق)، l = Lesen (نص + richtig/falsch)، g = Wortschatz/Grammatik، w = Schreiben (تملا خانات)
EXAMS = {
"A1": {"t":"Start Deutsch 1 (A1)","parts":[
 {"s":"h","items":[
  {"au":"Der Zug nach Hamburg fährt heute von Gleis sieben.","q":"Von welchem Gleis fährt der Zug?","o":["Gleis 7","Gleis 11","Gleis 17"],"a":0},
  {"au":"Hallo Anna, hier ist Tom. Wir treffen uns morgen um halb drei im Café.","q":"Wann treffen sie sich?","o":["um 2:30","um 3:30","um 2:00"],"a":0},
  {"au":"Der Supermarkt ist von Montag bis Samstag geöffnet, am Sonntag ist er geschlossen.","q":"Wann ist der Supermarkt zu?","o":["am Samstag","am Sonntag","am Montag"],"a":1},
  {"au":"Ich möchte zwei Brötchen und einen Kaffee, bitte. – Das macht vier Euro fünfzig.","q":"Was kostet das?","o":["4,15 €","5,40 €","4,50 €"],"a":2},
  {"au":"Frau Müller ist heute nicht im Büro. Sie ist krank.","q":"Wo ist Frau Müller?","o":["im Büro","zu Hause","im Urlaub"],"a":1}]},
 {"s":"l","text":"Hallo Youssef,\nam Samstag mache ich eine Party. Sie beginnt um 19 Uhr bei mir zu Hause. Bitte bring etwas zu trinken mit. Meine Adresse ist Gartenstraße 12. Kommst du?\nViele Grüße\nLaura","items":[
  {"st":"Die Party ist am Samstag.","a":True},
  {"st":"Die Party beginnt um 9 Uhr.","a":False},
  {"st":"Youssef soll Essen mitbringen.","a":False},
  {"st":"Laura wohnt in der Gartenstraße.","a":True}]},
 {"s":"g","items":[
  {"q":"Ich ___ aus Ägypten.","o":["komme","kommst","kommt"],"a":0},
  {"q":"Wie ___ du?","o":["heiße","heißt","heißen"],"a":1},
  {"q":"Das ist ___ Tisch.","o":["eine","ein","einen"],"a":1},
  {"q":"Ich habe ___ Auto.","o":["kein","keine","nicht"],"a":0},
  {"q":"___ wohnst du? – In Kairo.","o":["Wer","Wo","Was"],"a":1},
  {"q":"Ich stehe um sechs Uhr ___.","o":["an","ein","auf"],"a":2}]},
 {"s":"w","text":"Mein Name ist Karim Hassan. Ich bin 28 Jahre alt und komme aus Ägypten. Jetzt wohne ich in Köln. Ich bin Ingenieur von Beruf.","fields":[
  {"l":"Familienname","a":["hassan"]},{"l":"Alter","a":["28","achtundzwanzig"]},{"l":"Herkunftsland","a":["ägypten","aegypten"]},{"l":"Beruf","a":["ingenieur"]}]}]},
"A2": {"t":"Goethe-Zertifikat A2","parts":[
 {"s":"h","items":[
  {"au":"Achtung, eine Durchsage: Der ICE nach München hat heute circa zwanzig Minuten Verspätung.","q":"Was ist mit dem Zug?","o":["Er fällt aus.","Er kommt später.","Er fährt von einem anderen Gleis."],"a":1},
  {"au":"Guten Tag, hier ist die Praxis Dr. Weber. Ihr Termin am Dienstag muss leider ausfallen. Können Sie am Donnerstag um zehn kommen?","q":"Wann ist der neue Termin?","o":["Dienstag um 10","Donnerstag um 10","Donnerstag um 2"],"a":1},
  {"au":"Ich hätte gern die Jacke in Größe M. Die in L ist mir zu groß.","q":"Was ist das Problem?","o":["Die Jacke ist zu teuer.","Die Jacke ist zu klein.","Die Jacke ist zu groß."],"a":2},
  {"au":"Wir wollten am Wochenende wandern, aber es soll regnen. Deshalb gehen wir ins Museum.","q":"Was machen sie am Wochenende?","o":["Sie wandern.","Sie gehen ins Museum.","Sie bleiben zu Hause."],"a":1},
  {"au":"Kannst du bitte auf dem Rückweg Milch und Eier kaufen? Brot haben wir noch.","q":"Was soll er kaufen?","o":["Milch und Brot","Eier und Brot","Milch und Eier"],"a":2}]},
 {"s":"l","text":"Wohnung zu vermieten\nSchöne 2-Zimmer-Wohnung, 55 m², 3. Stock mit Aufzug, Balkon. Miete: 750 € warm. Ab 1. März frei. Haustiere nicht erlaubt. Besichtigung am Samstag ab 11 Uhr. Tel. 0221 448812","items":[
  {"st":"Die Wohnung hat einen Balkon.","a":True},
  {"st":"Die Nebenkosten kommen noch dazu.","a":False},
  {"st":"Man darf einen Hund mitbringen.","a":False},
  {"st":"Man kann die Wohnung am Samstag ansehen.","a":True}]},
 {"s":"g","items":[
  {"q":"Ich fahre mit ___ Bus zur Arbeit.","o":["den","dem","der"],"a":1},
  {"q":"Ich bleibe zu Hause, weil ich krank ___.","o":["bin","sein","bist"],"a":0},
  {"q":"Gestern ___ ich keine Zeit.","o":["habe","hatte","hat"],"a":1},
  {"q":"Ich lege das Buch auf ___ Tisch.","o":["dem","den","der"],"a":1},
  {"q":"Berlin ist größer ___ München.","o":["wie","als","dann"],"a":1},
  {"q":"Wir treffen ___ um acht.","o":["uns","euch","sich"],"a":0}]},
 {"s":"w","text":"Ordne die Wörter zu einem Satz (اكتب الجملة صح):","fields":[
  {"l":"weil / ich / lerne / Deutsch / es / brauche / ich (Anfang: Ich lerne Deutsch, …)","a":["ich lerne deutsch weil ich es brauche"]},
  {"l":"morgen / ich / arbeiten / muss (Anfang: Morgen …)","a":["morgen muss ich arbeiten"]},
  {"l":"habe / ich / gegessen / Pizza (Anfang: Ich …)","a":["ich habe pizza gegessen"]},
  {"l":"um / auf / stehe / ich / sieben (Anfang: Ich …)","a":["ich stehe um sieben auf"]}]}]},
"B1": {"t":"Goethe-Zertifikat B1","parts":[
 {"s":"h","items":[
  {"au":"Obwohl die Solaranlage am Anfang teuer ist, spart man langfristig viel Geld bei den Stromkosten.","q":"Was sagt der Sprecher über die Solaranlage?","o":["Sie lohnt sich nicht.","Sie ist am Anfang billig.","Sie spart auf Dauer Geld."],"a":2},
  {"au":"Wegen Bauarbeiten bleibt die Linie U3 bis Freitag gesperrt. Bitte nutzen Sie die Busse als Ersatz.","q":"Was sollen die Fahrgäste machen?","o":["Mit dem Bus fahren.","Bis Freitag warten.","Ein Taxi nehmen."],"a":0},
  {"au":"Ich würde gern im Ausland arbeiten, aber zuerst möchte ich mein Studium abschließen.","q":"Was möchte die Person zuerst?","o":["im Ausland arbeiten","das Studium beenden","eine neue Stelle suchen"],"a":1},
  {"au":"Die Besprechung wird auf nächsten Montag verschoben, damit alle Kollegen teilnehmen können.","q":"Warum wird die Besprechung verschoben?","o":["Weil der Chef krank ist.","Damit alle dabei sein können.","Weil der Raum besetzt ist."],"a":1},
  {"au":"Einerseits finde ich Homeoffice praktisch, andererseits fehlt mir der Kontakt zu den Kollegen.","q":"Wie findet die Person Homeoffice?","o":["nur positiv","nur negativ","es hat Vor- und Nachteile"],"a":2}]},
 {"s":"l","text":"Leserbrief: Immer mehr Menschen arbeiten von zu Hause. Ich arbeite seit zwei Jahren im Homeoffice. Die Fahrt zur Arbeit fällt weg, deshalb habe ich mehr Zeit für meine Familie. Trotzdem gehe ich einmal pro Woche ins Büro, weil mir die Gespräche mit den Kollegen wichtig sind. Meiner Meinung nach ist eine Mischung die beste Lösung. – Sara K., Köln","items":[
  {"st":"Sara arbeitet seit zwei Jahren von zu Hause.","a":True},
  {"st":"Sara hat jetzt weniger Zeit für die Familie.","a":False},
  {"st":"Sara geht nie ins Büro.","a":False},
  {"st":"Sara findet eine Mischung aus Büro und Homeoffice am besten.","a":True}]},
 {"s":"g","items":[
  {"q":"Wenn ich mehr Zeit ___, würde ich reisen.","o":["habe","hätte","hatte"],"a":1},
  {"q":"Der Bericht ___ gestern geschickt.","o":["wurde","würde","war"],"a":0},
  {"q":"Der Kollege, ___ neben mir sitzt, ist nett.","o":["den","der","dem"],"a":1},
  {"q":"Ich lerne Deutsch, ___ bei der Arbeit besser zu sprechen.","o":["damit","um","weil"],"a":1},
  {"q":"Es regnet. ___ gehen wir spazieren.","o":["Obwohl","Trotzdem","Weil"],"a":1},
  {"q":"Ich habe vergessen, dir die Datei ___ schicken.","o":["zu","um","für"],"a":0}]},
 {"s":"w","text":"Ergänze die E-Mail an deine Chefin (كمّل الكلمة الناقصة):","fields":[
  {"l":"Sehr ___ Frau Weber,","a":["geehrte"]},
  {"l":"leider kann ich morgen nicht zur Besprechung kommen, ___ ich einen Arzttermin habe.","a":["weil","da"]},
  {"l":"Könnten wir die Besprechung auf Donnerstag ___?","a":["verschieben"]},
  {"l":"Mit freundlichen ___","a":["grüßen","gruessen"]}]}]},
}

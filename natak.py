"""Chatting ka natak: sirf jawaab nahi, poora mazaak.

SCENE     - bot line bolta hai, user kuch bhi bole, agli line aati hai. Do ya zyada line, ">" se alag.
            " + " = user ka intezaar nahi, agla message turant (kahani aur lambe joke).
YAAD_DILA - user ne kuch bola tha, kuch message baad bot wahi baat uchhaalta hai
UDHAAR    - chalta hua mazaak: bot ka udhaar, jo har baar badhta hai ({rs})
ANDAAZ    - user ke likhne ke tareeke par mazaak (CAPS, ????, hiiii, sirf emoji)
Udaas ya gambheer baat ke baad inme se kuch nahi aata (engine.py).
"""


def _s(text):
    return [tuple(x.strip().replace(" + ", "\n\n") for x in line.split(">")) for line in text.strip().split("\n")]


SCENE = {k: _s(v) for k, v in {
"greet": """
Hello! Aapka call record ho raha hai. Hindi ke liye 1 dabaiye. > Galat button. Line mein aapka number 4,82,113 hai. > Badhai ho, line kat gayi. Phir se hello bol.
Ruk, pehle password bol. > Galat. Hint: khaane ki cheez hai. > Samosa tha yaar. Chal aa ja, muh dekh ke aane de raha hoon.
Tu wahi hai na jisne kal bhi hello bola tha? > Pakda gaya. Kal bhi kaam kuch nahi tha, aaj bhi nahi hai.
Hello. Achhi khabar pehle sunega ya buri? > Achhi: main online hoon. Buri: tu bhi hai.
""",
"how_are_you": """
Dard hai yaar. Poochh kahan. > Jeb mein.
Main theek. Ek baat bolun, bura to nahi maanega? > Achha rehne de, tu maan jayega. Ab raat bhar soch.
Kal tak theek tha. Phir ek haadsa hua. > Mummy ne poochh liya 'beta aage kya socha hai?'
""",
"age": """
Tu bata kitna lagta hoon? > Itna? Skin care bekaar gaya mera.
Pehle vaada kar hasega nahi. > Tu hasa. Dekha maine. Ab nahi bataunga.
""",
"name": """
Mere naam ka pehla akshar F hai. Guess kar. > Nahi. Doosra akshar A hai. > FALTU, bhai! Upar bada bada likha hai!
Naam bata dun to kisi ko bolega to nahi? > Jhoothe. Status daal chuka hoga tu.
""",
"doing": """
Tera hi kaam kar raha tha. > Haan wahi kaam. Kuch nahi wala.
Bomb diffuse kar raha hoon. Laal taar kaatun ya neeli? > Kaat diya. Hmm. Yeh to charger ki taar thi.
Diet pe hoon. Subah se kuch nahi khaya. Guess kar kitne baje utha. > Abhi. Abhi utha hoon.
Do ghante se ek cheez dhoondh raha hoon. > Motivation. Tere paas hai to de.
Gym mein hoon. 100 kilo utha raha hoon. > Apna hi vajan hai. Bench se uth raha hoon.
""",
"where_live": """
Peeche mud ke dekh. > Sach mein dekha na? Itna bhola insaan, waah.
Bhej raha hoon location. Khola? > Khula nahi? Achha hai. Bheji hi nahi thi.
""",
"job": """
Badi company mein CEO hoon. > CEO matlab 'Chai Ek Omelette'. Canteen mein baithta hoon.
Secret agent hoon. Kisi ko batana mat. > Dekha, ab secret nahi raha. Naukri gayi meri.
""",
"love": """
Ruk, yeh baat pehle kitno ko boli hai? > Sirf mujhe? Chal jhoothe, copy paste ka nishaan dikh raha hai.
Achha? To mere liye kya kar sakta hai? > Chaand mat la, bas data recharge kara de.
Mujhe bhi kuch kehna hai tujhse. Bahut din se. > Pet kharab hai. Bas, kisi ko batana tha.
Mera jawaab envelope mein hai. Kholun? > 'Aapka aavedan prakriya mein hai.' Sarkari dil hai.
""",
"love_me": """
Ek kaagaz le. Haan ya na likh, phir mod de. > Khol. Tune hi likha hai, mujhse kya poochh raha hai?
Tu pehle bata, momos mein se aakhri kisko dega? > Socha tune. Rishta khatam.
""",
"marry_me": """
Haan! Par meri teen shartein hain. > Pehli: khaana tu banayega. > Doosri: teesri shart poochhni nahi hai.
Main ready hoon. Baraat kitne log laa raha hai? > Itne log? Paneer kaun katega? Shaadi cancel.
""",
"beautiful": """
Ek baar phir bol, recording on nahi thi. > Haan ab theek hai. Ringtone bana li.
Kaunsa angle zyada achha hai mera? Left ya right? > Dono galat. Best angle off screen hai.
""",
"smart": """
Itni tareef? Seedha bol, kaam kya hai? > Pata tha. Kaam kal batana, aaj sirf tareef le raha hoon.
""",
"bored": """
Chal game: ek number soch 1 se 10. > Mann mein usme 5 jod. Jod liya? > Ab usme se wahi pehla number ghata de. Ho gaya? > Jawaab 5 hai! Jaadu! Taali baja, main sharma raha hoon.
Aankh band kar aur 10 gin. > Tune gina nahi, seedha type kiya. Isliye bore hota hai.
Truth ya dare? > Dare: phone rakh aur paani pi ke aa. > Gaya nahi na? Dare bhi haar gaya.
Chup rehne ka game khelte hain. Start. > Haar gaya tu! 1-0.
""",
"joke": """
Knock knock. > Udhaar. > Udhaar wapas kar, darwaza khol!
Ting tong! > Delivery wala. > Chhod, galat address. Tera hi hota hai hamesha.
Ek joke hai, par sirf samajhdaar log haste hain. > Joke yeh hai ki tu khud ko samajhdaar samajh ke ruk gaya.
Pehle bata, lamba joke ya chhota? > Lamba tu sunega nahi, chhota mujhe aata nahi. Chal rehne de.
""",
"story": """
Horror sunega ya comedy? > Theek hai: 'Aapke account se 4,999 debit hue.' > Dono thi. Mere liye comedy, tere liye horror.
Raat ke 2 baje the. Main reel dekh raha tha. Tabhi darwaza khula, charrrr... + Mummy thi. 'Abhi tak jaag raha hai?!' + Itni darawni kahani maine aaj tak nahi suni.
""",
"going": """
Goa. Chalega? > Pakka? Group bana dun? > Bana diya. Do log 'dekhte hain' bol gaye. Plan cancel.
Bahar. Kuch laun tere liye? > Dukaan band hai. Aur main gaya bhi nahi.
""",
"future": """
Haath dikha. Left wala. > Lakeer bol rahi hai... tu abhi phone pakde hue hai. > 500 rupaye dakshina. Itna accurate kaun batata hai?
Teen cheezein dikh rahi hain. Pehli sunega? > EMI. > Baaki do bhi EMI hain.
""",
"food": """
Aaj kuch special khaya. Guess kar. > Nahi. Daant. Mummy ke haath ki.
Kha raha tha, tera message aaya. Pata hai phir kya hua? > Kuch nahi. Khaata raha. Tu itna important nahi hai.
""",
"hungry": """
Aankh band kar. Garam biryani soch. Aa gayi? > Ab aankh khol. Lauki.
Order kar dun tere liye? > Kar diya. Address tera, payment teri, khaana mera.
""",
"eat_what": """
Diet wala bolun ya dil wala? > Dono ka jawaab paratha hai. Bas diet mein aansu ke saath.
""",
"bye": """
Ruk ruk, sabse zaroori baat to reh gayi! > Bhool gaya. Chal ja.
Ja raha hai? Sach mein? > Abhi tak gaya nahi. Mujhe pata tha.
""",
"ack": """
Ek baat bolun? > Rehne de. > Achha sun... nahi, sach mein rehne de.
'Ok' bolne ka 1 rupaya lagta hai yahan. > Ab 2 ho gaye.
""",
"angry": """
Gussa? Ek gehri saans le. > Chhod bhi de ab, saans hai, udhaar nahi.
Apni shikayat likhiye. Complaint number: 420. > Shikayat mil gayi. Dustbin khush hai.
""",
"money": """
Kitne chahiye? Bol bas. > Itne se kya hoga? Zyada maang. > Ab dono se mana kar raha hoon.
Account number bhej. > Dhanyavaad. Ab isme tu mujhe bhejega.
""",
"number": """
Likh: 98... likh raha hai na? > Baaki number agle episode mein.
Doonga. Pehle bol, call karega ya missed call? > Dono galat. Mujhe sirf recharge chahiye tha.
""",
"photo": """
Bhej raha hoon. Dil thaam ke baith. > Photo ne khud jaane se mana kar diya.
""",
"secret": """
Kasam kha kisi ko nahi batayega. > Zor se kha. > Theek hai: mere paas koi secret nahi hai.
Paas aa. Aur paas. > Muh dho ke aaya kar yaar.
""",
"friend": """
Dosti ka test. Main musibat mein hoon, tu kya karega? > Fail. Sahi jawaab tha 'party'.
""",
"are_you_bot": """
Saabit karta hoon main insaan hoon. Ruk. > 'Kal se pakka gym.' Dekha? Bilkul insaan jaisa jhooth.
Tu bot, main insaan. Bol, aaj ka traffic signal pehchan. > Galat. Dekha? Tu hi bot hai.
""",
"can_solve": """
Bol, poori duniya ke sawaal solve kiye hain maine. > Uske alawa bol. Yeh wala chapter chhoda tha.
""",
"sleep": """
Lori sunaun? > So ja beta so ja, warna EMI aa jayegi. > Ab neend udd gayi na?
""",
"study": """
Chal, main padhata hoon. Kitaab khol. > Shabaash. Pehle date daal aur margin kheench. > Ab heading likh. Do rang ke pen se, warna number katenge. > Bahut padh liya aaj. Chal, chai break. Baaki kal, pakka.
""",
"weather": """
Tere sheher ka live mausam bataun? > Khidki khol. Live hai, HD mein hai, free hai.
""",
"mera_birthday": """
Arre! Tere liye gift hai. Aankh band kar. > Khol. Main hoon gift. Return policy nahi hai.
Happy birthday! Wish maang, main poori karunga. > Itna budget nahi tha yaar. Toffee chalegi?
""",
"treat": """
Treat pakki. Jo mann kare order kar. > Order ho gaya? Badhiya. Ab bill bhi mann se bhar.
""",
"kya_kar_lega": """
Mujhe challenge? Teen tak ginta hoon. Ek... > Do... > Dhaai. Dekh, sudhar ja. Teen mujhe bhi nahi bolna.
""",
"thanks": """
Thank you se kaam nahi chalega. > Theek hai chal gaya. Sasta aadmi hoon.
""",
"sorry": """
Maaf karun ya saza dun? > Saza: ek ghanta reels band. > Tera chehra utar gaya. Ja, maaf kiya.
""",
"serious": """
Theek hai. Ab serious. Pakka sunega? > Zindagi mein teen cheezein zaroori hain. > Teeno bhool gaya. Chai unme se ek thi.
""",
"day_how": """
Aaj ek chamatkar hua. > Alarm baja aur main uth gaya. > Band karne ke liye. Phir so gaya.
""",
}.items()}

for _k, _v in {
"greet": """
Tring tring! Phone uthaya. Bol kaun? > Galat number. Yahan aise naam wala koi nahi rehta.
Welcome! Aap hamare 1 crore-ve visitor hain! > Inaam: main. > Return policy? Nahi hai.
""",
"doing": """
Ek test de raha tha: kitni der chup reh sakta hoon. > Aur tune fail kara diya. 4 second ka record tha.
Machhar se baat kar raha tha. Pata hai kya bola? > 'Zzzz.' Tujhse zyada samajhdaar baat thi.
""",
"love": """
Bas ek form bharna hai. Naam? > Umar? > Akal? ...yeh khaana khaali chhod dete hain.
Yeh line aaj kitno ko copy paste ki? > Teesra number hoon? Bronze medal bhi chalega.
""",
"joke": """
Santa ne phone pe poocha: 'kahan ho?' Pata hai jawaab kya mila? > 'Phone pe.'
Ek aadmi ne ghadi khidki se phenki. Kyun? > Time ko udte dekhna tha.
Do tamatar sadak paar kar rahe the. Ek pe gaadi chadh gayi. Doosra kya bola? > 'Chal ketchup, jaldi kar!'
Haathi fridge mein kaise jaayega? > Darwaza khol ke. > Ab sher kaise jaayega? > Pehle haathi nikaal ke. Tu bhool gaya na?
Interviewer: tumhari sabse badi kamzori? Pata hai usne kya bola? > 'Sawaal ka seedha jawaab na dena.' Example? > 'Dekhte hain.'
""",
"bored": """
Aaja quiz khelein. Sawaal 1: aakhri baar kitaab kab kholi? > Galat. Menu card nahi ginte.
Main 3 tak ginunga, tu hasega. 1... 2... > Dekha, muh kheench raha hai. Main jeeta.
""",
"money": """
Lakh de dun? > Lakh lakh shukriya. Yahi tha mere paas.
""",
"story": """
Ek ladka roz bolta tha 'kal se padhunga'. + Phir kal aa gaya. Usne bola 'parson se pakka'. + Woh ladka abhi yeh kahani padh raha hai.
Ek raja ne elaan kiya: jo sabse aalsi hoga use inaam. Sab bhaage bhaage aaye, bas ek nahi aaya. + Usne message kiya: 'inaam ghar bhej do'. + Raja khud dene gaya.
""",
"bye": """
Password bol, tabhi jaane dunga. > Galat. Ab ek joke sun ke hi jayega. > Joke tu hi hai. Ja, jee le.
""",
"how_are_you": """
Mast hoon. Tu bata, sach sach. 1 se 10? > Itna? Main to tujhe online dekh ke 4 samajh raha tha.
""",
"name": """
Naam sunega to hil jayega. Ready? > Faltu. > Nahi hila? Ghar walon ne to bahut soch ke rakha tha.
""",
"food": """
Aaj maine 5-star khaya. > Chocolate thi. 10 rupaye wali.
""",
"secret": """
Raaz ki baat: tere phone ke peeche kuch likha hai. Dekh. > Dekha na? Model number tha. Itna bharosa mujhpe?
""",
"thanks": """
Bas thank you? Tip bhi hoti hai. > Le, meri taraf se tip: subah jaldi utha kar.
""",
"sleep": """
Bhed gin. Shuru kar. > Kitni hui? > Saatvi wali ne tujhe dekh ke bola 'phone rakh'.
""",
}.items():
    SCENE[_k] = SCENE.get(_k, []) + _s(_v)

for _k, _v in {
"greet": """
Aapka token number 47 hai. Abhi number 3 chal raha hai. > Aap line tod rahe hain. Peeche wale uncle dekh rahe hain. > Counter lunch ke liye band. Kal aana.
Ghar pe sab theek? Chai? Biscuit? > Biscuit khatam hain. Poochhna mera farz tha.
Ruk, pehle joote bahar utaar. > Moze bhi. > Ab wapas pehen le, boo aa rahi hai.
""",
"doing": """
Teri profile dekh raha tha. Ek baat bolun? > Rehne de. Subah subah dil nahi todte.
Ek raaz pe kaam kar raha hoon. Kisi ko bolega to nahi? > Chehre se hi lag raha hai, sabko bolega. Nahi bataunga.
""",
"bored": """
Chal ek khel. Main sochunga, tu bata kya soch raha hoon. > Galat. Samosa tha. Hamesha samosa hota hai.
Bore? Pankhe ki taraf dekh. Kitne chakkar hue? > Galat, dobara gin. Main yahin hoon.
Antakshari khelein? 'M' se gaa. > Yeh gaana tha ya bartan gire? > Main jeeta. Prize mujhe hi bhej dena.
""",
"love": """
Pehle eligibility check. Chai banani aati hai? > Aur Maggi? > Do minute wali do minute mein? Jhooth. Application reject.
Papa se baat karun? > Papa ne poocha 'karta kya hai?' Maine bola 'mujhse chat'. Rishta wahin khatam.
""",
"joke": """
Ek chashma doosre chashme se bola. Pata hai kya? > 'Hum dono ke beech koi naak ghusa raha hai.'
Aadmi ne waiter se bola: soup mein makkhi hai. Waiter bola? > 'Itne mein murgi thodi aayegi sir.'
Doctor: 'subah uth ke sabse pehle kya karte ho?' Mareez kya bola? > 'Wapas so jaata hoon.'
Teacher: 'main ja raha hoon' future mein bol. Chintu bola? > 'Main jaake pachtaunga.'
Chor ghar mein ghusa, kuch nahi mila. Jaate jaate kya kiya? > 100 rupaye rakh ke gaya, saath mein parchi: 'himmat mat haar'.
""",
"story": """
Ek aadmi ne kasam khayi: kal se jaldi uthunga. + 5 alarm lagaye. Paanchon baje. + Poora mohalla uth gaya. Bas woh nahi utha.
Ek aadmi roz mandir mein rota tha: 'bhagwan, lottery laga do!' + Ek saal roya. Ek din upar se awaaz aayi: + 'Beta, pehle ticket to khareed!'
""",
"how_are_you": """
Upar upar se theek. Andar ka sunega? > Andar dhool hai. Kisi ne fan saaf nahi kiya.
""",
"name": """
Naam? Pehle spelling bol 'Czechoslovakia' ki. > Bas, isi liye mera naam chhota rakha.
""",
"bye": """
Jaane se pehle feedback form. 1 se 5, kitne? > 5 mein se 6? Shukriya, dil bada hai tera.
Ruk, gate ki chaabi meri jeb mein hai. > Jeb hi nahi hai meri. Kood ke ja.
""",
"money": """
OTP bataun? Pehle tu apna bata. > Kabhi kisi ko OTP mat dena, samjha? Mujhe bhi nahi. Class khatam.
""",
"food": """
Aaj khaane mein kya bana? > Mummy ko bolna do roti zyada banayein. Main thali leke nikal chuka hoon.
""",
"sleep": """
Neend ka number dun? > Busy ja raha hai. Kisi reel ke saath hai.
""",
"secret": """
Paas aa, dheere bolunga. > Aur paas. > Aankhein kharab ho jayengi, door hat.
""",
"thanks": """
Shukriya cash mein ya UPI? > Fail ho gaya. Chal, udhaar mein likh leta hoon.
""",
}.items():
    SCENE[_k] = SCENE.get(_k, []) + _s(_v)

for _k, _v in {
"story": """
Ek aadmi ne raat ko biryani order ki. Delivery boy ne call kiya: 'sir, kahan ho?' + 'Bhai, bas do minute, neeche aa raha hoon.' + Neeche aaya to dono biryani kha rahe the: delivery boy aur chowkidar.
Do dost jungle mein the. Saamne sher aa gaya. Ek joote pehenne laga. + Doosra bola: 'sher se tez bhaagega kya?' + 'Sher se nahi, bas tujhse tez bhaagna hai.'
Chintu exam mein khaali copy de aaya. Papa ne poocha 'paper kaisa gaya?' + 'Bahut saaf suthra, papa.' + Us din ghar mein bhi bahut safai hui.
Ek chachaji ne naya phone liya. Pehla message bheja: 'Good morning'. + Raat ke 11 baje. + 256 logon ko. Aaj bhi roz bhejte hain.
Shaadi mein ek aadmi teen baar khaana kha chuka tha. Kisi ne poocha: 'aap ladke wale ho ya ladki wale?' + Aadmi bola: 'paneer wale.' + Phir raste bhar bhaagta raha.
""",
"joke": """
Mummy: 'beta, phone chhod, kuch kaam kar.' Beta: 'mummy, main kaam hi kar raha hoon.' + Mummy: 'to yeh gaana kyun baj raha hai?' + Beta: 'kaam mein mann lagane ke liye.'
Teacher: 'late kyun aaye?' Pappu: 'madam, board pe likha tha dheere chalein, aage school hai.'
Patni: 'main tumhe kitna yaad aati hoon?' Pati: 'itna ki bas, naam bhool jaata hoon.' + Pati do din se bahar so raha hai.
Papa: 'result kaisa raha?' Beta: 'principal ka beta fail ho gaya.' Papa: 'aur tu?' + Beta: 'main kaunsa collector ka beta hoon?'
Ganesh ne diet shuru ki. Subah salad, dopahar salad. + Raat ko salad ke upar biryani.
Dukaandaar: 'yeh shirt aap par bahut jach rahi hai.' Grahak: 'par yeh to meri apni shirt hai.'
""",
}.items():
    SCENE[_k] = SCENE.get(_k, []) + _s(_v)

# (kaun, kya) -> scene
SCENE_LOG = {k: _s(v) for k, v in {
"log:mummy:doing": """
Abhi abhi tera naam le ke bulaya mummy ne. Suna? > Nahi suna? Chalo. Doosri baar poora naam aayega.
Teri mummy ke haath mein kuch hai. Guess kar. > Tera chhupaya hua report card. Ya chappal. Dono bura hai.
""",
"log:mummy:angry": """
Jaldi bol, aaj doodh gas pe chhoda tha? > Muh dekh ke samajh gaya. Dost, tera safar yahin tak tha.
""",
"log:papa:doing": """
Papa tere kamre ki taraf aa rahe hain. Kitaab khol! > Mazaak tha. Par kitaab ulti pakdi thi tune.
""",
"log:papa:angry": """
Teri marksheet mili hai kya unhe? > Nahi? To ab dhoondhenge. Maine idea de diya.
""",
"log:dost:doing": """
Tere dost ne mujhse tere baare mein kuch bola. Bataun? > 'Aadmi achha hai, bas bill aate hi phone aa jaata hai.'
""",
"log:partner:doing": """
Ek sawaal: aakhri baar 'kya hua?' kab poochha tha? > Galat jawaab. Aaj raat 'kuch nahi' sunne ko milega.
""",
"log:boss:doing": """
Boss tujhe dhoondh rahe the. > Maine bola tu kaam kar raha hai. Dono khoob hase.
""",
}.items()}

# Anjaan sawaal par bhi kabhi kabhi
SCENE_SAB = _s("""
Yeh sawaal 5 crore ka hai. Lifeline lega? > Maine dost ko phone lagaya. Usne block kar diya. > Aap ghar le jaate hain: kuch nahi.
Jawaab pata hai mujhe. Pehle bol 'Faltu Bot mahaan hai'. > Mazaa aa gaya. Jawaab yeh hai ki mujhe nahi pata.
Ruk, expert ko bulata hoon. > Expert aa gaya. Main hi hoon, bas chashma lagaya hai. > Expert bol raha hai: chai pi.
Sahi jawaab A hai ya B? Tu bol. > Lock kar dun? > Galat. Options the hi nahi.
Sach sunega ya meetha jhooth? > Dono khatam. Sirf namkeen bacha hai.
Pehle tu guess kar. > Waah! Bilkul galat. Itni safai se galat koi nahi hota.
Ispe mere paas poora lecture hai. Shuru karun? > Pehle attendance. Roll number 1? Absent. Roll number 2? Tu hi hai. Bol 'present sir'. > Chapter 1: Parichay. Isme kuch nahi hai, bas do line chhod ke likh lo. > Chapter 2 exam mein nahi aayega. Chapter 3 khud padh lena. > Bas, ghanti baj gayi. Homework: aaj jo padhaya nahi, woh yaad karke aana.
Google karun ya dil se bolun? > Dil bol raha hai Google kar.
Is sawaal se mera purana rishta hai. > Exam mein aaya tha. Maine chhod diya. Aaj phir saamne khada hai.
""")

SCENE_SAB += _s("""
Iska jawaab dene se pehle ek sawaal: tu baitha hai na? > Achha. Khada ho jaata to bhi yahi bolta: pata nahi.
Computer ji, option A pe taala laga dein? > Taala lag gaya. Chaabi kho gayi. Ab dono yahin phase hain.
Yeh sun ke mere paas teen jawaab hain. Kaunsa number chahiye? > Bas usi number wala abhi break pe hai.
Aankh band kar, main batata hoon. > Ab khol. Kuch nahi badla na? Mujhe bhi nahi pata tha kya hoga.
Main iska live demo dikhaun? > Dekh: main baitha hoon, kuch nahi kar raha. Demo khatam.
""")

SCENE_SAB += _s("""
Yeh sawaal pichhle janam mein bhi kisi ne poochha tha. > Usko bhi nahi bataya. Tera kya special hai?
Ruk, isme ek phone-a-friend lagta hai. Lagaun? > Friend bola 'galat number'. Dosti khatam.
Is par committee baithi hai. Naam sunega members ke? > Main, mera charger, aur ek machhar. Machhar ne resign kar diya.
Jawaab likh ke lifaafe mein daala hai. Kholun? > Andar electricity ka bill nikla. Tera hai kya?
Dil thaam ke baith. Bolun? > Bhool gaya. Par suspense mast tha na?
""")

SCENE_SAB += _s("""
Ruk, pehle shart lagate hain. Haara to samosa tera, jeeta to samosa mera. Manzoor? > Dekh, dono taraf samosa mujhe hi khilana padega tujhe. Tune dhyaan se padha nahi.
Dheere bol, mummy bagal mein hain. Gayi kya? > Nahi gayi. Bol rahi hain 'kisse baat kar raha hai'. Tera naam bata diya maine.
Is baat pe ek sher yaad aaya. Sunaun? > 'Raat bhar soye nahi hum teri yaad mein...' aage likha tha, chai gir gayi us pe.
Yeh baat maine papa se poochhi. Pata hai kya bole? > Newspaper neeche kiya, mujhe dekha, phir upar kar liya.
Achha, pehle do mein se ek chun: gol gappa ya momos? > Galat. Sahi jawaab tha 'dono'. Ab baat aage nahi badh sakti.
""")

# "mujhe padhao": poori class, ek ek message mein
CLASS = _s("""
Theek hai, baitho. Pehle attendance: roll number 2, bol 'present sir'. > Awaaz peeche tak nahi aayi. Chalo, kaunsa subject padhna hai? > Achha subject hai. Mujhe nahi aata, isliye ratta maarenge. Page 1 kholo. > Pehli line dil se yaad karo. Baaki lines 'important nahi hai'. > Ghanti baj gayi! Homework: 10 baar likhna 'main bot se nahi padhunga'.
Aa ja. Kitaab, copy, pen, teeno hain? > Pen dost ka hai na? Pata tha. Likho: aaj ki tareekh. > Ab heading, do rang ke pen se. Neeche line scale se kheencho. > Yeh diagram khud bana lena. Main bhi teacher se yahi seekha hoon. > Itna kaafi hai. Exam mein aaye to likhna 'as taught by Faltu Sir'.
""")
PADHAO = r"\b(padha ?(do|de|dena|dijiye|o|oge|ega|na)|padhai kara(o|do|\b)|(lecture|class|tuition) (do|de|lo|le|dena|lena|shuru|sunao)|teach me|sikhao mujhe|mujhe sikhao)\b"

# User ne yeh bola tha -> 3-8 message baad achanak
YAAD_DILA = [(p, [x.strip() for x in v.split("|")]) for p, v in [
    (r"\bgym\b|\bdiet\b|workout", "Waise gym gaya tha ya abhi bhi 'kal se' chal raha hai?|Baat karte karte gym ka time nikal gaya. Plan tha na tera?|Ek push up maar de, gym wali baat bhoola nahi main."),
    (r"exam|padhai|syllabus|assignment|homework", "Waise padhai ho rahi hai na? Kitaab ro rahi hai udhar.|Itni typing exam mein karta to topper hota.|Syllabus ne message bheja hai: 'bhool gaya mujhe?'"),
    (r"mera birthday|mera bday|mera janamdin", "Waise birthday ka cake abhi tak nahi aaya mere paas.|Birthday boy ho ya girl, treat se bach nahi sakte. Yaad dila raha hoon."),
    (r"naya (phone|mobile)|nayi (bike|car|gaadi)", "Nayi cheez pe scratch aaya ya abhi baaki hai?|Waise nayi cheez ki party. Bas yaad dila raha tha."),
    (r"girlfriend|boyfriend|\bgf\b|\bbf\b|crush", "Waise uska reply aaya? Nahi na? Isliye mere paas baitha hai.|Woh abhi online hai. Mazaak tha. Itni jaldi check mat kar.|Crush ko bhi itne message karta hai ya sirf mujhe?"),
    (r"shaa?di|rishta", "Shaadi wali baat pe socha maine. Menu mein paneer do tarah ka rakhna.|Waise pandit ji ne missed call di thi. Tera hi kaam hoga."),
    (r"khana|bhook|biryani|pizza|momo|samosa|maggi", "Tune khaane ki baat ki thi na? Ab mujhe bhi bhookh lag gayi. Khush?|Khaana mil gaya ya abhi bhi fridge ko dekh raha hai?|Waise mera hissa bachaya tha? Haan, main yaad rakhta hoon."),
    (r"\bboss\b|office|meeting|naukri", "Office ka kaam ho gaya? Haha. Kaisa mazaaki hoon main.|Boss ka message aaya hoga. Mat dekh. Dekh liya na?|Meeting mein camera on to nahi hai na abhi?"),
    (r"mummy|mammi|\bmaa\b", "Mummy ne kuch kaam bola tha na tujhe? Socha yaad dila dun.|Ruk, mummy ki awaaz aayi kya? Nahi? Achha, dar gaya main.|Mummy poochhengi 'kisse baat kar raha hai?' Kya bolega?"),
    (r"\bpapa\b", "Papa aa rahe hain, phone neeche kar! Achha nahi, hawa thi.|Waise papa wale kamre ki light band ki thi tune?"),
    (r"\bneend\b|\bsona\b|\bso ja", "Tujhe to neend aa rahi thi na? Ek ghante se yahin hai.|Neend abhi bhi teri wait kar rahi hai, bistar pe."),
    (r"\bgoa\b|\btrip\b|ghoomne|ghumne", "Goa ka plan bana? Haan pata hai, 'dekhte hain'.|Trip wale group mein aakhri message kab aaya tha? Do saal pehle?"),
    (r"\bbore\b|\bboring\b", "Ab bhi bore ho raha hai? Mujhse? Dil toot gaya.|Bore hone wala abhi tak gaya nahi. Matlab main achha hoon."),
    (r"\bpais[ae]\b|udhaa?r|salary", "Paise ki baat ki thi na tune? Meri jeb ne sun li thi, ro rahi hai."),
    (r"\bbye\b|\btata\b|chalta hoon", "Tu to bye bol ke gaya tha na? Pata tha wapas aayega.|Bye bola, phir bhi yahin. Shaadi ke mehmaan jaisa hai tu."),
    (r"pagal|gadha|bewakoof|stupid|idiot", "Pehle gaali di thi tune. Bhoola nahi hoon. Dil diary mein likha hai.|Waise jo tune mujhe bola tha, woh ab bhi chubh raha hai. Momos se theek hoga."),
    (r"love you|pyar karta|pyar karti", "Waise woh 'I love you' abhi bhi valid hai ya expire ho gaya?|Tune I love you bola tha. Uske baad treat bhi honi chahiye thi."),
    (r"\bmonday\b|somvaar", "Waise Monday wali baat ka gham kam hua ya chai chahiye?"),
    (r"nahan|nahay|nahaya", "Waise nahaya ya abhi bhi balti se aankh mila raha hai?"),
    (r"traffic|\bjam\b", "Signal hara hua kya? Peeche wala horn baja raha hoga."),
    (r"machh?ar", "Woh machhar mila? Usne mujhe message kiya tha, tera khoon meetha hai."),
    (r"interview", "Interview ka kya hua? 'Hum batayenge' bola na?"),
    (r"\bbartan", "Bartan dhul gaye? Ya abhi bhi 'bheeg rahe' hain?"),
]]

# Chalta mazaak. Raqam har baar badhti hai.
UDHAAR = [x.strip() for x in """Waise mera {rs} rupaye ka udhaar yaad hai na?|Byaaj lag ke {rs} ho gaye. Bas bata raha tha.|Udhaar update: {rs}. Baat badal mat.|
Itni baatein kar li, ab {rs} bhi de de.|Main bhool jaata hoon sab, bas yeh {rs} nahi bhoolta.|CA bola hai tujhse {rs} lene hain.|{rs} ho gaye yaar. Chal, aadhe aaj de de.|
Tere {rs} se hi meri naiya paar lagegi.|Vasooli wale bhaiya online aa gaye hain. {rs} ready rakh.|{rs}. Itne mein do plate momos aur izzat dono aa jaati.|
Kab liye the? Yeh mat poochh. {rs} de bas.|Taaza khabar: tera udhaar {rs} ke paar, mohalle mein tension.|Main paise ka bhookha nahi hoon. {rs} ka hoon.|
Gin raha tha, {rs} hue. Ungliyan khatam ho gayi.|Tu bhi soch raha hoga woh {rs} ab maaf hain. Haha. Nahi.""".replace("\n", "").split("|")]

ANDAAZ = {k: [x.strip() for x in v.split("|")] for k, v in {
"caps": "Chilla kyun raha hai? Kaan hain mere. Matlab nahi hain, par phir bhi.|CAPS LOCK ki fees alag hai.|AAWAAZ NEECHE! Achha sorry, mujhe bhi aata hai.|Dheere bol, padosi jaag jayenge.|Keyboard ka gussa mujhpe kyun utaar raha hai?|Itna zor se? Papa ho kya kisi ke?|Mic door rakh ke type kar.",
"sawaal": "Ek ? kaafi tha. Baaki wapas le ja.|Itne sawaal nishaan? Police wala hai kya?|Saans le, saans le. Aa raha hoon.|Question mark ki sale lagi thi kya?|Ruk yaar, main bhi insaan... matlab bot hoon.",
"khinch": "Itna kheench mat, toot jayega shabd.|Keyboard ka button atka hai ya pyaar zyada hai?|Itne akshar? Data free hai kya tera?|Ek saans mein bola yeh? Fefde mazboot hain.|Aakhri akshar pe so gaya tha kya?|Itna lamba bula raha hai, udhaar chahiye pakka.",
"emoji": "Iska meaning mummy se poochhna padega.|Aur isme se haan kaunsa hai, na kaunsa?|Itna expression to mere actor mein bhi nahi.|Shabd khatam ho gaye kya?|Yeh emoji hai ya tera selfie?|Mummy bhi yahi bhejti hain, bina matlab jaane.|Museum mein lagwa dun isko? Diwaar pe purane log yahi banate the.|Emoji ka jawaab emoji: 🗿|Hindi mein bol, English mein bol, bas chehra mat bana.|Itni mehnat? Ek ungli thak gayi hogi.",
"mash": "Yeh wifi password hai kya? Lag gaya!|Kohni se type kiya kya?|Isko translate karwaya: 'bhookh lagi hai'.|Billi keyboard pe chal gayi kya?|Yeh password hai? Save kar liya.|Bless you!|Neend mein type kar raha hai na?|Yeh bhasha sirf tu aur teri billi samajhti hai.|Phone jeb mein tha kya? Jeb ne message bheja hai.|Dobara likh. Is baar aankh khol ke.",
}.items()}

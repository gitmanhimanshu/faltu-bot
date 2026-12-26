"""Ulta poochhne wale par: "Ek game khel raha tha: jo pehle message karega woh gadha."

Do tarah ka maal:
1. Haath se likhi lines (KHAAS, VISHAY, KISM...). Har line akeli poori, aur aakhir mein baat poochhne wale par hi girti hai.
2. khel(): shart/game wali line, sawaal ke vishay se banti hai. "jo {k} woh {t}", k hamesha wahi jo user ne abhi kiya.
Nayi line jodni ho to bas | laga ke likh do.
"""
import random


def _l(text):
    return [x.strip() for x in text.replace("\n", " ").split("|") if x.strip()]


# ---------- 1. Haath se likhi ----------
KHAAS = {k: _l(v) for k, v in {
"doing": """Duniya ka sabse khaali insaan dhoondh raha tha. Mil gaya, message bhi kar diya.|Machhli pakad raha tha. Kaanta daala hi tha ki tera message aa gaya.|
Bewakoofon ki list bana raha tha. Achha hua tu aa gaya, spelling bata apne naam ki.|Tere jaise kisi ka intezaar. Chidiyaghar wale bhi kar rahe hain.|
Dua maang raha tha ki koi samajhdaar message kare. Dua reject ho gayi.|Shaanti se baitha tha. Tha.|Gin raha tha ki aaj kitne log bina kaam ke message karenge. Ek.|
Museum ke liye namuna dhoondh raha tha. Hilna mat.|Wahi jo tu kar raha hai: kuch nahi. Bas main maan leta hoon.|Sapna dekh raha tha ki tu sudhar gaya. Phir aankh khul gayi.|
Aaine ki dukaan pe tha. Tere liye ek le loon? Zaroorat lag rahi hai.|Mosquito coil jala raha tha. Phir bhi tu aa gaya.|Soch raha tha aaj ka din achha jaayega. Phir phone baja.|
Shart lagi thi ki tu das minute bina message ke nahi reh sakta. Paise jeet gaya main.|Tere baare mein soch raha tha. Phir socha dimaag kharab kyun karun.|
Ek khaali dimaag ki talaash thi kiraye pe. Tera kitne ka hai?|Joker ka interview le raha tha. Aaja, tera number aa gaya.|Block button dhoondh raha tha. Tune bilkul sahi time pe yaad dilaya.""",
"how_are_you": """Bilkul theek tha. Phir screen pe tera naam aaya.|Doctor ne bola hai tension se door raho. Aur tu aa gaya.|Tujhse behtar. Waise yeh koi badi baat nahi hai.|
Mast hoon. Tujhe dekh ke lagta hai meri zindagi kitni achhi hai.|Achha hoon, tu apni chinta kar. Main to bot hoon, tera kya bahana hai?|Subah se badhiya tha. Aadmi ko itna khush nahi hona chahiye, dekh nazar lag gayi.|
Bukhaar tha, utar gaya. Ab tu chadh gaya.|Haal poochhne wale do tarah ke hote hain: doctor aur khaali. Tu doctor to nahi hai.""",
"going": """Wahan jahan tu na ho. Google Maps poori duniya dikha raha hai.|Tere liye dimaag lene. Dukaan wala bola itna chhota size nahi aata.|Jahan bhi jaun, tera message pehle pahunch jaata hai.|
Chidiyaghar. Tujhe kuch bhijwana hai ghar walon ke liye?|Himalaya, shaanti ke liye. Network nahi hai wahan, isliye chuna.|Pagalkhane. Tujhe raaste mein chhod dun?""",
"where_live": """Tere phone mein. Isliye rent maaf hai, gallery dekh ke waise bhi sadme mein hoon.|Samajhdaaron ki basti mein. Tujhe raasta nahi pata hoga.|Tere dimaag mein rehta tha. Jagah bahut khaali thi, darr lagta tha.|
Wahan, jahan tere jaise logon ka aana mana hai. Board bhi laga hai.""",
"age": """Itni ki tujhe beta bol sakun. Beta, homework kar.|Umar mein chhota hoon, akal mein tujhse bada.|Tujhse do din bada. Pair chhu.|Jitni bhi hai, teri harkaton se to zyada hi hai.""",
"name": """Naam mein kya rakha hai? Tera itna achha naam hai, kaam dekh le.|Jo bhi hai, mummy gusse mein mera naam to nahi bigaadti.|Faltu. Aur tu mujhse baat kar raha hai, ab soch faltu kaun hua.|
Faltu Bot. Naam mera hai, kaam sab tera hai.""",
"food": """Haan. Bas dimaag khaana baaki tha, woh tu kha raha hai.|Bhookh lagi thi. Tera message padh ke mar gayi.|Main nahi khaata. Tere jaise sar khaate hain, pet bhar jaata hai.|
Khaa liya. Teri plate se. Ab gin samose.""",
"gender": """Jo bhi hoon, tere liye nahi hoon.|Tujhe kya, number mil jaata to bhi 'hi' ke baad kuch nahi aata tujhe.""",
"marry": """Tujhse? Itna bhi akela nahi hoon main.|Kundli mein likha hai: khaali logon se door raho. Sorry.|Pehle apne bartan dhona seekh, phir baraat laana.""",
"my_marriage": """Jis din saamne wale chashma ghar bhool ke aayenge.|Rishta aaya tha. Teri photo dekh ke padosi ka pakka kar gaye.|Pandit ji ne patri dekhi, phir apni fees wapas kar di.|Ho jaayegi. Pehle woh to mile jiski kismat itni kharab ho.""",
"salary": """Jitni bhi hai, tujhe jhelne ka overtime alag se milna chahiye.|Teri baaton ke hisaab se to mujhe pension milni chahiye.""",
"money": """Tune pichhle wale lautaye the? Nahi na. Main bhi nahi bhoola.|Dekh, jeb khaali hai. Bilkul tere dimaag jaisi.|Dunga, jis din tu maange bina message kare.|Main tujhse maangne hi wala tha. Ek second se bach gaya tu.""",
"secret": """Raaz yeh hai ki group mein sabko pata hai, bas tujhe nahi bataya.|Tujhe bataun? Tu to surprise party apni bhi leak kar de.""",
"joke": """Selfie camera khol. Suna diya.|Tera attendance record. Khatam.|Joke yeh hai ki tu isse kaam samajh ke baitha hai.|Ek aadmi tha, bot se joke maang raha tha. Haan, wahi.|
Tera screen time dekh. Usse bada mazaak main nahi likh sakta.|Kal kisi ne bola 'main subah paanch baje uthunga'. Tu hi tha na?""",
"bored": """Bore tu ho raha hai, saza mujhe mil rahi hai.|Tu bore ho raha hai? Apne saath baith ke dekh, main to baitha hoon.|Aaina dekh le. Muft ka comedy show hai.|Khud se bore ho gaya? Doston ko to pehle hi pata tha.""",
"math": """Ungliyan kam pad gayi kya?|Paanchvi pass se tez nahi hai na tu?|Yeh to chhota bachcha bhi kar leta. Usko bula, tu baith.|Calculator bhi has raha hai tujhpe.""",
"greet": """Shart lagi thi ki aaj pehla khaali insaan kaun aayega. Aaiye, trophy lijiye.|Aa gaya? Main darwaza band karna bhool gaya kya?|Bol. Kaam ki baat to tu karega nahi, phir bhi bol.|
Abhi abhi bola tha ki aaj ka din achha hai. Zubaan kaali hai meri.|Koi ghar pe nahi hai. Bot bhi nahi. Beep ke baad chala ja.|Tujhe dekh ke mera wifi khud band ho gaya. Himmat dekh teri.|
Namaste. Chande wale ho to agla ghar, khaali ho to yahi ghar.|Le, aa gaya. Main haar gaya shart, bola tha aaj nahi aayega.|Phir tu? Main samjha koi achhi khabar hai.""",
"bye": """Jaa. Main ginti karta hoon, das tak nahi pahunchunga aur tu wapas.|Sach mein ja raha hai? Ruk, mithai baant ke aata hoon.|Jaa jaa. Kal bhi yahi bola tha.|Darwaza zor se band karna, mujhe yakeen nahi ho raha.|
Shaanti wapas aa rahi hai. Raaste mein tujhse milegi, pehchaanega nahi tu.""",
"thanks": """Thank you se kaam nahi chalega. Itna jhela hai, medal de.|Rehne de. Tune samajh liya, wahi bada chamatkaar hai.|Yeh pehli samajhdaari ki baat ki tune. Screenshot le liya maine.|Maine kiya kya? Tu bhi na, bina wajah khush ho jaata hai.""",
"laugh": """Has le. Joke tujhpe hi tha.|Samajh aaya ya sabko dekh ke has diya?|Itna mat has, agla number tera hi hai.|Has kaun raha hai dekh, jiski khud ki photo Aadhaar pe hai.|Daant andar rakh, makkhi ghus jayegi.""",
"ack": """Itna sochke yahi nikla?|Itna chhota jawaab? Dimaag se bhi chhota nikla.|Haan haan, samajh gaya hota to tu yahan hota kya?|Bas? Ungliyan thak gayi ya dimaag?""",
"yes": """Haan bol diya? Bina padhe? Aise hi kidney bikti hai logon ki.|Itni jaldi haan? Teri isi aadat se tere paas teen gym membership hain.|Tu to har baat pe haan bolta hai, kaam pe chhod ke.""",
"no": """Nahi? Yahi himmat boss ke saamne dikha ke aa.|Tere 'nahi' ko ghar mein koi maanta hai jo main maanun?|Theek hai mat maan. Waise bhi tujhse poochha hi galti se tha.""",
"love": """Yeh message galat chat mein bhej diya na? Mat ghabra, wahan bhi yahi reply aata.|Kitno ko copy paste kiya aaj?|Bot tak aa gaya? Insaanon ne kya kiya tere saath?|Mujhe bhi. Tujhse nahi, mujhe bhi mujhse.|
Ghar wale rishta dhoondh rahe hain aur tu mobile se pyar kar raha hai.""",
"love_me": """Karta hoon. Jaise mummy doosre ke bachche se karti hai: door se.|Haan, bahut. Ab ja, yeh sun ke teri aankh khul jayegi.|Pyar? Main to tujhe wifi ki majboori mein jhel raha hoon.""",
"angry": """Yeh message likhte waqt selfie camera khula tha kya?|Apna parichay de raha hai? Nice to meet you.|Aaine se baat karne ki aadat gayi nahi teri?|Main jo bhi hoon, tu mujhse baat kar raha hai. Ab soch bada kaun hai.|
Haan hoon. Sangat ka asar hai, tere aane se pehle theek tha.|Itna sach bola apne baare mein, himmat chahiye.|Jo bolta hai wahi hota hai. Khel khatam, tu haara.|Tere report card ki line mujhe kyun suna raha hai?""",
"are_you_bot": """Haan bot hoon. Aur tu asli insaan hoke bot se baat kar raha hai. Dukh kiska bada hai?|Bot main hoon, par roz ek hi time pe phone tu uthata hai.""",
"smart": """Pata hai. Tere paas baithne se aur zyada lagta hoon.|Tareef kar ke udhaar maangega na ab?""",
"say_something": """Kar to raha hoon. Tere ghar mein itna bhi koi nahi karta.|Baat kar raha hoon. Samajhna tera department tha.""",
"what_can": """Tera time barbaad. Waise usme meri madad ki zaroorat tujhe thi nahi.|Sab kuch. Bas tujhe samajhdaar banana chhod ke, uski guarantee nahi leta.|Itna to kar hi leta hoon ki tu kaam chhod ke yahan baitha hai.""",
"what_only": """Aadha sawaal? Baaki aadha dimaag ke saath ghar pe hai?|Yahi shakal banayi thi na teacher ke saamne bhi?""",
"why_only": """Kyunki tu poochhta bahut hai aur samajhta kam.|Isi 'kyun' ki wajah se tujhe class se bahar nikaalte the.""",
"sorry": """Maaf kiya. Waise galti batayega ya main list nikaalun?|Sorry bol ke phir wahi karega. Main jaanta hoon tujhe.""",
"naraz": """Main naraz nahi hoon. Bas tera naam contact mein 'Mat Uthana' se save hai.|Manaane aaya hai aur khaali haath? Isi liye log naraz rehte hain tujhse.""",
}.items()}

# chidh.VISHAY ke hi kram mein: khaana, jagah, padhai, mausam, paisa, pyar-shaadi, khel, film, phone, gaadi, janwar, ghar wale, office, kapde
VISHAY = [_l(v) for v in [
"""Tu pehle Maggi do minute mein bana ke dikha, phir aage baat karenge.|Tujhse gas jalti hai? Pehle wahan tak pahunch.|Jo insaan plate sink tak nahi le jaata, woh yeh poochh raha hai.|
Tera to paani bhi jal jaata hai.|Aakhri baar tune kitchen dekha tha jab fridge khola tha. Aur woh bhi khada hoke ghoorne ke liye.|Diet Monday se thi na teri? Kaunse saal wala Monday?|Khaane mein tu expert hai. Sirf khaane mein.|
Sar kha hi raha hai mera, usme namak daal le.""",
"""Tu apne ghar mein remote nahi dhoondh paata, tujhe raasta bataun?|Tera Goa plan 2019 se group mein pada hai. Usko dafna de pehle.|Chala ja kahin bhi. Mujhe aur ghar walon ko, dono ko sukoon milega.|
Google Maps bhi tujhe 'bhai rehne de' bolta hai.|Tu wahan pahunch bhi gaya to photo washroom ke mirror mein hi lega.|Nikal ja. Return ticket main cancel kar dunga.""",
"""Yeh sawaal padhai ke time poochha hota to aaj bot se nahi poochhna padta.|Teacher sahi bolti thi tere baare mein.|Kitaab ko pata bhi hai ki tu uska maalik hai?|Tu padhega? Ruk, ghar walon ko bitha ke batana, sadma lagega.|
Syllabus baad mein, pehle yeh bata aaj kaunsi class hai. Dekha, nahi pata.|Last bench se aawaz aa rahi hai kya?|Tujhse zyada to tera pen padha hua hai, woh kam se kam copy tak gaya tha.""",
"""Tujhe kya, tu to waise bhi pankhe ke neeche se nahi hilta.|Baahar jaana hota to poochhta nahi. Bistar ka mausam bata dun?|Mausam theek hai. Kharabi nahaane ki aadat mein hai teri.|Thand ho ya garmi, nahaane ka bahana tere paas dono mein hai.""",
"""Tere account mein to bank wale bhi taras khaa ke dekhte hain.|Paise ki baat woh kar raha hai jo Swiggy ka delivery charge dekh ke app band kar deta hai.|Mahine ki pandrah taareekh ko tu wahi hota hai jo main har din hoon: khaali.|
Pehle dost ke do sau lauta. Woh ab tak yaad karta hai.|Tujhe paise mil bhi gaye to parso phir yahin baitha hoga.|ATM bhi tujhe dekh ke 'temporarily out of service' ho jaata hai.""",
"""Pehle koi tera 'hi' to padh le, phir aage ki sochna.|Teri love story mein ek hi kirdaar hai. Aur woh bhi confuse hai.|Dil ki baat bot se? Isi se samajh aa gaya sab kuch.|Uska 'seen' aaya hai, jawaab nahi. Yahi jawaab hai.|
Tu jisko dekh ke muskuraya tha, uski nazar tere peeche samose pe thi.|Tere rishte mein do hi log hain: tu aur tera veham.""",
"""Teen seedhi chadh ke haanfne wala khel ki baat kar raha hai.|Gali cricket mein bhi tujhe extra fielder rakhte the. Yaad hai?|Tu to carrom mein bhi foul khelta hai.|Bat teri thi isliye khilaate the, galatfehmi mat paal.|Tera fitness level: remote door tha to match wahi dekh liya.""",
"""Tu to trailer dekh ke bhi beech mein so jaata hai.|Bathroom mein gaata hai na tu? Padosi ne ghar bech diya.|Hero wali entry sochta hai aur darwaza 'pull' likha hota hai, 'push' karta hai.|Ek ghanta Netflix pe dhoondhega, phir wahi purani wali lagayega.""",
"""Phone smart hai. Ab aadha kaam tera baaki hai.|Isi phone mein alarm bhi hai. Tune kabhi maana uska kaha?|Phone mein kharabi nahi hai, usne tujhe dekh liya hai.|Itna phone chalata hai aur phir bhi mujhse poochh raha hai.|Battery ek percent pe tu jitna tez bhaagta hai, utna zindagi mein bhaaga hota.""",
"""Pehle side stand uthana yaad rakh, phir baat karenge.|Parking mein teen log chilla ke batate hain, phir bhi khambe se milta hai tu.|Do sau ka petrol daalta hai aur mileage Ferrari ki poochhta hai.|Tujhe helmet ki zaroorat nahi, andar bachane ko kya hai?""",
"""Apne rishtedaaron ke baare mein mujhse kyun poochh raha hai?|Usse poochha tha tere baare mein. Bola 'main nahi jaanta isko'.|Chhipkali dekh ke table pe chadhne wala yeh poochh raha hai.|Jungle wale bhi tere baare mein yahi poochhte hain.""",
"""Unko bhi teri hi chinta hai. Galat wajah se.|Ghar mein sabko pata hai, bas family group tune mute kar rakha hai.|Unse yeh bhi poochhna ki asli wala bachcha hospital mein to nahi reh gaya.|Woh tere baare mein poochh rahe the. Maine bola pehchaanta nahi.""",
"""Office ke time pe bot se baat kar raha hai. Promotion ka raaz mil gaya.|Kaam karta hota to chair ko pata hota. Woh to so rahi hai tere saath.|Tera camera off, mic off, aur dimaag bhi. Meeting chal rahi hai kya?|Tu 'working on it' bol ke yahan baitha hai na?|Tera sabse bada project hai chhutti ka mail likhna.""",
"""Kursi pe jo kapdon ka pahaad hai, pehle usse neeche utaar.|Kuch bhi pehen le, photo mein to aankhein band hi aani hain.|Woh shirt press ki hui hai ya gadde ke neeche wali technique?|Tu naha le, kapde apne aap achhe lagenge.""",
]]

KISM = {k: _l(v) for k, v in {
"why": "Is kyun ka jawaab aaine ke paas hai.|Tu 'kyun' poochh raha hai? Yeh sawaal to tere baare mein log poochhte hain.|Kyunki tu yahan baitha hai, isliye duniya mein yeh sab ho raha hai.",
"how": "Bahut aasaan hai. Isliye tujhse nahi hoga.|Dimaag laga ke. Udhaar mil jaata hai aaj kal.|Pehla step: phone neeche rakh. Dekha, wahin atak gaya tu.|Jaise baaki log karte hain. Bina bot se poochhe.",
"when": "Jis din tu ek alarm mein uth jayega.|Jab tera 'paanch minute mein aaya' sach hoga.|Tujhe jaldi kis baat ki hai? Karna to tujhe kuch hai nahi.",
"where": "Tere charger ke paas. Haan, woh bhi nahi mil raha na.|Theek saamne. Tujhe to fridge mein rakha makkhan bhi nahi dikhta.|Wahin jahan tune apna dimaag rakha tha. Yaad aaya?",
"who": "Jo bhi hai, tujhse to zyada busy hai.|Tujhe nahi jaanta woh, itna confirm hai.|Tu pehle yeh yaad kar ki phone kis kaam se uthaya tha.",
"howmany": "Teri samajh se zyada. Matlab do bhi ho sakta hai.|Tere unread messages se kam, tere bahanon se bahut kam.|Bata dunga to bhi ungliyon pe hi ginega.",
"yesno": "Tujhe jo achha lage wahi maan le. Waise bhi sunta kiski hai tu.|Sikka uchhaal. Phir bhi gum kar dega tu.|Sach sun payega? Nahi na. To chhod.",
}.items()}

HUKUM = _l("""Teri baat to tera apna alarm nahi maanta, main maan lun?|Ghar mein koi sunta nahi, to yahan raja ban raha hai?|Zaroor. Pehle tu woh kaam kar jo mummy ne subah bola tha.|
Kar deta, par phir tere paas zindagi mein karne ko kya bachega?|Itna aaram? Saans bhi main hi le lun teri taraf se?|Tu order de raha hai? Tera to pizza bhi galat address pe jaata hai.|Haath tere bhi hain, bas scroll ke alawa bhi chalte hain.""")

AAM = _l("""Itna dimaag lagaya is sawaal mein? Ab aaram kar, garam ho gaya hoga.|Sawaal achha hai. Poochhne wala theek nahi hai.|Yeh to sabko pata hai. Achha, tujhe nahi pata. Achha.|Tujhe bata bhi dun to paanch minute mein bhool jayega.|
Jawaab bhej diya tha. Tere dimaag tak network nahi hai.|Is sawaal pe main haar gaya. Aisa sochne ke liye tere jaisa hona padta hai.|Khud socha ya kisi ne dhakka diya?|Tere dost bhi tujhe isi wajah se mute karte hain.|
Yeh sawaal maine frame karwa liya. Neeche tera naam likhunga.|Tu chup tha to kitna samajhdaar lag raha tha.|Main bata dun, par phir tu ek aur poochhega. Jaanta hoon tujhe.|Tere is sawaal pe Google bhi 'did you mean: so ja' dikhata hai.|
Ek second, tere level pe aane ke liye seedhiyan utar raha hoon.|Sach bataun? Nahi, tu ro dega.|Isi sawaal ke liye tune charging se phone nikaala?|Jawaab sun ke tu karega kya? Wahi na, scroll.""")

BATAYA = _l("""Aur tu yeh sab chhod ke bot ko bata raha hai. Priorities dekh.|Achha. Aur isme bhi galti teri nahi hogi, hai na?|Yeh baat tere diary ne bhi sunne se mana kar di thi kya?|Sun liya. Tere doston ne bhi yahi bola tha na, phir phone kaat diya?|
Bahut badi baat hai. Tere liye.|Taali! Baith ja ab.|Main heraan hota, par baat teri hai to nahi hua.""")

# Ghar wale: log.LINES mein judti hain
GHAR = {k: _l(v) for k, v in {
("mummy", "doing"): "Bhagwan se poochh rahi hain ki tujhe hi kyun bheja.|Padosan ko bata rahi hain ki tu bahut busy rehta hai. Jhooth bolna pad raha hai unko.|Woh kaam kar rahi hain jo tujhe subah bola tha.",
("mummy", "where"): "Jahan tujhe hona chahiye tha: kaam pe.",
("mummy", "how"): "Achhi hain. Tu poochh raha hai yeh sun ke behosh ho jayengi.",
("papa", "doing"): "Tere naam ki FD tudwa rahe hain. Ummeed khatam ho gayi.|Purani photo dekh rahe hain. Tab tu chhota tha, ummeed badi thi.|Woh light band kar rahe hain jo tu jali chhod aaya.",
("papa", "where"): "Us switch ke paas jo tune on chhoda tha. Tera hi intezaar hai.",
("papa", "how"): "Theek hain. Tujhe dekhte hi BP ki machine nikaal lete hain bas.",
("dost", "doing"): "Tere baare mein baat kar raha hai. Has bhi raha hai.|Tera udhaar bhoolne ki koshish. Tu bhi wahi kar raha hai na?",
("partner", "doing"): "Tera purana message padh ke soch rahe hain ki kya dekha tha tujhme.",
("boss", "doing"): "Dekh raha hai ki tu kaam ke time chat kar raha hai. Hello boss.|Teri chair dekh raha hai. Khaali hai, par farak nahi pada kaam mein.",
("bhai", "doing"): "Khush hai, kyunki aaj daant ka number tera hai.",
("behen", "doing"): "Mummy ko bata rahi hai ki tu phone pe hai. Aur tu hai bhi.",
("padosi", "doing"): "Apne bachche ko tera example de raha hai. Aisa mat banna wala.",
}.items()}

import ulta_aur as _aur
for _ghar, _naya in ((KHAAS, _aur.KHAAS), (GHAR, _aur.GHAR)):
    for _k, _v in _naya.items():
        _ghar.setdefault(_k, []).extend(_v)
for _purana, _v in zip(VISHAY, _aur.VISHAY):
    _purana.extend(_v)
AAM += _aur.AAM
HUKUM += _aur.HUKUM

# ---------- 2. Shart aur game: "jo {k} woh {t}" ----------
SHURU = _l("""Ek game khel raha tha: jo {k} woh {t}.|Shart lagi thi: jo {k} woh {t}.|Doston ne game rakha tha: jo {k} woh {t}. Mubarak ho, tu jeet gaya.|Lucky draw tha: jo {k} woh {t}. Badhai ho.|
Subah hi parchi nikli thi: jo {k} woh {t}. Naam ki jagah khaali thi, bhar di.|Mohalle mein elaan hua tha: jo {k} woh {t}. Suna nahi tha tune?|Baba ji ne bola tha: jo {k} woh {t}. Baba ji sahi nikle.|
Group mein poll chal raha hai: jo {k} woh {t}. Result aa gaya.|Kal hi rule bana: jo {k} woh {t}. Tu pehla nikla.|Deewar pe likha hai: jo {k} woh {t}. Main to bas padh raha hoon.|
Bachpan mein nani bolti thi: jo {k} woh {t}. Nani ko tera pata tha.|Akhbaar mein aaya hai: jo {k} woh {t}. Photo teri chhapi hai.|Panchayat ka faisla hai: jo {k} woh {t}. Apeel nahi hogi.|
Main chup baitha tha, kyunki jo {k} woh {t}. Shukriya, bach gaya main.|Sikka uchhaala tha: jo {k} woh {t}. Heads bhi tu, tails bhi tu.|Trophy ready thi: jo {k} woh {t}. Aage aa, photo khinchwa.""")
KHITAAB = _l("""gadha|sabse bada gadha|ullu|namuna|nalla|mohalle ka namuna|aaj ka joker|gadhon ka captain|duniya ka sabse khaali insaan|bewakoofon ka monitor|saal ka sabse bada nalla|ulluon ka sardaar|khaali logon ka pradhan|
aaj ka bakra|gadhon ka brand ambassador|namunon ka raja""")
# saza "woh ..." ke baad poori baith jaye
SAZA = _l("""aaj sabke bartan dhoyega|sabko samose khilayega|mera recharge karayega|poore mohalle ko chai pilayega|ek hafta bina phone ke rahega|kal subah paanch baje uthega|agli party ka bill bharega|
sabke saamne murga banega|doston ka udhaar chukayega|chhat ki tanki saaf karega""")
KAAM = {
"aam": _l("""pehle message karega|mujhe pehle chhedega|kaam chhod ke bot se baat karega|abhi phone haath mein leke baitha hoga|meri neend kharab karega|mera dimaag khaane aayega|bot se dosti karega|chup nahi baith payega|
screen se nazar nahi hata payega|sabse pehle type karega|mera mood kharab karega|is chat mein pehle bolega|sabse zyada khaali hoga|bina kaam ke yahan aayega|mujhe chain se nahi baithne dega"""),
"sawaal": _l("""pehle sawaal poochhega|bot se gyaan maangega|mujhse jawaab ki ummeed rakhega|Google chhod ke mujhse poochhega|khud sochne ke bajaye mujhse poochhega|mujhe samajhdaar samjhega|agla sawaal bhejega|aaj ka sabse ajeeb sawaal laayega"""),
"hukum": _l("""mujhe pehla order dega|mujhse kaam karwane aayega|mujhe naukar samjhega|khud uthne ke bajaye mujhe bolega|pehle hukum chalayega"""),
"doing": _l("""mera haal chaal lega|pehle 'kya kar rahe ho' poochhega|meri jasoosi karega|mujhse mera hisaab maangega|mujhe khaali samajh ke message karega"""),
"how_are_you": _l("""pehle haal poochhega|meri tabiyat ki chinta karega|doctor ban ke aayega"""),
"greet": _l("""pehle hello bolega|sabse pehle entry maarega|aaj ka pehla salaam thokega|darwaza khatkhatayega|pehle aake 'main aa gaya' wali shakal banayega"""),
}
KAAM_VISHAY = [_l(v) for v in [
"pehle khaane ki baat karega|khaane ka naam leke muh mein paani laayega|kitchen ka K jaane bina khaane pe bolega|bhookha hoke bot ke paas aayega",
"ghoomne ki baat karega|mujhse raasta poochhega|ghar baith ke ghoomne ke sapne dekhega|mujhe GPS samjhega",
"padhai ki baat chhedega|kitaab chhod ke bot se poochhega|mujhe teacher samjhega|padhai ka naam leke phone chalayega",
"mausam ki baat karega|khidki kholne ke bajaye mujhse poochhega|mausam ka bahana banayega",
"paise ki baat karega|mujhse paise wali baat chhedega|khaali jeb leke yahan aayega|ameer banne ke sapne bot ko sunayega",
"pyar mohabbat ki baat karega|dil ka maamla bot ke paas laayega|bot ko love guru samjhega|shaadi ka naam pehle lega",
"khel ki baat karega|sofe pe baith ke khel ka gyaan dega|mujhe commentator samjhega",
"filmi baatein karega|mujhse filmon ka gyaan maangega|picture ke chakkar mein yahan aayega",
"phone pe baith ke phone ka rona royega|mujhe mechanic samjhega|phone aur internet ki baat chhedega",
"gaadi ki baat karega|mujhe garage wala samjhega|gaadi ka sawaal leke aayega",
"jaanwaron ki baat karega|jungle ki khabar mujhse lega|bot se jaanwaron ka haal poochhega",
"ghar walon ki khabar mujhse lega|uth ke kamre tak jaane ke bajaye bot se poochhega|rishtedaaron ki baat chhedega",
"office ka rona royega|kaam ke time kaam ki sirf baat karega|naukri ka gyaan bot se lega",
"kapdon ki baat karega|mujhe fashion designer samjhega|almaari bhari hoke bhi kapdon ka sochega",
]]


KAAM.update(_aur.KAAM)


def khel(kaam, yaad):
    """Ek nayi shart. Pehle woh 'kaam' aur 'shuru' chuno jo is user ne nahi suna; sab ho gaye to None. (line, yaad rakhne wali cheezein)."""
    kaam = [k for k in kaam if "khel " + k not in yaad]
    if not kaam:
        return None
    k = random.choice(kaam)
    shuru = [s for s in SHURU if "shuru " + s not in yaad] or SHURU
    s = random.choice(shuru)
    inaam = KHITAAB + SAZA
    t = random.choice([t for t in inaam if "inaam " + t not in yaad] or inaam)
    return s.format(k=k, t=t), ["khel " + k, "shuru " + s, "inaam " + t]


def ginti():
    haath = [x for d in (KHAAS, KISM, GHAR) for v in d.values() for x in v] + [x for v in VISHAY for x in v] + HUKUM + AAM + BATAYA
    kaam = sum(map(len, KAAM.values())) + sum(map(len, KAAM_VISHAY))
    return len(haath), len(set(haath)), kaam * len(SHURU) * len(KHITAAB + SAZA)

"""web/ mein funny replies ke page aur sitemap.xml banata hai:  python replies_page.py
Ek hub (/funny-replies) aur har sawaal ka apna page (/funny-replies/<slug>). Naye jokes ya sawaal LIST mein jodo."""
import html
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote

B = "https://faltu.mimanasa.online"
WEB = Path(__file__).with_name("web")
# (slug, sawaal, Hindi mein, chhoti baat, kab bhejna hai, jawaab)
LIST = [
('kya-kar-rahe-ho', 'Kya kar rahe ho?', 'क्या कर रहे हो', 'Sabse zyada poochha jaane wala sawaal, aur sabse kam sach bola jaane wala.',
 'Pehla jawaab turant bhejo. Do ghante baad bhejoge to mazaak nahi, safai lagegi.',
 """Ek game khel raha tha: jo pehle message karega woh gadha.|Bewakoofon ki list bana raha tha. Spelling bata apne naam ki.|Shaanti se baitha tha. Tha.|Duniya ka sabse khaali insaan dhoondh raha tha. Mil gaya.|Wahi jo tu kar raha hai: kuch nahi. Bas main maan leta hoon.|Dua maang raha tha ki koi samajhdaar message kare. Dua reject ho gayi.|Museum ke liye namuna dhoondh raha tha. Hilna mat.|Tera message aane se pehle? Khush tha.|CCTV dekh raha tha. Tu naak mein ungli kyun daal raha hai?|Bahut busy hoon. Pankhe ke chakkar gin raha hoon, 4,012 ho gaye.|Tujhe ignore karne ki practice. Dekh, fail ho gaya.|Woh kaam jo kal karna tha. Matlab kal karunga."""),
('kaise-ho', 'Kaise ho?', 'कैसे हो', "'Theek hoon' bol bol ke thak gaye ho to yeh lo.",
 "Rishtedaar ko mat bhejna. Woh 'theek hoon' na sunein to seedha ghar aa jaate hain.",
 """Theek tha, tere aane tak.|Bukhaar tha, utar gaya. Ab tu chadh gaya.|Doctor ne bola hai tension se door raho. Aur tu aa gaya.|Zinda hoon. Tere message ke baad guarantee nahi.|Haal poochhne wale do tarah ke hote hain: doctor aur khaali. Tu doctor to nahi hai.|Tu poochh raha hai to zaroor kuch kaam hai. Bol, paise nahi hain.|Jaisa pichhle message mein tha. Update aayega to notification bhej dunga.|Bahar se theek, andar se low battery.|Achha tha. Phir Monday aa gaya.|Dikhne mein achha, bank balance mein beemar.|Mast. Bas neend, paisa aur sukoon chhod ke sab hai."""),
('hello-hi', 'Hi / Hello', 'हेलो / हाय', "Seedha 'hello' bolna bahut mainstream hai.",
 'Anjaan number ko bhejne se pehle dekh lo, kahin delivery wala na ho.',
 """Shart lagi thi ki aaj pehla khaali insaan kaun aayega. Aaiye, trophy lijiye.|Hello. Kya bechne aaya hai?|Aa gaya? Main darwaza band karna bhool gaya kya?|Haan ji? Udhaar, rona ya gossip? Counter alag alag hain.|Phir tu? Main samjha koi achhi khabar hai.|Hi. Seedha kaam bol, 'hi' ka jawaab dene ki fees alag hai.|Hello hello, awaaz aa rahi hai. Kaash na aati.|Hi likhne mein itni mehnat? Baith, paani pi.|Hello. Aap line mein hain. Aapka number 47va hai.|Namaste. Daan dene aaye ho ya maangne?"""),
('khana-khaya', 'Khana khaya?', 'खाना खाया', 'Raat ko nau baje ka rashtriya sawaal.',
 "Mummy poochhein to seedha 'haan' bolna. Unke saamne mazaak ki keemat do extra roti hai.",
 """Haan. Bas dimaag khaana baaki tha, woh tu kha raha hai.|Kha hi raha tha, tune poochh ke nazar laga di.|Khaya. Bill tere naam pe likhwa diya hai, dhaba wala dhoondh raha hai tujhe.|Bhookh lagi thi. Tera message padh ke mar gayi.|Khaaya ya nahi, tujhe kya? Tu khilane wala tha?|Khaaya. Tere hisse ka bhi. Bura mat maanna, thanda ho raha tha.|Lauki thi. Us haadse ke baare mein baat nahi karni.|Nahi. Tu order kar raha hai? Address wahi hai.|Teen baar. Yeh sawaal bhi teen baar aa chuka hai.|Fridge khola, dekha, band kiya. Diet chal rahi hai."""),
('shaadi-kab-kar-rahe-ho', 'Shaadi kab kar rahe ho?', 'शादी कब कर रहे हो', 'Rishtedaaron ke liye khaas. Bhejne ke baad phone band kar lena.',
 'Bua ko bhejne se pehle Diwali ke lifafe ka hisaab laga lena.',
 """Rishta aaya tha. Aapki photo dekh ke padosi ka pakka kar gaye.|Khaana khaane ki itni jaldi hai?|Pandit ji ne patri dekhi, phir apni fees wapas kar di.|Jis din aap gift mein cash dene ka likh ke denge.|Pehle woh to mile jiski kismat itni kharab ho.|Aapki kaisi chal rahi hai? Bas isi liye ruka hoon.|Sunday ko karunga. Saal nahi bataya maine.|Jab WiFi ka password koi maange aur main khushi se de dun.|Ladki dhoondh rahe hain. CID ko case de diya hai.|Pehle apni neend se to talaak lene do."""),
('paise-udhaar-de-do', 'Paise udhaar de do', 'पैसे उधार दे दो', 'Dosti bhi bachegi, paise bhi.',
 'Dost sach mein musibat mein ho to joke nahi, pehle haal poochho.',
 """Tune pichhle wale lautaye the? Nahi na. Main bhi nahi bhoola.|Main tujhse maangne hi wala tha. Ek second se bach gaya tu.|Dekh, jeb khaali hai. Bilkul tere dimaag jaisi.|Tujhe udhaar dena matlab paise ko aakhri baar dekhna.|Abe, kal dunga. Yeh kal nahi aayega.|Haan de dunga. Pehle woh 2019 wala lauta de, wahi wapas de dunga.|Paise? Woh kya hota hai? Suna hai logon ke paas hote hain.|Main khud tera number isi liye save karke baitha tha.|Bank ne bhi yahi poochha tha mujhse. Dono ko same jawaab.|Network nahi aa ra... hel... aawaz kat... tu... tu... tu."""),
('i-love-you', 'I love you', 'आई लव यू', 'Jab saamne wala mazaak kar raha ho. Sach mein bola ho to apna dimaag lagana.',
 'Agar saamne wala sach mein bol raha hai to yeh page band karo aur insaan ki tarah jawaab do.',
 """Yeh message galat chat mein bhej diya na?|Kitno ko copy paste kiya aaj?|Pakka? Kal tune yahi momos se bola tha.|Mujhe bhi. Tujhse nahi, mujhe bhi mujhse.|Teri pasand pe shak tha, ab yakeen ho gaya.|Theek hai. Aur koi kaam?|Screenshot le liya hai. Shaadi mein projector pe chalega.|Isme mera kya fayda hai? Khaana milega?|Mummy se poochh ke batata hoon.|Tera phone kisi dost ke haath mein hai na?"""),
('tum-pagal-ho', 'Tum pagal ho', 'तुम पागल हो', 'Gussa mat ho, wapas bhej do.',
 "Yeh dosti wale 'pagal' ke liye hai. Ladai chal rahi ho to chup rehna sasta padta hai.",
 """Apna parichay de raha hai? Nice to meet you.|Yeh message likhte waqt selfie camera khula tha kya?|Haan hoon. Sangat ka asar hai, tere aane se pehle theek tha.|Jo bolta hai wahi hota hai. Khel khatam, tu haara.|Itna sach bola apne baare mein, himmat chahiye.|Certificate hai mere paas. Tera abhi process mein hai.|Tareef ke liye shukriya. Autograph chahiye?|Haan, aur tu pagal se baat kar raha hai. Soch kaun zyada hai.|Doctor ne bola tha tu yahi bolega.|Nahi, main limited edition hoon."""),
('kahan-ho', 'Kahan ho?', 'कहाँ हो', 'Location share karne se behtar.',
 "'Bas 5 minute mein pahunch raha hoon' ab koi nahi maanta. Yeh try karo.",
 """Wahan jahan tu na ho. Google Maps poori duniya dikha raha hai.|Tere liye dimaag lene. Dukaan wala bola itna chhota size nahi aata.|Himalaya, shaanti ke liye. Network nahi hai wahan, isliye chuna.|Nahi bataunga. Peeche peeche aa jayega.|Mandir. Tere sudharne ki mannat hai, lambi line lagegi.|Raaste mein hoon. Bistar se bathroom ke raaste mein.|Tere peeche. Mudna mat.|Bas pahunch gaya. Ghar se nikalna baaki hai.|Wahin jahan kal tha: karz mein.|Dharti pe. Abhi tak."""),
('party-kab-de-raha-hai', 'Party kab de raha hai?', 'पार्टी कब दे रहा है', 'Promotion, birthday ya naya phone: sawaal ek hi hai.',
 'Phone uthane se pehle bhej do. Call pe treat se bachna mushkil hai.',
 """Haan chal. Wallet tu la, main bhookh le aaunga.|Birthday pe tu phone band karke baitha tha, aur ab treat chahiye?|Tujhe khilaun? Tu to 'bas thoda sa' bol ke poori plate le jaata hai.|Kis khushi mein? Tujhe jhelne ki?|Jis din tu apna wala bill dega.|De di thi. Tujhe bataya nahi, bas itna hi farq hai.|Agle hafte pakka. Kaunsa hafta, yeh mat poochh.|Party meri, paisa tera. Bol, manzoor?|Do samose aur ek chai. Aadhi aadhi. Isse bada dil nahi hai mera.|Salary aane de. Aayi thi? Achha, chali bhi gayi."""),
('reply-kyun-nahi-karte', 'Reply kyun nahi karte?', 'रिप्लाई क्यों नहीं करते', 'Seen karke bhool gaye the? Koi baat nahi.',
 "Girlfriend ya boyfriend ko mat bhejna. Wahan sirf 'sorry' kaam karta hai.",
 """Seen kar ke chhod diya tha. Tujhse hi seekha.|Message padha, phir socha koi galti se bhej diya hoga.|Reply soch raha tha. Tere level ka sochna mushkil hai.|Yahin tha. Notification mein tera naam dekh ke chup baitha tha.|Jawaab itna achha tha ki socha akele hi enjoy karun.|Kabootar bheja tha. Pahuncha nahi?|Mann mein reply kar diya tha. Tune suna nahi?|Phone silent pe tha. Main bhi.|Teen baar type kiya, teen baar delete. Tu bach gaya.|Aapka message hamare liye mahatvapurn hai. Kripya pratiksha karein."""),
('good-night-bye', 'Bye / Good night', 'गुड नाइट / बाय', 'Jaate jaate ek aur.',
 'Good night bol ke do ghante reel dekhna bharat ki purani parampara hai.',
 """Jaa. Main ginti karta hoon, das tak nahi pahunchunga aur tu wapas.|Sach mein ja raha hai? Ruk, mithai baant ke aata hoon.|Phir milenge. Yeh dhamki hai ya waada, tu decide kar.|Theek hai. Ab mera din shuru hota hai.|Jaa jaa. Kal bhi yahi bola tha.|Good night. Sapne mein mat aana, wahan bhi thaka deta hai.|So ja. Machhar tera intezaar kar rahe hain.|Good night bola hai to online mat dikhna. Dekh raha hoon.|Bye. Darwaza dheere se band karna.|Chal, jaa. Phone charge pe laga dena, dimaag bhi."""),
('good-morning', 'Good morning', 'गुड मॉर्निंग', 'Phool, suraj aur chai ki pyaali wali photo ka badla.',
 'Phool wali photo ke jawaab mein bhejo. Family group mein bhejne ki himmat apni zimmedari pe.',
 """Morning hai, good wala mujhe bhi dhoondhna hai.|Itni subah? Tujhe ghar se nikaal diya kya?|Good to tab tak tha jab tak alarm nahi baja tha.|Tere good morning se meri neend tooti. Case karunga.|Phool wali photo kahan hai? Aadha good morning nahi leta main.|Subah ke 11 baj rahe hain. Ise good afternoon kehte hain.|Paanch minute aur. Phir hogi morning.|Chai la, phir good bolunga.|Suraj nikla, tu bhi nikla. Ek hi kaafi tha.|Good morning. Aaj ka vichaar: wapas so ja."""),
('sorry', 'Sorry', 'सॉरी', 'Maafi free mein kyun deni.',
 'Choti moti galti ke liye. Badi galti pe pehle maaf karo ya mat karo, joke baad mein.',
 """Sorry se kaam nahi chalega. Do plate momos nikaal.|Pehle bata kiya kya hai. Phir rate lagate hain.|Maaf kiya. Screenshot rakh liya hai par.|Yeh kis galti ka hai? List lambi hai.|Theek hai, maaf. Agli baar byaaj lagega.|Sorry sweekar karne ka samay subah 10 se 10:05 hai.|Dil se bola ya mummy khadi hain peeche?|Itni jaldi maan gaya? Kuch aur bhi toda hai kya?|Sorry likhne mein spelling sahi hai. Aadhi maafi isi baat ki.|Chal koi na. Bas yeh baat main agle das saal yaad dilaunga."""),
('miss-you', 'Miss you', 'मिस यू', 'Yaad aana achhi baat hai. Pehle wajah pata karo.',
 'Dost ko bhejo. Jisko sach mein yaad aa rahi ho, use call kar lo.',
 """Yaad aa rahi hai ya udhaar chahiye?|Mujhe ya mere Netflix ke password ko?|Miss kar raha hai to call kar. Balance nahi hai? Samajh gaya.|Isi liye to door gaya tha, ki koi miss kare.|Kal hi to mila tha. Itni jaldi asar utar gaya?|Main bhi. Khaas kar jab bill bharna hota hai.|Photo bhej dun? Machhar bhi bhaag jaate hain usse.|Nishana sudhaar le, phir miss nahi hoga.|Yeh message kitne logon ko gaya hai? Sach bol.|Achha hai. Aise hi door se karte raho."""),
('hmm-ok', 'Hmm / Ok', 'हम्म / ओके', 'Baat khatam karne ka sabse sasta hathiyaar.',
 'Jab saamne wala do akshar mein baat khatam kar de, tab.',
 """Itna lamba message? Aaram se padhunga.|Hmm ka matlab haan hai, na hai ya gas hai?|Bas. Isi conversation ke liye recharge karwaya tha maine.|Tera keyboard toot gaya ya dil?|Ok ke aage 'bye' bhi likh deta, dono ka time bachta.|Waah. Ispe to kitaab likhi ja sakti hai.|Hmm. Dekh, main bhi kar sakta hoon.|Do akshar mein itna attitude? Training kahan se li?|Itni garmjoshi mat dikha, log kya kahenge.|Theek hai, tera podcast khatam hua to main bolun?"""),
('kaun-ho-tum', 'Kaun ho tum?', 'कौन हो तुम', 'Seedha naam batana bahut aasaan hai, isliye mat batao.',
 'Naya number, purana dost: iske liye best.',
 """Wahi jisse tune 500 udhaar liye the. Yaad aaya?|Tera ateet. Hisaab karne aaya hoon.|Income tax se. Ghabra mat, mazaak hai. Ghabraya kyun?|Pehle tu bata. Message tune kiya hai.|Tere number ka purana maalik. Wapas kar.|Woh jiska naam tune 'mat uthana' se save kiya tha.|Aam aadmi. Mausam aaye to sirf aadmi.|Tera shubh chintak. Shubh kam, chintak zyada.|Naam mein kya rakha hai? Number save kar, 'Boss' likh ke.|Main? Yahi sawaal papa roz poochhte hain."""),
('block-kar-dungi', 'Block kar dungi / dunga', 'ब्लॉक कर दूंगी', 'Dhamki ka jawaab taali se do.',
 'Halki nok jhok ke liye. Koi sach mein mana kare to ruk jao, wahan joke nahi chalta.',
 """Kar de. Data bachega mera.|Theek hai, par pehle mere paise wapas kar.|Unblock kab karegi, time bata de. Alarm laga lun.|Block list mein mera purana address hai, sab jaante hain mujhe.|Chalo, aaj se shaanti. Diwali jaldi aa gayi.|Kar de. Warna main kar dunga, phir bolegi pehle maine kiya.|Dhamki pasand aayi. Dus mein se saat.|Pichhli baar bhi yahi bola tha. Hum phir yahin hain.|Block karne se pehle ek good night to banta hai.|Chal, isi khushi mein aaj party meri taraf se. Bill tera."""),
('bore-ho-raha-hoon', 'Bore ho raha hoon', 'बोर हो रहा हूँ', 'Bharat ka sabse popular status, bina likhe.',
 'Dost ko bhejo, warna woh teri baari mein bhi yahi karega.',
 """Diwar se baat kar. Woh mujhse zyada sunti hai.|Mummy ko bol de. Do second mein kaam mil jayega.|To mujhe bhi karega ab?|Congratulations. Aap sahi number pe aaye hain, main bhi khaali hoon.|Alarm lagao aur band karo. Do minute nikal jayenge.|Apne purane status padh. Hasi bhi aayegi, sharam bhi.|Almaari saaf kar. Bas soch, boriyat wahin bhaag jayegi.|Padosi ke wifi ka password guess kar. Mazaak hai, mat kar.|Bore hona bhi ek hunar hai. Tu expert ban raha hai.|Aaja, saath mein bore hote hain. Group discount hai."""),
('kya-hua', 'Kya hua?', 'क्या हुआ', 'Chhota sawaal, bada drama.',
 'Jab kuch hua ho aur batana na ho, ya kuch na hua ho aur drama karna ho.',
 """Tune poochha, bas yahi hua.|Bahut lambi kahani hai. Interval mein samose tu layega.|Ladka hua hai. 24 saal pehle. Main.|Kuch nahi. Yeh 'kuch nahi' ladkiyon wala nahi, sach wala hai.|Dimaag gir gaya tha, dhoondh raha hoon. Tere paas to nahi hoga.|Jo hona tha ho gaya, jo hoga uska screenshot bhejunga.|Wahi jo har Monday hota hai.|Bataun? Pehle kasam kha ki teen se zyada logon ko nahi batayega.|Shakal hi aisi hai. Kuch hua nahi hai.|Breaking news tujhse pehle padosi aunty ko milegi, wahin se le lena."""),
('so-gaye-kya', 'So gaye kya?', 'सो गए क्या', 'Raat ka woh sawaal jiska jawaab dena hi saboot hai.',
 'Subah uthkar bhejo to aur mazaa. Saamne wala raat bhar sochta rahega.',
 """Haan. Yeh message neend mein likh raha hoon.|So gaya tha. Ab tera naam lekar jaaga hoon, achha nahi hua.|Nahi, chhat ka pankha gin raha hoon. Ek hi nikla.|Sone hi wala tha, chaar ghante se.|Haan so gaya. Beep ke baad apna rona record karein.|Neend aayi thi, tera message dekh ke laut gayi.|Aankhein band hain, sharam khuli hai. Bol.|Main so jaunga to tera time kaun barbaad karega?|So gaya tha. Sapne mein bhi tu udhaar maang raha tha.|Nahi. Machhar ke saath meeting chal rahi hai."""),
('busy-ho-kya', 'Busy ho kya?', 'बिज़ी हो क्या', 'Is sawaal ke peeche hamesha ek kaam chhupa hota hai.',
 "Boss ko mat bhejna. Wahan 'nahi sir, boliye' hi chalega.",
 """Kaam bata, phir bataunga busy hoon ya nahi.|Haan, bahut. Letne ka kaam aadha hi hua hai.|Tere liye? Agle budget tak.|Haan, kuch na karne mein. Beech mein mat bol.|Busy tha. Ab bore bhi hoon, tu aa gaya.|Paise chahiye to busy. Khilana hai to free.|Itna busy ki reply bhi khud nahi kar raha. Yeh ungli apne aap chal rahi hai.|Haan, phone charge hote dekh raha hoon. 43 percent. Thrilling hai.|Nahi, par shift karwane ka naam liya to turant ho jaunga.|Calendar dekhna padega. Dekh liya. Haan."""),
('photo-bhejo', 'Photo bhejo', 'फोटो भेजो', 'Photo ke badle joke bhejo, izzat bachi rahegi.',
 'Anjaan insaan photo maange to joke bhi mat bhejo, seedha block karo.',
 """Aadhaar wali bhej dun? Darr lage to meri zimmedari nahi.|Camera ne mana kar diya. Uski bhi izzat hai.|Bhej di. Nahi dikhi? Dil saaf nahi hai tera.|Pehle ticket le. Museum free nahi hai.|Photo mein main nahi aata. Sharma jaata hoon, camera bhi.|Kal bhejunga. Aaj moonh dhone ka plan nahi hai.|Kisi hero ki dekh le, bas wahi samajh. Thoda kam. Bahut kam.|Storage full hai. Teri screenshots se.|Passport size chalegi? 32 bachi hain, ek bhi achhi nahi.|Aankh band kar. Soch. Bas, waisa hi hoon."""),
('naam-kya-hai', 'Tumhara naam kya hai?', 'तुम्हारा नाम क्या है', 'Naam poochhna aasaan hai, sach batana zaroori nahi.',
 'Pehli baat-cheet shuru karne ke liye mast. Joke ke baad asli naam bata dena.',
 """Mummy ke hisaab se 'sunta nahi hai kya'.|Truecaller par dekh le, wahan bhi galat likha hai.|Naam mein kya rakha hai? EMI mein sab rakha hai.|School mein roll number 23 tha. Wahi chalega.|Bataunga to rishta le aayega. Rehne de.|Password hai mera, bata nahi sakta.|Doston mein kuch aur hai, yahan likh nahi sakta.|Abhi soch raha hoon. Kaunsa achha lagega mujh par?|Naam bada hai, darshan chhote. Tu chhota wala hi le le.|Pehle tu bata. Phir main tera naam bhool jaunga, hisaab barabar."""),
('result-kaisa-aaya', 'Result kaisa aaya?', 'रिजल्ट कैसा आया', 'Padosi ka pasandida sawaal, student ka sabse bura.',
 'Dost sach mein dukhi ho to joke chhodo, chai pilao.',
 """Aaya. Dekh ke main chala gaya.|Paper mushkil tha, result aasaan hai: nahi hua.|Pass hoon. Ghar se door jaane ke bahut pass.|Website crash ho gayi. Bhagwan hota hai.|Marks itne kam hain ki data saver on lagta hai.|Uncle, aapke bete ka batao. Phir dono saath mein royenge.|Percentage mat poochho, blood pressure pata chal jayega.|Topper ne poochha hai ya chappal ne? Us hisaab se bataun.|Achha aaya. Kiska, yeh mat poochho.|Mummy ko abhi server down bataya hai. Tu bhi wahi bolna."""),
('kitna-kamate-ho', 'Kitna kamate ho?', 'कितना कमाते हो', 'Rishtedaar ka income tax department.',
 'Jo sach mein paise maangne wala ho, usko kam batana. Hamesha kam.',
 """Itna ki 5 taareekh tak ameer lagta hoon.|Aap income tax se hain ya rishta laaye hain?|Kamata hoon ya nahi, yeh bank bhi soch raha hai.|Pehli taareekh ko poochhna. Uske baad sannata hai.|Izzat bahut kamayi hai. Dukaan wala leta nahi.|Aapse thoda kam, aapke bete se thoda zyada.|Salary aati hai, mujhse milti hai, chali jaati hai. Long distance hai.|Itna ki offer dekh sakta hoon, le nahi sakta.|Bataunga to aap udhaar maangoge, ya main. Risk hai.|Dua bahut kamata hoon. UPI par nahi aati."""),
('mote-ho-gaye-ho', 'Mote ho gaye ho', 'मोटे हो गए हो', 'Shaadi mein milte hi pehla waar. Ab jawaab taiyaar hai.',
 'Sirf jawaab mein bhejo. Khud kisi ko mota bolke joke mat maaro.',
 """Mota nahi, HD ho gaya hoon.|Aapki nazar kamzor hai, sab paas aa gaya hai.|Khushi hai. Aap bhi try karo.|Ghar ka khaana hai. Aapke ghar ka to namak bhi kam tha.|Investment hai, akaal mein kaam aayegi.|Kapde sikud gaye hain. Washing machine se baat karo.|Haan, aapki shaadi ke buffet ka asar hai. Lifafa vasool.|Patla tha tab bhi aap khush nahi the.|Gurutvakarshan ko mujhse pyaar hai, main kya karun.|Aap waise ke waise ho. Afsos, dimaag bhi."""),
('happy-birthday', 'Happy birthday', 'जन्मदिन मुबारक', "Sirf 'HBD' likhne walon ke liye 'thanks' kaafi nahi hai.",
 'Dadi ya nani ka message ho to pair chhoo lo, joke baad mein.',
 """Thank you. Gift courier se aa raha hai ya sharam se?|HBD? Poora likhne mein GST lagta hai kya?|Dhanyavaad. Ek saal aur bekaar gaya, dekhne ke liye shukriya.|Party? Kaunsi party? Main to aaj paida hi nahi hua.|Thanks. Facebook ne yaad dilaya na? Sach bol.|Umar mat poochho. Mombatti waale ne loan offer kiya hai.|Shukriya. Cake ki photo bhej dunga, khaane wala main hoon.|Kal tha. Par bhaavna late chal rahi thi, samajh sakta hoon.|Thank you. Wish mil gayi, ab account number bhejun?|Ek saal bada hua hoon, samajhdaar nahi. Ummeed mat rakhna."""),
('single-ho-kya', 'Single ho kya?', 'सिंगल हो क्या', 'Dil ka sawaal, dimaag se jawaab.',
 'Saamne wala sach mein pasand ho to joke ke baad seedha chai ka pooch lena.',
 """Nahi. Main, meri neend aur meri EMI, teen log hain.|Single nahi, limited edition.|Haan. Bill bhi aadha nahi karna padta.|Aadhaar card mein bhi akela hi khada hoon.|Tha, hoon, aur recharge ke haalat dekh ke rahunga.|Rishta hai mera. Bistar se. Bahut gehra.|Kyun, tere paas kisi ka number hai ya sirf dukh dene aaya hai?|Single hoon, par taiyaar nahi. Pehle kapde istri karne hain.|Mummy se poochh ke bataunga. Unko bhi nahi pata chalna chahiye.|Pizza akele khata hoon. Isse zyada khushi kaun dega?"""),
('thank-you', 'Thank you', 'थैंक यू', "'Welcome' ke aage bhi duniya hai.",
 'Office mein seedha welcome hi likhna. Salary usi se aati hai.',
 """Thank you se petrol nahi aata. Samosa bhej.|Welcome. Bill alag se aayega.|Itni izzat? Sab theek to hai na?|Rakh le apne paas, agli baar maangne aayega to kaam aayega.|Koi baat nahi. Sunana zindagi bhar hai yeh ehsaan.|Thank you nahi, screenshot chahiye. Sabko dikhaunga.|Welcome. Ab hum barabar hain. Matlab ab tu mera kaam kar.|Screen par likh diya, dil se kab bolega?|Arre isme kya. Sab mera hi hunar hai.|Welcome. Yeh offer din mein ek baar hi valid hai."""),
]

CSS = """  :root { --green:#0f4c43; --deep:#0a352f; --haldi:#ffc83d; --cream:#f3ecdc; --paper:#fffaf0; --ink:#1d2b27; --mute:#57635d; --red:#b92d1c; --line:#d8ccb2; --sign:"Bungee", Impact, "Arial Black", sans-serif; }
  * { box-sizing:border-box; margin:0; }
  html { scroll-behavior:smooth; -webkit-text-size-adjust:100%; }
  body { background:var(--cream); color:var(--ink); font:500 18px/1.5 "Baloo 2", system-ui, "Segoe UI", sans-serif; }
  .wrap { max-width:760px; margin:0 auto; padding-inline:16px; }
  h1, h2 { font-family:var(--sign); font-weight:400; line-height:1.12; text-wrap:balance; }
  h1 { font-size:clamp(28px, 6.4vw, 48px); } h1 span { color:var(--haldi); }
  h2 { font-size:clamp(22px, 4.6vw, 31px); } h2 small { font:500 18px "Baloo 2", system-ui, sans-serif; color:var(--mute); white-space:nowrap; }
  header { background:var(--green); color:#fff; padding:18px 0 36px; }
  .home { display:inline-flex; align-items:center; gap:10px; min-height:48px; margin-bottom:22px; color:#fff; text-decoration:none; font-weight:700; }
  header .wrap { position:relative; } .ghar { position:absolute; top:2px; right:20px; min-height:44px; display:inline-flex; align-items:center; gap:7px; padding:0 14px 0 11px; border-radius:10px; background:#ffffff1f; color:#fff; font-weight:700; text-decoration:none; } .ghar:hover { background:#ffffff33; } .ghar svg { width:20px; height:20px; fill:none; stroke:currentColor; stroke-width:2.2; stroke-linecap:round; stroke-linejoin:round; }
  header p { margin-top:14px; max-width:60ch; }
  nav { display:flex; flex-wrap:wrap; gap:8px; padding-block:24px 0; }
  nav a { display:inline-flex; align-items:center; min-height:44px; padding:2px 16px; border:2px solid var(--line); border-radius:9px; background:var(--paper); color:var(--ink); text-decoration:none; font-size:16px; }
  nav a:hover { border-color:var(--green); }
  section { padding-top:44px; scroll-margin-top:8px; } section > p { color:var(--mute); margin-top:4px; }
  ul { list-style:none; padding:0; margin:14px 0 10px; border-top:1px solid var(--line); }
  li { display:flex; align-items:center; justify-content:space-between; gap:14px; padding:9px 0; border-bottom:1px solid var(--line); }
  li button { flex:none; min-width:84px; min-height:44px; border:2px solid var(--green); border-radius:9px; background:none; color:var(--green); font:700 16px "Baloo 2", system-ui, sans-serif; cursor:pointer; }
  li button:hover, li button.ho { background:var(--green); color:#fff; }
  .aur { display:inline-block; padding:8px 0; color:var(--red); font-weight:700; }
  .end { margin-top:56px; padding:44px 0; background:var(--deep); color:#fff; text-align:center; }
  .btn { display:inline-flex; align-items:center; min-height:54px; margin-top:18px; padding:8px 24px; border-radius:10px; background:var(--haldi); color:var(--deep); font:400 18px/1.15 var(--sign); text-decoration:none; }
  :focus-visible { outline:3px solid var(--red); outline-offset:3px; } header :focus-visible, .end :focus-visible { outline-color:var(--haldi); }
  footer a { display:inline-block; padding:9px 10px; color:var(--red); font-weight:700; } footer { padding:22px 0; text-align:center; font-size:16px; color:var(--mute); }
  @media (prefers-reduced-motion:reduce) { html { scroll-behavior:auto; } }
  .path { font-size:16px; } .path a { color:var(--haldi); }
  .tip { margin-top:26px; padding:16px 18px; background:var(--paper); border:2px solid var(--line); border-radius:10px; }
  .kaam { display:flex; flex-wrap:wrap; gap:6px 24px; } .kaam a { display:inline-block; padding:8px 0; color:var(--red); font-weight:700; }
  .cover { display:block; width:100%; height:auto; margin-top:28px; border-radius:12px; border:2px solid var(--line); }
  .lekh p { margin-top:14px; color:var(--ink); text-wrap:pretty; } .lekh p a { color:var(--red); font-weight:700; } .lekh section { padding-top:32px; } .lekh .kisne { margin-top:32px; color:var(--mute); }
  .suchi { display:grid; grid-template-columns:repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap:16px 24px; align-items:center; margin-top:16px; } .suchi a { color:var(--ink); text-decoration:none; } .suchi img { display:block; width:100%; height:auto; border-radius:12px; border:2px solid var(--line); }
  .suchi b { display:block; font-size:22px; line-height:1.25; } .suchi a:hover b { color:var(--red); } .suchi span { display:block; margin-top:6px; color:var(--mute); }
  .kadiyan { margin-top:16px; border-top:1px solid var(--line); } .kadiyan a { display:block; padding:10px 0; border-bottom:1px solid var(--line); color:var(--ink); font-weight:700; text-decoration:none; } .kadiyan a:hover { color:var(--red); }
"""
JS = """document.querySelectorAll("li button").forEach(b => b.onclick = async () => {
  const t = b.previousElementSibling;
  try { await navigator.clipboard.writeText(t.textContent); b.textContent = "Ho gaya"; }
  catch { getSelection().selectAllChildren(t); b.textContent = "Ctrl+C"; }
  b.classList.add("ho"); setTimeout(() => { b.textContent = "Copy"; b.classList.remove("ho"); }, 1500);
});
"""
e = html.escape


def jokes(j):
    return [x.strip() for x in j.split("|")]


def ul(lines):
    return "<ul>" + "".join(f'<li><span>{e(x)}</span><button type="button">Copy</button></li>' for x in lines) + "</ul>"


def naam(q):
    return q.rstrip("?")


def page(path, title, desc, h1, intro, body, ld, crumb="", foto="/og.png", foto_h=630):
    url = B + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="hi-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0a352f">
<title>{e(title, False)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website"><meta property="og:site_name" content="Faltu Bot"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{B}{foto}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="{foto_h}">
<meta name="twitter:card" content="summary_large_image"><meta name="robots" content="max-image-preview:large">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700&family=Bungee&display=swap" rel="stylesheet">
<style>
{CSS}</style>
</head>
<body>
<header><div class="wrap">
  <a class="home" href="/"><img src="/logo.svg" alt="" width="44" height="44">Faltu Bot</a>
  <a class="ghar" href="/"><svg viewBox="0 0 24 24"><path d="M3.5 11.5L12 4l8.5 7.5M6 9.8V20h12V9.8M10 20v-5.500h4V20"/></svg>Home</a>
  {crumb}<h1>{h1}</h1>
  <p>{intro}</p>
</div></header>
<main>
<div class="wrap">
{body}</div>
<div class="end"><div class="wrap"><h2>Itne kam pad gaye?</h2><p>Bot ke paas hazaron aur hain. Bas izzat ghar pe chhod ke aana.</p><a class="btn" href="/chat">Bot se chat karo</a></div></div>
</main>
<footer><div class="wrap">Bore ho gaye? <a href="/game">Bhaagne wala game</a> <a href="/teer">Teer wala game</a> <a href="/blog">Blog</a><br>Developed and maintained by <a href="https://setu.mimanasa.online/himanshu-yadav" rel="author">Himanshu Yadav</a></div></footer>
<script>
{JS}</script>
</body>
</html>
"""


def raasta(*steps):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": B + p} for i, (n, p) in enumerate(steps, 1)]}


def collection(name, desc, path):
    return {"@type": "CollectionPage", "name": name, "description": desc, "url": B + path, "inLanguage": "hi-Latn",
            "isPartOf": {"@id": B + "/#site"}, "author": {"@type": "Person", "@id": B + "/#dev", "name": "Himanshu Yadav"}}


def pages():
    """{path: html}"""
    n, hub = sum(len(jokes(j)) for *_, j in LIST), "/funny-replies"
    out = {}
    for k, (slug, q, dev, baat, tip, j) in enumerate(LIST):
        lines, path = jokes(j), f"{hub}/{slug}"
        title = f"{naam(q)} ka funny reply ({dev}): {len(lines)} jawaab"
        desc = f"{naam(q)} ({dev}) ka funny reply in Hindi, jaise: '{lines[0]}' Copy karo aur WhatsApp par bhejo."
        aage = [LIST[(k + d) % len(LIST)] for d in range(1, 7)]
        body = f"""<section><h2>{len(lines)} jawaab, copy karne ke liye taiyaar</h2>{ul(lines)}
<p class="tip"><b>Kab bhejna hai:</b> {e(tip)}</p>
<div class="kaam"><a href="/chat?q={quote(q.split(" / ")[0])}">Bot se yahi poochho, naya jawaab milega</a><a href="https://wa.me/?text={quote(title + " " + B + path)}" rel="nofollow noopener" target="_blank">Yeh page WhatsApp par bhejo</a></div></section>
<section><h2>Iske baad woh yeh poochhega</h2><nav aria-label="Aur sawaal">{"".join(f'<a href="{hub}/{s}">{e(x)}</a>' for s, x, *_ in aage)}<a href="{hub}">Saare sawaal</a></nav></section>
"""
        out[path] = page(path, title, desc, f"{e(q)} <span>Yeh lo funny reply.</span>", f'<span lang="hi">{e(dev)}</span>: {e(baat)}', body,
                         [collection(title, desc, path), raasta(("Faltu Bot", "/"), ("Funny replies", hub), (naam(q), path))],
                         f'<p class="path"><a href="{hub}">Funny replies</a> / {e(naam(q))}</p>')
    title = f"{n} funny replies in Hindi: WhatsApp chat ke mazaakiya jawaab"
    desc = f"Kya kar rahe ho, kaise ho, good morning, shaadi kab: {len(LIST)} roz ke sawaalon ke funny reply Hindi mein. Copy karo aur WhatsApp par bhejo."
    body = f'<nav aria-label="Sawaal chuno">{"".join(f"""<a href="{hub}/{s}">{e(q)}</a>""" for s, q, *_ in LIST)}</nav>\n'
    for slug, q, dev, baat, tip, j in LIST:
        lines = jokes(j)
        body += f'<section id="{slug}"><h2>{e(q)} <small>ka funny reply</small></h2><p>{e(baat)}</p>{ul(lines[:3])}<div class="kaam"><a href="{hub}/{slug}">{e(naam(q))} ke saare {len(lines)} jawaab</a></div></section>\n'
    out[hub] = page(hub, title, desc, "Kya kar rahe ho? <span>Iska funny reply yahan hai.</span>",
                    f"'Kuch nahi, tum batao' bhejna band karo. Yahan {len(LIST)} roz ke sawaalon ke {n} mazaakiya jawaab hain. Copy karo, bhejo, aur phone rakh ke bhaag jao.",
                    body, [collection(title, desc, hub), raasta(("Faltu Bot", "/"), ("Funny replies", hub))])
    return out


def main():
    import blog_page
    poster = f"<image:image><image:loc>{B}/faltu-bot-poster-himanshu-yadav.jpg</image:loc></image:image><image:image><image:loc>{B}/himanshu-yadav.jpg</image:loc></image:image>"
    foto = {"/": "og.png", "/game": "game.jpg", "/teer": "teer.jpg"}
    out = pages()
    for path, (text, f) in blog_page.pages().items():
        out[path] = text
        if f:
            foto[path] = f[1:]
    aaj = date.today()
    for path, text in out.items():
        f = WEB / (path[1:] + ".html")
        f.parent.mkdir(exist_ok=True)
        f.write_text(text, encoding="utf-8", newline="\n")
    urls = "".join(f"  <url><loc>{B}{p}</loc><lastmod>{aaj}</lastmod>" + (f"<image:image><image:loc>{B}/{foto[p]}</image:loc></image:image>" if p in foto else "") + (poster if p in ("/", "/blog/faltu-bot-kaise-bana") else "") + "</url>\n" for p in ["/", "/chat", "/game", "/teer", *sorted(out)])
    (WEB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
                                     + urls + "</urlset>\n", encoding="utf-8", newline="\n")
    f = WEB / "llms.txt"
    pehle, baad = re.split(r"## Blog\n.*?(?=## Example replies)", f.read_text(encoding="utf-8"), maxsplit=1, flags=re.S)
    f.write_text(pehle + blog_page.llms() + baad, encoding="utf-8", newline="\n")
    print(sum(len(jokes(j)) for *_, j in LIST), "jawaab,", len(out), "page")


if __name__ == "__main__":
    main()

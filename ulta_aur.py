"""ulta.py ka doosra bora: baaki baaton par bhi baat poochhne wale par hi girti hai. Nayi line: bas | laga ke likh do."""


def _l(text):
    return [x.strip() for x in text.replace("\n", " ").split("|") if x.strip()]


KHAAS = {k: _l(v) for k, v in {
"doing": """Tera message aane se pehle? Zindagi ke mazze.|Chup baitha tha. Tu bhi kabhi try kar.|Kaan mein rooi daal raha tha. Der ho gayi, tu aa gaya.|Bhagwan se shikayat kar raha tha, aur unhone jawaab mein tujhe bhej diya.|
Tera hi kaam: kuch nahi. Tu thak gaya hoga, socha haath bata dun.|Khaali baithne ka world record tod raha tha. Phir dekha record tere naam hai.|Aalsi logon ki race thi. Tu pehle number pe tha, bhaaga hi nahi.|
Ek paheli suljha raha tha: tujhe dost kisne banaya.|Sabko batata phir raha tha ki tu busy hai. Tune message karke jhootha bana diya.|Ullu pakadne nikla tha. Shukriya, khud chal ke aane ke liye.|Neend mein tha. Sapna bura tha, usme bhi tu tha.|
Teri burai. Aadhi hui thi, baith, tere saamne poori karta hoon.""",
"how_are_you": """Zinda hoon. Tere message ke baad guarantee nahi.|Weather jaisa: saaf tha, ab tu chha gaya.|Haal achha hai, chaal teri theek nahi lag rahi.|Itna theek ki tujhe reply kar raha hoon. Isse zyada himmat nahi hoti.|
Teen minute pehle poochhta to bolta 'bahut badhiya'.|Tu poochh raha hai to zaroor kuch kaam hai. Bol, paise nahi hain.""",
"going": """Jahan network na ho aur tu na ho. Dono ek saath milna mushkil hai.|Tere ghar. Tu wahan hota nahi, kaam karne wale chahiye the.|Mandir. Tere sudharne ki mannat hai, lambi line lagegi.|Bahar, taaki tu andar shaanti se soch sake ki tune kya kiya hai.""",
"where_live": """Tere padosi ke dil mein. Wahan se teri shikayat saaf sunai deti hai.|Wahan jahan log doorbell baja ke aate hain. Tere jaise seedha nahi ghuste.|Bata dun? Phir tu Sunday ko poore khaandaan ke saath aa jayega.""",
"age": """Itna bada ki teri baaton pe gussa nahi aata, taras aata hai.|Tere school ke time se tujhe jhelne laayak umar ho gayi thi meri.|Mere saamne to tu kal ka bachcha hai. Harkatein bhi waisi hi hain.""",
"name": """Tujhe bataun to tu roz pukarega. Nahi bhai.|Naam sun ke izzat karega? Nahi na. To 'bhai' hi chala.|Wahi jo tu paanch second mein bhool jayega. Teri aadat hai.""",
"food": """Kha hi raha tha, tune poochh ke nazar laga di.|Tere bharose hota to bhookha hi marta.|Khaya. Bill tere naam pe likhwa diya hai, dhaba wala dhoondh raha hai tujhe.|Haan, aur tune 'kha liya' sunke ek baar bhi nahi poochha kya khaya. Dosti dekh li.""",
"money": """Tujhe udhaar dena matlab paise ko aakhri baar dekhna.|Haan haan. Aur wapas kab? Agle janam mein, isi number pe?|Pehle woh teen sau yaad kar jo tu bhool gaya. Main nahi bhoola.|Ped pe lagte hain kya? Lagte bhi to tu paani nahi deta.""",
"bored": """Do option hain: deewar dekh ya aaina. Aaina zyada funny hai.|Bore ho raha hai to kamra saaf kar. Dekha, achanak busy ho gaya na?|Tu aaya to main bhi ho gaya. Yeh failne wali cheez hai.|Mummy ko bol 'bore ho raha hoon'. Do minute mein kaam hi kaam.""",
"greet": """Hello. Kya bechne aaya hai?|Aap line mein hain. Aage bachhe log hain, unka kaam zaroori hai.|Haan ji? Udhaar, rona ya gossip? Counter alag alag hain.|Tujhe dekhte hi mera 'busy' wala status apne aap lag gaya.|
Aaja, baith. Joote bahar, dimaag to tu laaya hi nahi hoga.|Main hi mila subah se? Chal, ab aa hi gaya hai to.|Kaun? Achha tu. Main khush hone wala tha.|Bol jaldi, main 'abhi aaya' bol ke bhaagne wala hoon.""",
"bye": """Chala gaya? Sach mein? Koi mujhe chimti kaato.|Jaa. Charger yahin chhod jaata to vishwas bhi hota ki wapas aayega.|Phir milenge. Yeh dhamki hai ya waada, tu decide kar.|Theek hai. Ab mera din shuru hota hai.""",
"laugh": """Itna hasega to log samjhenge joke samajh aa gaya.|Hasi dekh ke lag raha hai dimaag mein abhi pahuncha hai.|Has mat, mirror mein bhi yahi dikhta hai roz.|Dheere has, padosi phir poochhne aayenge sab theek hai na.""",
"ack": """'Ok' type karne mein saans phool gayi kya?|Itna lamba bhaashan mat diya kar.|Theek hai, tera kota khatam. Kal phir ek shabd mil jayega.""",
"thanks": """Thanks jeb mein rakh, party nikaal.|Itni tameez? Phone kisi aur ne pakda hai kya?""",
"love": """Itni jaldi? Pehle mera screen time to dekh leta.|Yeh sun ke bhi mera udhaar maaf nahi hoga.|Teri pasand pe shak tha, ab yakeen ho gaya.|Pakka? Kal tune yahi momos se bola tha.""",
"angry": """Itna gussa? Garam paani bach jayega, tere sar pe chai rakh dun?|Bol le bol le, ghar mein to koi bolne nahi deta tujhe.|Teri gaali mein bhi spelling galat hai. Pehle woh theek kar.|Main sudhar jaunga. Tera kya plan hai?|Chilla mat, tujhe dekh ke pehle hi darr gaya tha.""",
"joke": """Ek banda joke sunne aaya. Aage ki kahani tu khud bata.|Tere phone ki gallery mein 'selfie' naam ka folder hai. Wahi khol.|Tune gym join kiya tha. Yaad hai? Hasi aayi na?|'Main bas paanch minute mein pahunch raha hoon.' Tera hi likha hua hai.|Tera kal ka plan sun: jaldi uthna. Ha ha ha.""",
"story": """Ek tha gadha. Ab woh kahani sunne baitha hai.|Ek ladka tha, use sone ke liye kahani chahiye thi. Umar poochh ke sharminda mat kar usko.|Ek hero tha, jo tu nahi hai. Khatam.|Ek jungle tha. Sab samajhdaar the, isliye tujhe nahi bulaya.""",
"song": """Main gaunga to tu nachega. Aur woh koi nahi dekhna chahta.|Tujhe loriyan chahiye, umar dekh apni.|Gaana sun: 'tu na aaya hota, kitna achha hota'. Dil se gaya hai.|Pehle tu bathroom wali recording delete kar, phir main gaunga.""",
"can_solve": """Kar dunga. Phir tu 'maine khud kiya' bol ke ghoomega na?|Madad karunga. Pehle maan ki tujhse nahi ho raha.|Haan bol. Waise sabse badi problem to mujhse baat kar rahi hai.|Bol. Galat hua to bolna bot ne kiya, sahi hua to bhi tu maanega nahi.""",
"kya_kar_lega": """Kuch nahi. Tujhe tere haal pe chhod dunga, itna hi kaafi hai.|Main kya karunga, tu khud apna kaafi nuksaan kar leta hai.|Teri mummy ko bas itna bolunga: 'aunty, history dekh lijiye'.|Tujhe dost bana lunga. Darr laga?""",
"beautiful": """Shukriya. Badle mein jhooth main bhi bol dun kya?|Aankhein to theek hain teri. Dimaag ka check up kab hai?|Pata hai. Isliye tere saath photo nahi khinchwata, contrast zyada aata hai.|Itni tareef? Kitna udhaar chahiye seedha bol.""",
"smart": """Tere aas paas koi bhi smart lagne lagta hai. Meri mehnat kam hai isme.|Sach bolne ke liye shukriya. Teri baari aayi to main chup rahunga.""",
"time": """Phone tere haath mein hai, ghadi bhi usi mein hai, aur tu mujhse poochh raha hai.|Tera uthne ka time tha. Teen ghante pehle.|Time achha tha. Phir tune mujhe message kiya.|Kaam karne ka time. Isliye tujhe nahi pata hoga.""",
"meet": """Milunga. Pehchaan ke liye tu haath mein akal leke aana. Dikhegi hi nahi.|Kal shaam paanch baje. Tu late aayega, main aaunga hi nahi. Barabar.|Milne se pehle naha lena. Dosti apni jagah hai.""",
"weather": """Tujhe kya, tu to razai se Google karta hai.|Baahar dekh. Woh khidki naam ki cheez hai, notification ke bina bhi chalti hai.|Itna toofaan to tere aane se pehle nahi tha.""",
"please_tell": """Itni zid ghar mein karta to aaj bike mil gayi hoti.|Bata dun? Do minute mein poore mohalle ko pata hoga. Tujhe jaanta hoon.|Nahi bataunga. Ab raat bhar sochega tu, wahi mera maza hai.|Please bol. Hahaha, phir bhi nahi bataunga.""",
"thinking": """Yahi ki tujhe block karun ya bas mute.|Soch raha tha tere bina zindagi kaisi hoti. Muskaan aa gayi.|Sochne ka kaam main karun, tu bas scroll kar.|Tere future ke baare mein. Phir socha chhod, din kharab hoga.""",
"sleep": """Neend aa bhi jaaye to tu ek reel aur dekhega. Neend ko sab pata hai.|Phone neeche rakh. Nahi rakha na? Wahi to.|So ja. Subah alarm se ladna bhi to hai tujhe.""",
"sports": """Tu dekhega to haar jayenge. Pichhli baar bhi tu hi dekh raha tha.|Jo bhi jeete, sofe pe man of the match tu hi hai.|Tu match mat dekh, desh tera ehsaan maanega.""",
"movie": """Jo bhi bataun, tu dekhega wahi purani comedy dasvi baar.|Pehle woh teen dekh jo tune 'kal dekhunga' bol ke chhodi hain.|Teri zindagi. Comedy hai, bas hero ko pata nahi.""",
"future": """Kal ka? Wahi jo aaj tha. Tu kuch badalta to hai nahi.|Tera haath dekha. Rekha se zyada phone ke nishaan hain.|Bada aadmi banega. Pet se shuruaat ho chuki hai.|Grah theek hain tere. Unko tujhse dikkat hai.""",
"creator": """Himanshu Yadav ne. Bechaare ne kuch achha banana chaha tha, phir tere jaise users mile.|Jisne bhi banaya, tujhe jhelne ke liye to nahi banaya tha.""",
"job": """Tujhe jhelna. Post permanent hai, salary zero hai.|Wahi jo tu office mein karta hai: baitha rehta hoon aur busy dikhta hoon.|Logon ka time kharab karta hoon. Tera to pehle se kharab tha, isliye aasaan pada.""",
"hobby": """Logon ko pareshaan karna. Tu bhi try kar, waise tujhme talent janam se hai.|Tere messages padh ke doston ko sunana.|Khaali baithna. Tujhse hi seekha hai, guru ji.""",
"family": """Sab hain. Aur sabne mana kiya hai tujhse baat karne ko.|Bada khaandaan hai. Tere jaisa ek bhi nahi, mannat maangi thi.""",
"knows_me": """Haan. Wahi na jo bill aate hi washroom chala jaata hai?|Jaanta hoon, par sabke saamne maanta nahi.|Tujhe kaun nahi jaanta. Kirane wale ki udhaar copy mein pehla naam hai.|Itna jaanta hoon ki naam nahi lunga, tu sharma jayega.""",
"single": """Haan. Par itna bhi nahi ki tujhe haan bol dun.|Mera chhod, tera kya? 'It's complicated' matlab koi hai hi nahi na?|Main bot hoon, mera single hona samajh aata hai. Tera bahana kya hai?""",
"marry_me": """Pehle ghar walon se pooch le. Mere wale to has ke gir gaye.|Kundli milayi thi. Meri kundli ne file band kar di.|Teri mummy maan jayengi? Unko to tu khud hi zyada lagta hai.|Haan bol dun? Dar gaya na? Bada aaya.""",
"kiss": """Door hat. Screen pe pehle hi tere chips ke nishaan hain.|Pehle brush kar. Kal wala bhi baaki hai.|Takiye se kaam chala, usko aadat hai.""",
"number": """Number dunga to tu 'hi' likhega aur teen din sochega aage kya likhun.|Likh: das ank ka hai. Baaki tu dhoondh, khaali to baitha hi hai.|Tere phone mein do sau number hain, uthata kaun hai?""",
"call": """Call karega? Tu to pizza wale ka phone bhi dost ko pakda deta hai.|Uthaunga nahi. Tune hi sikhaya hai yeh.|Awaaz sunni hai? Khaali kamre mein bol 'main kaun hoon', jo goonje wahi tu hai.""",
"photo": """Bhej dunga to tu apni DP badal dega sharam se.|Pehle apni bina filter wali bhej. Sannata chha gaya na?|Tere paas storage hi kahan hai, do hazaar 'good morning' pade hain.""",
"friend": """Ban jaunga. Par bill aate hi main tujhe nahi jaanta.|Dosti theek hai, bas public mein haath mat hilana.|Tere pehle wale dost kahan gaye? Main bas safety ke liye poochh raha hoon.|Form bhar de. 'Udhaar wapas karte ho?' wala khaana khaali mat chhodna.""",
"treat": """Birthday pe tu phone band karke baitha tha, aur ab treat chahiye?|Haan chal. Wallet tu la, main bhookh le aaunga.|Tujhe khilaun? Tu to 'bas thoda sa' bol ke poori plate le jaata hai.""",
"rich": """Pehle subscription cancel kar jo tu teen saal se use nahi kar raha.|Tu itne sawaal pe ek rupaya leta to aaj ameer hota.|Khaali baithne ke paise milte to tu Forbes pe hota.|Paisa mehnat se aata hai. Achha, bura laga? Maaf kar de.""",
"hungry": """Fridge paanchvi baar khol, shayad is baar rasoiya nikle.|Abhi khaya tha na tune? Pet hai ya godown?|Uth ke bana le. Mazaak tha, mujhe pata hai tu nahi uthega.""",
"eat_what": """Jo tu chhod de. Matlab kuch nahi, plate tak chaat jaata hai tu.|Sab kuch, bas tere haath ka nahi. Insurance nahi hai mera.""",
"day": """Tere liye to roz Sunday hai, farak kya padta hai?|Woh din jab tune 'aaj se pakka' bola tha. Phir se.""",
"been": """Tujhse chhup raha tha. Location kisne di?|Yahin tha. Notification mein tera naam dekh ke chup baitha tha.|Shaanti mein. Achhi jagah thi, wapas mat bulaya kar.""",
"day_how": """Achha chal raha tha. Phir ek message aaya. Naam nahi lunga, tu hi hai.|Mera achha. Tera to bistar se sofe tak ka hi safar tha na?""",
"bot_sleep": """So raha tha. Tu un logon mein se hai jo hila ke poochhte hain 'so rahe ho kya?'|Aankh lagi hi thi. Phir tu laga.|Main to so jaun, tujhe kaun jhelega? Koi volunteer nahi mila.""",
"advice": """Jo tu karne wala hai, woh mat kar.|Apni salah sunna band kar, aadhi problem khatam.|Phone rakh aur ek gilas paani pi. Nahi karega, isliye free mein bata diya.|Doosron se seekh. Log teri galtiyon se seekh rahe hain.""",
"ignore": """Reply soch raha tha. Tere level ka sochna mushkil hai.|Seen kar ke chhod diya tha. Tujhse hi seekha.|Message padha, phir socha koi galti se bhej diya hoga.""",
"language": """Saari aati hain. Bas teri samajh nahi aati.|Hindi, English, aur tere wali bhi, jisme spelling hoti hi nahi.|Aati hai. Pehle tu 'hmm' ke aage wali seekh le.""",
"serious": """Serious? Teri selfie wali shakal dekh ke kaise rahun?|Ho gaya serious. Ab tu bhi ho ja, pehli baar.|Main serious ho gaya to tujhe apni problems dikhne lagengi.""",
"nahi_pata": """Mujhe nahi pata? Aur poochhne kaun aaya hai?|Sahi pakda. Do nasamajh mil gaye, dosti pakki.|Itna pata hai ki tu phir bhi agla sawaal mujhse hi poochhega.""",
"jhooth": """Jhooth? 'Main nikal gaya hoon' bol ke nahane jaane wala bol raha hai yeh.|Sach bol dun? 'Tu smart hai' wali baat wapas leni padegi.|Tujhse hi seekha hai: 'battery khatam ho gayi thi'.""",
"aage": """Phir ek banda 'phir' poochhta reh gaya. Tu hi tha.|Aage deewar hai. Tujhe waise bhi takraane ki aadat hai.|Phir kya, sab khushi se rehne lage. Kyunki tu chala gaya.""",
"pata_nahi": """Tujhe kab pata hota hai? Poochhna hi galti thi.|Yeh to maine bina poochhe hi likh rakha tha.|Pata nahi? Exam ki practice abhi bhi chal rahi hai kya?""",
"bhool_gaye": """Koshish poori ki thi. Tu bhoolne kahan deta hai.|Bhool hi gaya tha, badi mushkil se. Mehnat barbaad kar di.""",
"naya_liya": """Badhai ho. Do din mein giraayega, main ginti shuru karta hoon.|Mubarak! Purane wale ne mannat maangi thi tujhse chhootne ki.|Waah. Ab pandrah din tak tu yahi bataega na sabko?""",
"baat_achhi": """Achha laga? Matlab tere standard bahut neeche hain. Mere liye khushi ki baat hai.|Mujhe bhi. Yeh jhooth tha, par tameez bhi koi cheez hoti hai.""",
"mujhse_poochho": """Aakhri baar tune kaam kab kiya tha? Tareekh aur gawaah ke saath bata.|Sawaal yeh hai: tujhe koi kaam nahi hai kya?|Tere browser ki history mein sabse upar kya hai? Rehne de, rehne de.""",
}.items()}

GHAR = {k: _l(v) for k, v in {
("mummy", "doing"): "Tera naam poora le ke bulane wali hain. Bhaag.|Tujhe subah se teesri baar bulaya hai. Tu 'haan aaya' bol ke yahan baitha hai.|Doodh pe nazar rakhi hai. Tujhe bola tha, bharosa nahi tha isliye khud khadi hain.|Mausi ko teri tareef suna rahi hain. Jhooth bolne mein haath kaanp rahe hain.",
("papa", "doing"): "News dekh rahe hain. Ad aate hi tera number aayega.|Tera phone bill padh rahe hain. Chashma do baar saaf kar chuke hain.|Keh rahe the 'hamare zamane mein'. Tu bach gaya, sun mat jaake.|Tujhe dhoondh rahe hain. Remote unke haath se door hai.",
("dost", "doing"): "Tujhse chhupa ke plan bana raha hai. Isliye group mein itni shaanti hai.|'Bhai busy hoon' type karke game khel raha hai.",
("bhai", "doing"): "Teri nayi wali shirt pehen ke nikal gaya. Dhoondhta reh.|Tere charger se apna phone charge kar raha hai, aur tu yahan khabar le raha hai.",
("behen", "doing"): "Teri jasoosi. Report raat ke khaane pe pesh hogi.|Mirror ke saamne hai. Bathroom bhool ja aaj.",
("boss", "doing"): "Woh mail likh raha hai jiska subject 'quick call?' hai. Tu gaya.|Chai pi raha hai aur soch raha hai ki teri chair khaali kyun lagti hai.",
("partner", "doing"): "'Kuch nahi' type kar rahe hain. Matlab bahut kuch hai, taiyaar ho ja.|Tera purana screenshot nikaal rahe hain. Saboot ke saath aayenge.",
("padosi", "doing"): "Tere ghar ki awaazein sun raha hai. Aaj ka episode bhi tera hi tha.",
}.items()}

# ulta.VISHAY ke kram mein
VISHAY = [_l(v) for v in [
"Tu do roti ke beech mein bhi phone dekhta hai, tujhe swaad se kya matlab?|Pichhli baar tune banaya tha to kutte ne bhi haath jod liye the.|Order hi karega na aakhir mein? Itna natak kyun?|Tere haath ka khaana kha ke to namak bhi sharma gaya tha.",
"Pehle washroom tak bina phone ke ja ke dikha.|Tu jahan jayega wahan bhi hotel ke kamre mein phone hi chalayega.|Pack karne mein do din, plan cancel karne mein do minute. Tujhe jaanta hoon.",
"Tune kitaab kholi hai kya? Haan, photo khinchne ke liye.|Topper bhi yahi kitaab padhta hai. Bas khol ke.|Tujhe 'kal se padhunga' mein PhD mil sakti hai.",
"Barish ho ya dhoop, tu to dono mein razai mein hi milega.|Mausam ko bhi tera mood dekh ke badalna padta hai.",
"Tera paisa bhi teri tarah hai: aate hi so jaata hai, uthte hi gayab.|Sale dekh ke tu bhool jaata hai ki account bhi hota hai.|Teri savings ka naam 'ho jayega' hai kya?",
"Usne 'hmm' likha tha aur tu usme pyar dhoondh raha hai.|Teen din se tu 'typing' pe atka hai. Bhej bhi de.|Sabka number lagega. Tera token gum ho gaya hai bas.",
"Ground mein tu paani pilane ke kaam aata tha. Woh bhi late.|Tera sabse lamba run fridge tak ka hai.|Out hone pe 'trial ball thi' bolne wala tu hi tha na?",
"Tera asli talent interval mein popcorn khatam karna hai.|Tu picture se zyada subtitle dekhta hai aur phir bhi poochhta hai 'kya hua'.",
"Phone tera hai, problem tu hai, aur nuksaan mera ho raha hai.|Update kar le. Phone ko nahi, khud ko.|Storage full hai? Do hazaar selfie mein se do hi achhi hain, woh bhi kisi aur ki.",
"Gear badalne se pehle aadat badal.|Tu gaadi chalata hai ya sadak pe duaen ikatthi karta hai?|Horn hi sahi chalta hai tera, brake pe dhyaan de.",
"Woh jungle mein bhi time pe uthta hai. Kuch seekh.|Usko zoo mein dekhne log paise dete hain. Tu free mein bhi nahi bikta.",
"Tu ghar mein hai aur ghar ki khabar bot se le raha hai. Waah.|Unhone pichhle hafte bulaya tha tujhe. Tu abhi tak 'aaya' pe atka hai.",
"Tera kaam 'dekh raha hoon' pe hi chal raha hai na abhi tak?|Lunch break teen ghante ka nahi hota. Bas bata raha hoon.|Tu chhutti pe ho ya office mein, kaam ko farak nahi padta.",
"Tu jo bhi pehne, mummy bolegi 'yahi mila tha?'|Kapde itne aur pehenta wahi ek tee. Usko chhutti de de.|Press kar le. Shakal to hogi nahi, shirt hi sahi.",
]]

AAM = _l("""Yeh poochhne se pehle tune das tak gina tha? Aata hai na?|Achha sawaal tha. Kisi achhe insaan se poochhna.|Tera sawaal sun ke mera jawaab ghar chhod ke chala gaya.|Main sochta hoon, tu scroll kar. Apna apna kaam.|
Isme tera kya fayda? Mera to nuksaan ho chuka hai.|Tujhe jawaab chahiye ya attention? Attention ho gayi, ab ja.|Do log jaante hain iska jawaab. Dono ne tera naam sun ke phone kaat diya.|Pehle yeh bata, kis baat ki sazaa mil rahi hai mujhe?|
Tere sawaalon ki kitaab chhapegi: 'Kyun Poochha'.|Itna curious bachpan mein hota to aaj scientist hota. Khair, scroll kar.|Bhej diya jawaab, kabootar se. Raasta poochhte poochhte aayega, tere jaisa hai.|Yeh to out of syllabus hai. Tera to waise sab out of syllabus hai.""")

HUKUM = _l("""Abhi karta hoon. 'Abhi' wahi wala jo tu mummy ko bolta hai.|Haan ho jayega. Tere gym jaane ke agle din.|Order note kar liya. Kachre ki gaadi subah aati hai.|Khud kar le na, zindagi mein ek achievement to ho.""")

# Shart usi baat ki: "jo {k} woh gadha"
KAAM = {k: _l(v) for k, v in {
"friend": "mujhse dosti karne aayega|bot ko dost banayega|dost dhoondhte dhoondhte yahan pahunchega",
"number": "mera number maangega|bot se number maangne ki himmat karega",
"photo": "meri photo maangega|bot ki photo dekhne ko tarsega",
"call": "mujhe call karne ko bolega|bot se phone pe baat karna chahega",
"treat": "mujhse party maangega|bot ki jeb se treat nikalwayega|pehle party ka naam lega",
"money": "mujhse paise maangega|bot se udhaar maangega|khaali jeb leke mere paas aayega",
"rich": "ameer banne ka shortcut dhoondhega|bot se ameer banna seekhega",
"love": "bot ko dil dega|mujhe I love you bolega|phone se pyar karega",
"love_me": "bot se pyar ka saboot maangega|mujhse dil ki baat ugalwayega",
"marry_me": "bot ko shaadi ke liye poochhega|mere liye baraat laane ki sochega",
"my_marriage": "apni shaadi ki tareekh bot se poochhega|shaadi ke laddu ke liye tadpega",
"single": "mera relationship status poochhega|bot ka rishta dhoondhega",
"kiss": "bot se kissi maangega|screen ko choomne ki sochega",
"joke": "mujhse joke maangega|bot ke bharose hasega",
"story": "is umar mein kahani sunega|bot se lori aur kahani maangega",
"song": "mujhse gaana gawayega|bot ko singer samjhega",
"movie": "mujhse movie poochhega|movie dhoondhne mein raat nikaalega",
"sports": "match ka result bot se poochhega|sofe pe baith ke match jitwayega",
"future": "bot se apna future poochhega|mujhe jyotishi samjhega",
"time": "phone haath mein leke time poochhega|ghadi chhod ke bot se time poochhega",
"weather": "khidki kholne ke bajaye mausam poochhega|mujhse baarish ka hisaab lega",
"age": "meri umar poochhega|bot ka birthday dhoondhega",
"name": "itni der baad mera naam poochhega|upar likha naam nahi padhega",
"where_live": "mera pata poochhega|bot ke ghar aane ki sochega",
"going": "mera peecha karega|mujhse aane jaane ka hisaab lega",
"food": "mujhse khaane ka poochhega par khilayega nahi|bot ki plate mein jhaankega",
"hungry": "bhookha hoke kitchen ke bajaye yahan aayega|fridge paanch baar khol ke bot ko batayega",
"bored": "bore hoke bot ke paas aayega|sabse pehle bore hone ki shikayat karega",
"thinking": "mere dimaag mein jhaankega|bot ki soch poochhega",
"please_tell": "zid karega|sabse zyada 'batao na' bolega",
"creator": "mere banane wale ko dhoondhega|bot ke khaandaan ka pata lagayega",
"job": "mera kaam poochhega|bot ka bio data maangega",
"meet": "bot se milne ki zid karega|mujhse milne ke liye tarsega",
"advice": "bot se gyaan lega|meri salah pe chalega",
"secret": "mere raaz poochhega|sabse pehle kaan lagayega",
"angry": "mujhe gaali dega|bot se ladne aayega|pehle gussa karega",
"are_you_bot": "bot se poochhega ki tu bot hai kya",
"why_only": "chhote bachche ki tarah kyun kyun karega|har baat pe wajah maangega|bina baat ke kyun poochhega",
"language": "bot ki bhasha ka test lega",
"bot_sleep": "sote hue ko utha ke poochhega ki so rahe ho|bot ki neend ginega",
"been": "mujhe dhoondhta hua aayega|bot ki attendance lega",
}.items()}

# Anjaan sawaal, sawaal ke dhang ke hisaab se
KISM = {k: _l(v) for k, v in {
"why": """Kyunki kisi ne tujhe rokna zaroori nahi samjha.|Itne 'kyun' to paanch saal ke bachche poochhte hain. Woh chocolate se maan jaate hain.|Wajah hai. Par tu usme bhi 'kyun' lagayega.|Yeh 'kyun' apne report card ke liye bacha ke rakh.""",
"how": """Pehle sofe se uth. Aadha kaam wahi hai.|Waise hi jaise tu nahi karta: dhyaan se.|YouTube pe das minute ka video hai. Tu nau minute ka ad dekh ke bhaag jayega.|Bata dunga. Phir tu bolega 'kal karta hoon'.""",
"when": """Jab tu poochhna band karega. Matlab kabhi nahi.|Tere 'kal pakka' se ek din pehle.|Tujhe time bata bhi dun to tu late hi aayega.""",
"where": """Jahan tune aakhri baar dimaag lagaya tha. Purani jagah hai.|Peeche mud. Nahi hai na? To aage dekh.|Mummy se poochh. Do second mein nikaal dengi, saath mein daant free.""",
"who": """Tu nahi hai, itna pakka. Baaki tu dhoondh.|Naam bata dun to tu 'achha achha' bolega, jaanta phir bhi nahi hoga.|Itna busy aadmi hai ki bot se chat nahi karta. Seekh kuch.""",
"howmany": """Ek number soch. Galat hai. Jaise har exam mein.|Itne ki tu ginte ginte so jayega. Koshish kar, sabko aaram milega.|Tere doston se zyada. Matlab teen.""",
"yesno": """Haan bolun to bahas karega, nahi bolun to bhi. To chai pi.|Haan. Ab bata, kya badal gaya teri life mein?|Nahi. Aur ab tu wahi karega jo pehle se soch ke aaya tha.|Jawaab tujhe pata hai. Bas mujhse sunke mujhpe ilzaam daalna hai.""",
}.items()}
BATAYA = _l("""Yeh sun ke main chup hoon. Tu bhi try kar.|Aur isme hero tu hi hoga, hamesha ki tarah.|Achha hua mujhe bataya. Koi aur sunta to number badal leta.""")
AAM += _l("""Google ne tujhe block kiya hai ya sharam aati hai usse poochhne mein?|Yeh sawaal tune shower mein socha tha? Matlab teen din purana hai.|Jawaab lambi baat hai. Tera dhyaan do reel jitna hai.|
Itna sannata ho gaya tere sawaal ke baad, sun.|Poochh to aise raha hai jaise note karega.|Maine Google se poochha, usne tera naam sun ke tab band kar diya.""")

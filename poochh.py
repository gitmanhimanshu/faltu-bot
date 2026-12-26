"""Sawaal ka dhang pakdo, aur usme jo cheez poochhi hai usi par mazaak.

"tumhe pizza pasand hai" -> dhang: pasand, {t}: pizza. Cheez koi bhi ho, jawaab usi sawaal ka lagta hai.
Asli jawaab yahan bhi nahi dete, bas taalte hain. Pehla milne wala pattern jeetta hai.
"""
import re

TU = r"(?:tum|tumhe|tumhein|tumhen|tumko|tujhe|tujhko|tu|aap|aapko|tumne|tune|aapne)"
TERA = r"(?:tumhara|tumhari|tumhare|tera|teri|tere|aapka|aapki|aapke|your|ur)"
T = r"(?P<t>\w+(?: \w+){0,3}?)"
HAI = r"(?:hai|h|he|hain|ho|hoga|hogi)"

_DHANG = [
("favourite", rf"(?:favou?rite|fav|pasandida|sabse pasand(?:ida)?) {T}(?: (?:kya|kaun|kaunsa|kaunsi|konsa|konsi|kon|is|{HAI})\b|$)|^what is your fav\w* {T}$",
 """Favourite {t}? Jo free mein mile. | Roz badalta hai. Aaj ka naam 'kuch bhi' hai. | Bata dun? Phir tu wahi gift dega na? Nahi? To kyun batau. | Mera {t} wahi jo tera hai, bas mera behtar hai.
 | {t} mein favourite? Itna commitment to maine kabhi samose se bhi nahi kiya. | Pehle tu bata, phir main uska mazaak udaunga. | Top 3 bana raha tha, neend aa gayi. | Woh jo mehnga ho aur koi aur khareed ke de."""),
("pasand", rf"\b{TU} {T} (?:pasand|achh?a lagta|achh?i lagti|accha lagta|acchi lagti|achha lagta|achhi lagti) (?:hai|h|he|hain)?|\bdo you like {T}$",
 """{t}? Khilane, dikhane ya dilane wala tu ho to bahut pasand hai. | Pasand hai. Bas {t} ko main pasand nahi. | Haan, par sabke saamne mana karta hoon. Image ka sawaal hai. | {t} se mera rishta complicated hai.
 | Itna pasand hai ki uske liye do minute jaldi uth sakta hoon. Teen nahi. | Pehle tha. Phir {t} ne seen kar ke chhod diya. | Tu poochh aise raha hai jaise dilane wala hai. | {t}? Weekday pe nahi, weekend pe haan."""),
("nafrat", rf"\b{TU} {T} se (?:nafrat|chidh|problem|dikkat)\b",
 """Nafrat nahi, bas {t} ka number block hai. | {t} ne mera aakhri momo khaya tha. Bas tabse. | Mujhe sirf Monday se nafrat hai. | Problem {t} se nahi, subah 7 baje se hai."""),
("dekha_kabhi", rf"\b(?:tumne|tune|aapne|kya tumne|have you (?:ever )?(?:seen|watched|played|eaten|tried)) (?:kabhi )?{T} (?:dekh[aie]|khay[aie]|khel[aie]|kiy[aie]|kari|padh[aie]|sun[aie]|piy[aie]|chalay[aie]|try ki(?:ya|a))(?: (?:hai|h|he|hain|tha|thi|kya|kabhi))*$",
 """{t}? Ek baar. Dobara bulaya nahi unhone. | Dekha, socha, bhaag gaya. Yahi meri {t} ki kahani hai. | Haan. Certificate ghar pe hai, kutte ne kha liya. | Nahi. Par logon ko bola hua hai ki haan.
 | {t}? Plan bana tha. Do log 'dekhte hain' bol gaye. | Sapne mein. Wahan bhi beech mein alarm baj gaya. | Teen baar. Teeno baar galti se. | Tu dilwa de to abhi kar leta hoon {t} bhi."""),
("aata_hai", rf"\b(?:tumhe|tujhe|tumko|aapko|tumhein) {T} (?:aata|aati|aate|aati|karna aata|karni aati|chalana aata|banana aata|banani aati)(?: (?:hai|h|he|hain|kya))*$|\bdo you know {T}$",
 """{t}? Aata sab hai, karta kuch nahi. | Theory mein topper, practical mein ambulance. | Aata hai. Saamne waale ko pata na chale ki kaise aata hai, bas. | YouTube pe dekha hai. Expert hi samajh.
 | {t} ka course kiya tha, pehli class ke baad chhutti aa gayi. | Itna aata hai ki sikhane waale ne haath jod liye. | Aata tha. Phir umar ho gayi. | Haan, par saboot maangega to nahi aata."""),
("sakte", rf"^(?:kya )?(?:tum|tu|aap) (?:mere liye |mujhe |mera |meri )?{T} (?:kar|bana|gaa?|chala|likh|la|de|bata|sikha|khel|khila|dila|uda|bhej|naach|bol) (?:sakte|sakta|sakti|paoge|payega|loge|lega)(?: (?:ho|hai|h|kya))*$|^can you {T}$",
 """{t}? Kar sakta hoon. Karunga nahi. Fark samajh. | Haan, bas haath, pair aur mann nahi hai. | Aankh band kar. Ho gaya. Kholna mat, sharmindagi hogi. | {t} ke liye meri fees do samose. Advance.
 | Kal hi kiya tha. Log abhi tak hospital... mazaak hai, ghar pe hain. | Kar dunga. Result ki zimmedari padosi ki. | Itni himmat hai to tu kar, main video banaunga. | Sakta to sab hoon. Isi liye to kuch nahi karta."""),
("sochte", rf"(?:tum|tu|aap|tumhara|teri|tumhari)? ?{T} (?:ke|k|ki) (?:baare|bare|barey) (?:mein|me|main|m) (?:kya|tum kya|tumhara kya) (?:sochte|sochta|khayal|vichaar|vichar|raay|kehna|bolte)|what do you think (?:about|of) {T}$",
 """{t} ke baare mein? Main lunch ke alawa kuch nahi sochta. | Sochta hoon {t} mere baare mein kya sochta hoga. | Achhi raay hai meri. Pata nahi kiske baare mein. | Do shabd: 'dekhte hain'.
 | {t} pe meri raay sun ke log ghar chhod dete hain. | Pehle tu bata, main usi ka ulta bolunga. | On record: kuch nahi. Off record: bhi kuch nahi. | Soch ke bataunga. Sochne ka slot agle mahine ka hai."""),
("baare_mein", rf"^(?:mujhe |please |kuch |zara )*{T} (?:ke|k|ki) (?:baare|bare|barey) (?:mein|me|main|m) (?:kuch |sab |thoda )?(?:batao|bata|bataiye|bolo|batana|jaankari|info)|^tell me (?:something )?about {T}$",
 """{t}. Naam suna, shakal nahi dekhi, udhaar nahi diya. Itna hi. | {t} pe do ghante bol sakta hoon. Matlab ki ek baat nahi hogi. | {t} badi cheez hai. Chhoti hoti to jeb mein rakh leta.
 | Pehli baat: {t}. Doosri baat: pehli baat dekho. | {t} ke baare mein itna jaan le: mujhse mat poochh. | School mein {t} pe nibandh likha tha. Teacher ne naukri chhod di. | {t} ko lekar mere ghar mein do group hain. Dono mujhse naraz hain."""),
("best", rf"(?:sabse (?:ach+h?[aie]|best|badhiya|mast)|best) {T}(?: (?:kaunsa|kaunsi|konsa|konsi|kaun|kon|kya|batao|bata|suggest|recommend|hai|for|ke|in|wala|wali)\b|$)|(?:kaunsa|kaunsi|konsa|konsi|kon ?sa|kon ?si) {T} (?:best|ach+h?[aie]|sahi|lu|lun|loon|le|lena|kharidu|kharidun|dekhu|dekhun)\b",
 """Best {t}? Jo dost ke paas ho aur tujhe free mein mile. | Mehnga wala best hai, sasta wala tera hai. | Jiska ad beech mein aa ke gussa dilaye, woh wala. | {t}: do din research, phir wahi jo dukaandaar ne pakda diya.
 | Jo tu lega, uske agle din usse behtar aayega. Isliye koi bhi le. | Sharma ji ke paas jo hai. Papa wahi bolenge. | Review padh. Aadhe 'best product', aadhe 'dabba khaali tha'. | {t} ka best wala woh hai jo stock mein nahi hai."""),
("main_hounga", rf"(?:kya )?(?:main|mai|mein) (?:kabhi )?{T} (?:ho jau?nga|ho jau?ngi|ho paunga|ban jau?nga|ban jau?ngi|ban paunga|ban sakta|ban sakti|ho sakta|ho sakti|kar paunga|kar paungi|kar lunga|kar lungi)|^will i {T}$",
 """Sitare bol rahe hain haan, marksheet bol rahi hai dekhte hain. | Ho jayega. Bas pehle subah 10 se pehle uthna padega. | 100 percent. Kis cheez ka 100, yeh mat poochh. | Kismat mein likha hai. Handwriting doctor wali hai, padha nahi ja raha.
 | Mehnat karega to haan. Isliye thodi mushkil lag rahi hai. | Bilkul! Mujhe tujhpe utna hi bharosa hai jitna mausam vibhaag pe. | Haan. Aur us din treat mujhe sabse pehle. | Sikka uchhaal. Khada reh jaye to pakka."""),
("wo_mujhse", r"(?:kya )?(?:wo|woh|vo|usko|use|usne|uske) .*(?:mujhse|mujhe|mere|mujh).*(?:pyaa?r|pasand|like|love|miss|yaad|chaht|dhokha|sochti|sochta)|does (?:she|he) (?:love|like|miss) me",
 """Phool nikaal. Haan, na, haan, na... yeh to gobhi hai yaar. | Usne teri story 2 second mein dekhi? To haan. 3 second? To na. | Uske 'hmm' mein kitne m the? Do se zyada ho to ummeed hai. | Usse poochh le. Main bata dunga to maza kya.
 | Reply mein full stop lagata hai ya nahi? Sab usi mein likha hai. | Haan. Ya shayad network ki wajah se smile atak gayi thi. | Itna soch raha hai to tu to gaya. Uska pata nahi. | Momos khila ke dekh. Aakhri wala tujhe diya to pakka pyaar."""),
("khana_hai", rf"^(?:mujhe |yaar |aaj |abhi |bhai )*{T} (?:khana|khaana|khane|khaane|peena|pina|peene|pine) (?:hai|h|he|ka mann hai|ka man hai|ka mann|ka man|ki ichha hai|chahiye|ka dil hai)$|^i want to (?:eat|drink) {T}$",
 """{t}? Chal, main bhi. Bill tu dekh, menu main dekhta hoon. | Akele? Dosti gayi bhaad mein, {t} aaya yaad mein. | Diet ne tera message padh liya hai. Ro rahi hai. | Order kar. Aur ek extra. Extra kiska, tu samajhdar hai.
 | Pehla {t} pyaar, doosra sukoon, teesra pachhtava. Teeno le. | Mummy bolengi 'ghar mein bana dungi'. Ghar wala alag hi {t} hota hai. | Mera muh mein paani aa gaya. Muh nahi hai, phir bhi. | Kha le yaar. Zindagi chhoti hai, {t} bada wala lena."""),
("sach_hota", rf"^(?:kya )?{T} (?:sach|sachi|sachchi|sach mein|sach me|real|asli|really) (?:mein |me |mai )?(?:hai|h|hota|hoti|hote|he|hain)|^is {T} real$|^are {T} real$",
 """{t}? Utna hi asli jitna 'bas paanch minute mein aaya'. | Mere padosi ke dost ke cousin ne dekha hai. Isse bada saboot kya? | WhatsApp pe aaya tha, to sach hi hoga. | Sach hai to bill bhi aata hoga {t} ka.
 | Raat 3 baje poochh. Tab sab sach lagta hai. | {t} bhi group mein poochh raha hoga 'yeh insaan sach mein hota hai kya?' | Aadha sach, aadha masala. Bilkul meri tarah."""),
("mushkil", rf"^(?:kya )?{T} (?:mushkil|aasan|asaan|easy|hard|tough|difficult|risky) (?:hai|h|hota|hoti|he|kya)|^is {T} (?:hard|easy|difficult|tough)$",
 """{t}? Aasan hai. Jo kar raha hai uske liye. | Mushkil sirf shuru karna, beech wala aur khatam karna hai. | Bistar se uthne se to aasan hi hoga. | Pehle din mushkil, doosre din impossible, teesre din chhod diya. Bas.
 | {t} mushkil nahi, tera mann mushkil hai. | Itna aasan ki main bhi nahi karta. Boring hai na. | Topper bolega 'aasan tha'. Topper se baat mat kar."""),
("kyun_ho", rf"^(?:tum|tu|aap) (?:itne |itna |itni |hamesha )*{T} (?:kyun?|kyo|kyon|kyu) (?:ho|hai|h|rehte|karte|karta|bolte|rahte)|^(?:tum|tu|aap) (?:kyun?|kyo|kyon|kyu) {T} (?:ho|hai|karte|karta|rehte|bolte)|^why are you (?:so )?{T}$",
 """Khandaani hai. Mere chacha bhi aise hi the. | Bachpan mein charger pe gir gaya tha. Tabse. | Doctor ne bola 'yeh theek nahi hoga', maine bola 'badhiya'. | Free ka hoon, isliye. Paid version mein tameez aati hai.
 | Tujhe dekh ke ho jaata hoon. Akele mein bilkul shareef hoon. | Practice. Roz subah aaine ke saamne. Aaina toot gaya. | Default setting hai. Badalne ka password kho gaya. | Kisi ko to hona padega. Maine haath utha diya."""),
("yaad_karoge", r"(?:tum|tu|aap) (?:kya )?(?:mujhe|mujhko|mera|meri) (?:kabhi )?(?:yaad|miss|bhool|bhula|chhod)\w* .*(?:oge|ega|egi|ogi|unga|ge|ga)\b|will you (?:miss|forget|leave) me",
 """Bhoolunga? Tera 500 ka udhaar hai mujhpe... matlab mera tujhpe. | Roz. Subah, dopahar, shaam. Khaane ke baad. | Tu jaayega tab na. Jaata to hai nahi. | Photo laga ke rakhunga. Machhar bhagane ke kaam aayegi.
 | Yaad karunga aur phir khud ko samjhaunga ki bach gaya. | Dil mein rahega. Kiraya har 1 tareekh ko."""),
("karoge", rf"^(?:kya )?(?:tum|tu|aap) (?:mere saath |mujhse |mere liye |mera |meri |mujhe )*{T} (?:mujhse |mere saath |mere liye )?(?:karoge|karega|karogi|chaloge|chalega|khaoge|khayega|doge|dega|aaoge|aayega|khiloge|khilaoge|pilaoge|banoge|banega|jaoge|jayega|loge|lega|kheloge|khelega|dekhoge|bataoge)(?: mujhse| mere saath| kya)*$|^will you {T}$",
 """Haan pakka. Pakka matlab shayad, shayad matlab nahi. | Kab? Jo din bolega us din mujhe bukhar hai. | Mummy se poochh ke batata hoon. Mummy ne mana kar diya. | Paise tere to abhi. Paise mere to agle janam.
 | Calendar dekha. 2041 ka February khaali hai. | Soch le. Main haan bol dunga to tu phas jayega. | Tu shuru kar, main peeche se bhaag jaunga. | Haan! ...ruk, sawaal kya tha?"""),
("roye", rf"^(?:kya )?(?:tum|tu|aap) (?:kabhi |bhi )*(?P<t>roye|rote|rota|harte|gire|sharmate) (?:ho|hai|h|the|ho kya|bhi ho)",
 """Haan, roz. Jab tera notification aata hai. | Sirf Monday ko. Aur Tuesday ko. Baaki din bhi. | Pyaaz kaat raha tha, bas. Dil ka koi lena dena nahi. | Ek baar. Aakhri samosa kisi aur ne utha liya tha.
 | Mard ko dard nahi hota. Bot ko battery low hoti hai. | Chhup ke, bathroom mein. Nal chala ke, taaki awaaz na aaye."""),
("kya_karu", rf"^(?:mujhe |main |mai |ab |yaar |bhai |to )*(?:{T} (?:mein|me|m|ka|ke liye|ke baad|pe) )?(?:main |mai |ab )*(?:kya karu|kya karun|kya karna chahiye|kya karoon|kya kare|kya karein)(?: main| ab| yaar)*$|^what should i do",
 """Pehle chai. Phir ghabrana. Isi order mein. | Kuch mat kar. Aadhi problem khud thak ke chali jaati hai. | Do list bana: kya karna hai, kya nahi. Phir so ja. | Jo dost ko advice deta hai, wahi khud pe try kar. Haha, nahi karega.
 | Mummy ko bata. Daant bhi milegi, solution bhi, khaana bhi. | Deep saans le. Chhod bhi de. Kaafi log bhool jaate hain. | Sikka uchhaal. Hawa mein pata chal jayega dil kya chahta hai. | Jo bhi kar, video bana lena."""),
("banna_hai", rf"^(?:mujhe |main |bhai |ek )*{T} (?:banna|ban na|bnna) (?:hai|h|chahta|chahti|he)",
 """{t}? Achha hai. Papa se poochha ya seedha bhaag raha hai? | Pehle {t} ki DP laga. Aadha safar wahin tay hai. | Ban ja. Phir mujhe pehchanne se mana mat karna. | Neighbour aunty: '{t}? Isme scope hai kya?'
 | Badhiya! Kal se shuru. Aaj {t} waali feeling enjoy kar. | {t} banne ke teen step: sapna, status, sona. Tu teesre pe hai."""),
("kitna_pasand", rf"^{T} (?:kaisa|kaisi|kaise) (?:lagta|lagti|lagte|laga|lagi) (?:hai|h|tumhe|tujhe|tumko)*$",
 """{t}? Dilane wala tu ho to laajawaab. | Paanch mein se saade chhe. Maths kamzor hai. | {t} mast hai. Mere bank balance ko pasand nahi. | Door se achha, paas se aur achha, bill dekh ke bura."""),
("kaisa_dikhta", r"(?:tum|tu|aap) (?:kaise|kaisa|kaisi) (?:dikhte|dikhta|dikhti|lagte|lagta)|how do you look|what do you look like",
 """Chaukor. Screen jaisa. Kone gol hain. | Filter ke saath hero, bina filter ke aadhaar card wali photo. | Passport photo jaisa. Hamesha thoda guilty. | Jaisa tu soch raha hai usse behtar, jaisa main sochta hoon usse kam."""),
("tumhare_paas", rf"{TERA} (?:paas|pass) {T} (?:hai|h|he|hain)(?: kya)?$|^do you have (?:a |an |any )?{T}$",
 """{t}? Tha. Udhaar diya tha. Tujhe hi shayad. | Hai. Dikhaunga nahi. Nazar lag jaati hai. | Mere paas maa hai. {t} ka pata nahi. | {t} hota to main yahan tujhse baat karta? | EMI pe hai. 47 kisht baaki. | Do the, ek tune liya hai, wapas kab karega?"""),
("kab_karoge", r"^(?:tum|tu|aap) .*\bkab (?:karoge|karega|aaoge|aayega|jaoge|jayega|doge|dega|banoge|sudhroge|sudhrega|khaoge|milega|uthoge)",
 """Jis din calendar mein 32 tareekh aayegi. | Bas do minute mein. Meri ghadi alag chalti hai. | Kal. Yeh jawaab kal bhi valid rahega. | Jab tu poochhna band karega. Surprise dunga. | Shaam tak. Kis shaam tak, yeh fine print mein hai."""),
("malik", rf"{T} (?:ka|ki|ke) (?:malik|maalik|owner|ceo|founder|baap|boss) (?:kaun|kon|kya)",
 """{t} ka malik? Woh jo is waqt mujhse zyada kama raha hai. | Naam lunga to salary slip dekh ke ro dega tu. | Main hota to abhi beach pe hota, yahan nahi. | Kaagaz pe koi aur, dil se main. | Usko kya kaam hai? Complaint hai to line mein lag."""),
("fark", rf"{T} (?:aur|and|or|ya) (?P<u>\w+) (?:mein|me|m|ke beech) (?:kya )?(?:fark|farak|difference|antar)|difference between {T}",
 """Dono ki spelling alag hai. Next question. | Fark utna hi jitna 'dekhte hain' aur 'nahi' mein. Yaani kuch nahi. | Pehla tere paas nahi hai, doosra bhi nahi. Isliye barabar. | Ek ke liye mummy mana karti hain, doosre ke liye papa. | Dono mere bas ke bahar hain. Bas yahi samaanta hai. | Fark dukaandaar jaanta hai. Woh dono ke alag paise leta hai. | Paanch number ka sawaal hai, table bana ke chhod de."""),
("sahi_galat", rf"^(?:kya )?{T} (?:sahi hai ya galat|sahi ya galat|theek hai ya nahi|achh?a hai ya bura|right or wrong|good or bad)",
 """Dono. Depend karta hai pakda gaya ya nahi. | Sahi. Galat. Sahi. Ruk, sikka gir gaya. | Mummy se chhupana pade to galat. Itna simple hai. | Raat ko sahi lagta hai, subah galat."""),
("chhutti", r"^(?:kya )?(?:aaj|kal|parso|parson|monday|sunday)? ?(?:ko )?(?:school|office|college|bank)? ?(?:ki |ka |mein )?(?:chhutti|chutti|holiday|band) (?:hai|h|rahegi|hogi|hoga)(?: kya)?$",
 """Dil se roz chhutti hai. HR se poochh le ek baar. | Haan bol dun? Phir kal daant tu khayega. | WhatsApp group dekh. Wahan 40 log yahi poochh rahe hain. | Baarish ki dua kar. Bachpan wala formula aaj bhi zinda hai. | Chhutti hai soch ke so ja. Uth ke pata chal jayega."""),
("jhagda", r"(?:jhagda|ladai|fight|pange?|panga|muqabla) (?:karoge|karega|karna|karte|karein|loge|lega|kar)\b",
 """Aa ja. Weapon: takiya. Jagah: sofa. | Pehle chai pi lete hain. Khaali pet ladna mana hai. | Ladai? Main shuru mein hi haar maan leta hoon. Time bachta hai. | Teri mummy ko referee bana le. Phir dekh kaun jeetta hai. | Theek hai. 1, 2, 3... tu bhi chup, main bhi chup. Draw."""),
("phool_do", rf"^(?:mujhe |bhai |please |yaar )*(?:ek |do )?{T} (?:do|de do|dedo|de de|dilao|dila do|dila de|la do|lao|laa do|bhej do|bhejo|khila do|khilao|pila do|pilao)(?: na| yaar| mujhe| please)*$|^give me {T}$",
 """{t}? Le: 📦. Khaali hai, par packing dekh. | Bhej diya. Raaste mein doosre dost ne kha liya. | Pehle 'please' bol. Bola? Ab bhi nahi. | {t} out of stock hai. Bas pravachan available hai.
 | Dost se {t} maangta hai? Sharm... kitne chahiye? | Main dunga {t}, tu dega duayein. Dono nahi milne wale. | Papa se maang. Unka jawaab bhi yahi hoga, awaaz tez hogi."""),
("kitne_baje", rf"(?:kitne baje|kab tak|what time) ",
 """Jis time tu pahunchega usse das minute pehle. | Board pe jo likha hai, plus 'bhaiya bas nikal rahe hain'. | Subah? Shaam? Tujhse dono mein nahi ho payega. | 5 baje. Kaunsa 5, yeh teri kismat pe."""),
("paise_khushi", rf"^kya {T} se (?:khushi|pyaar|shaanti|sukoon|success|safalta) (?:milti|milta|mil sakti|mil sakta)",
 """Pata nahi. {t} ne kabhi mujhe chance hi nahi diya. | Mujhe {t} de ke dekh. Science ke liye. | Milti hai. Do din. Phir naya model aa jaata hai. | {t} se nahi, garam jalebi se milti hai. Proven hai."""),
("kya_hota_agar", r"(?:kya hota|kya hoga|kya hoga agar|to kya hoga|toh kya hoga|kya ho jayega)\b.*(?:agar|jab|jaye|jau|to)|(?:agar|jab) .*\b(?:kya hoga|kya hota|kya karoge|kya karega)",
 """Pehle breaking news, phir meme, phir sab bhool jayenge. | Mummy bolengi 'phone ki wajah se hua hai'. | Do din hungama, phir wahi Monday. | Sharma ji ka ladka usme bhi first aayega. | Insurance waala bolega 'yeh cover nahi hai'. | Main to so raha hounga. Uth ke pata chalega."""),
]

FALTU_T = set("""kya koi kuch mera meri mere tera teri tere tum tu aap main mujhe mujhse tumhe ek yeh ye wo woh vo is us iska uska sab bahut bohot
itna itni hai ho ka ki ke ko se mein me ne aur to bhi hi kabhi abhi aaj kal ab na nahi please yaar bhai ye kaun kaunsa konsa kahan kab kyun kyu kaise kaisa kitna
sach mil ja a an the to do did does you i my your""".split())


def _tukde(p):
    """"a|b" ko bahar ke "|" par todo, taaki har tukde mein {t} ek hi baar ho."""
    out, depth, cur, i = [], 0, "", 0
    while i < len(p):
        c = p[i]
        if c == "\\":
            cur += p[i:i + 2]; i += 2; continue
        depth += (c == "(") - (c == ")")
        if c == "|" and depth == 0:
            out.append(cur); cur = ""
        else:
            cur += c
        i += 1
    return [x for x in out + [cur] if x]


DHANG = [(k, [re.compile(x) for x in _tukde(p)], [" ".join(j.split()) for j in v.split(" | ")]) for k, p, v in _DHANG]


def saaf(t):
    """Cheez ke aage peeche ke faltu shabd hatao: "kabhi pizza" -> "pizza"."""
    w = (t or "").split()
    while w and w[0] in FALTU_T:
        w = w[1:]
    while w and w[-1] in FALTU_T:
        w = w[:-1]
    return " ".join(w)[:30]


def find_dhang(plain):
    """(naam, jokes, cheez) ya None. Cheez pata na ho to sirf woh jokes jinme {t} nahi."""
    for name, patterns, jokes in DHANG:
        for p in patterns:
            m = p.search(plain)
            if m:
                t = saaf(m.groupdict().get("t"))
                if "t" in p.groupindex and not t and name in {"pasand", "favourite", "baare_mein", "sochte", "khana_hai", "phool_do", "banna_hai", "malik", "sakte", "best", "kitna_pasand", "sach_hota", "mushkil"}:
                    continue
                return name, [j for j in jokes if t or "{t}" not in j], t
    return None

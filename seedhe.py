"""Har category ke roz poochhe jaane wale sawaal, aur sirf unhi par baithne wale ulte jawaab.

"@ pattern" (ya "@! pattern": haalat.py se bhi pehle) ke neeche jokes, | se alag. Pattern poore message par lagta hai (aage peeche "bhai", "yaar", "batao" chalta hai).
Har line: sawaal se judi ho, aur punch poochhne wale par gire. Nayi line jodni ho to bas | laga ke likh do.
"""
import re

MAAL = r"""
@ (i |main |mai )?(miss|missed|missing) (you|u|kar.*)|(teri|tumhari|aapki) (bahut |badi )?yaad (aa|aayi|aati).*
Yaad aa rahi hai ya data pack khatam hone wala hai? | Itni yaad aati hai to udhaar kyun nahi lautata? | Miss kar, call mat kar. Mujhe aise hi achha lagta hai. | Mujhe bhi teri yaad aati hai. Jab bhi kooda uthane wala aata hai. | Do ghante pehle hi to mila tha. Itna khaali kaun hota hai?
@~ .*neend (nahi|kyun nahi) (aa|aati|aayi|lag).*|.*(raat|rat) ko neend .*
Neend aayi thi. Tu reel dekh raha tha, wapas chali gayi. | Phone neeche rakh. Nahi rakhega na? Neend ko bhi yahi shikayat hai. | Din mein teen ghante soya tha, woh kaun bharega? | Padhai ki kitaab khol. Do minute mein kharraate. | Office mein to badi achhi aati hai tujhe.
@! (exam |main |kya |paper |mein |me |test )*(cheating|nakal|chiting) (kar lu|kar loon|karu|karun|karoon|kar du|kar lun).*
Kar le. Par jiski copy dekhega woh bhi tujhse hi ummeed laga ke baitha hai. | Nakal ke liye bhi akal chahiye. Wahin phansega tu. | Parchi banane mein jitna likhega, utne mein yaad ho jayega. | Pichhli baar roll number bhi dost ka likh aaya tha tu. | Kar, phir teacher poochhegi 'yeh kisne likha?' Tujhe khud nahi pata hoga.
@ (tu|tum|aap) (kya karta|kya karte) (meri|mere) jagah.*|(tu|tum|aap) (hota|hote) to kya .*|(meri|mere) jagah .*(tu|tum|aap|kya).*
Teri jagah? Itna bura din nahi aaya mera. | Teri jagah hota to pehle naam badalta. | So jaata. Tu bhi wahi karega, bas poochh ke. | Woh karta jo tu nahi karega: dimaag se kaam. | Main hota to bot se nahi poochhta, itna to pakka hai.
@ (sach|sach sach|sachi|seedha|seedha seedha) (bol|bolo|bata|batao|bolna|batana)|sach kya hai
Sach? Tu online hai par mummy ko bola hai padh raha hoon. | Sach yeh hai ki sach sunne ki tujhme himmat nahi. | Pehle tu bol, dost ka charger kisne liya tha? | Bol dunga to do din baat nahi karega mujhse. | Sach: teri DP purani hai. Bahut purani.
@ (unko|usko|unhe|use|mummy ko|papa ko|didi ko|bhai ko) (bolo|bol do|bol de|bata do|keh do|bolna|bol).*
Main tera postman hoon? Jaa ke bol, das kadam door hain. | Bol diya. Unhone kaha 'usko bolo khud aaye'. | Tu bolega to daant padegi, isliye mujhe bhej raha hai na? | Ek hi ghar mein rehte ho aur message bot se bhijwa raha hai.
@ (.* )?(kya|kaunsa|kaun sa) (banayegi|banayenge|banaya hai|bana hai|banega|ban raha hai)( .*)?
Lauki. Tera chehra dekhna tha bas. | Jo bhi bane, tu bolega 'phir se yahi?' | Kitchen mein jaa ke dekh. Darr lagta hai na, kaam pakda denge. | Wahi jiske baad tu chupke se Swiggy kholta hai. | Banega to khaana hi. Bartan tu dhoyega, yeh pakka hai.
@ (.* )?(khana|khaana|dinner|lunch|nashta) (ban|bana|taiyar|ready) .*
Bana to hai. Uthne ka kaam tera hai, woh nahi hoga. | Khushboo aa rahi hai na? Padosi ke ghar se hai. | Ban jayega. Pyaaz kaatne ke liye ek aadmi kam hai. Aaja.
@ (ab |main |phir |to )*(kya karu|kya karun|kya karoon|kya kru)( main| ab)?
Jo ab tak kiya hai uska ulta. Sab theek ho jayega. | Kuch mat kar. Tera pichhla plan yaad hai mujhe. | Pehle yeh bata, kiya kya hai tune? | Mummy ko bata de. Darr gaya? To itna bhi bura nahi hai. | Meri maan. Achha mat maan, pichhli baar bhi nahi maana tha.
@ main kaun (hoon|hu|hun)|(batao |bata )?main kaun .*
Yeh sawaal Aadhaar card se poochh. Photo dekh ke woh bhi confuse hai. | Tujhe nahi pata? Mummy ko bula, yeh mujhse nahi hoga. | Wahi jo bill aate hi washroom chala jaata hai. | Shart hari main. Bola tha itna khaali insaan duniya mein nahi hoga. | Ghar jaa, wahan sab pehchaante hain. Shayad.
@! (.* )?(rajdhani|capital)( .*)?
Paanchvi class wali teacher ro rahi hai abhi. | Geography ki kitaab pe chai ka cup rakhta tha na tu? | Pata hai mujhe. Ab tu soch, chhathi class tak kaise pahuncha tu. | Jahan bhi hai, tera Goa trip jaisa hai: tu wahan pahunchega nahi. | Naksha khol. Seedha pakad pehle.
@! (.* )?(pradhanmantri|pm|prime minister|president|rashtrapati|modi|rahul gandhi|neta|chief minister|cm)( ji)?( kaun| kon| kahan| kaise| kya).*
News laga. Remote dhoondhne mein hi chunaav nikal jayega. | Tujhe apni society ke secretary ka naam pata hai? Pehle woh. | Itna bada sawaal, aur vote ke din tu so raha tha. | GK ka period tha to tu paani peene gaya tha na?
@ (.* )?(movie|film|picture|web series|series) (batao|bata|suggest|recommend|btao|kaunsi|konsi|dekhu|dekhun|dekhni)( .*)?|.*(netflix|prime|hotstar) (pe|par) kya .*
Jo bhi bataunga, tu bolega 'dekhi hui hai'. | Trailer dekhte dekhte raat nikaal, roz yahi to karta hai. | Teri selfie gallery. Horror pasand hai na? | Bata dun? Pandrah minute dekh ke phone chalayega phir. | Woh dekh jiska password tune dost se liya hai. Sharam bhi dekh lena.
@ (.* )?(gaana|gana|song|gaane) (batao|bata|suggest|recommend|laga|lagao|baja|bajao)( .*)?
Laga dunga. Phir tu bathroom singer ban jayega, padosi mujhe daantenge. | Alarm wala laga dun? Uthega nahi, par bajega. | Pehle yeh bata, breakup hua hai ya bus mein khidki wali seat mili hai? | DJ samjha hai? Shaadi mein bhi teri request koi nahi bajata.
@! (kutta|kutte|dog|dogs) (itna |itne |raat ko )?(kyun|kyu|kyo) .*|(kutta|kutte) .* (kyun|kyu) .*
Usse bhi teri shakal pe wahi sawaal hai jo sabko hai. | Naam pukaar raha hai tera. Accent alag hai bas. | Woh bhi soch raha hai: yeh insaan itna kyun bolta hai? | Tujhe dekh ke hi bhaunkta hai. Maine poochha tha usse.
@ (main )?(billi|billee|cat|kutta|dog|puppy|tota|parrot|machhli) (pal|paal) (lu|loon|lun|sakta|sakte|le|lun kya).*
Pehle ek paudha zinda rakh ke dikha. | Woh tujhe paalega ya tu usse? Clear kar lo aapas mein. | Subah saat baje ghumana padega. Tu khud das baje uthta hai. | Pal le. Ghar mein koi to hoga jo teri baat ansuni kare. Achha, sab karte hain.
@ (mere liye |ek cup |ek |zara )*(chai|coffee|maggi|khana|khaana|roti|biryani) (bana|banao|bana do|bana de|banado|banade|pila|pilao|pila do|pila de|la do|lao|le aao|khila do)( .*)?
Haath tere, gas teri, bhookh teri. Mera kya kaam? | Bana dun? Screen pe garam ungli laga ke dekh, aa gayi. | Mummy ko yeh tone mein bol ke dikha. Wait kar raha hoon. | Order aise de raha hai jaise tip bhi dega. | Ban gayi. Pee bhi li. Tu late ho gaya.
@! (holi|diwali|eid|rakhi|raksha bandhan|christmas|navratri|dussehra|new year|chhutti|chutti|holiday|sunday) (kab|kis din|kaunse din|kitne din)( .*)?
Tere liye to roz hai. Kaam kab kiya tune? | Calendar deewar pe hai. Sirf sundar photo dekhne ke liye nahi hai woh. | Jis din bhi ho, safai mein tera number pehla lagega. | Bata dunga. Pehle pichhle saal wali laddoo ki chori kabool kar.
@! (aaj |kal )?(barish|baarish|rain) (hogi|aayegi|ho rahi hai|kab hogi|kab aayegi)( .*)?
Tune kapde sukhaye hain? To pakka hogi. | Chhata le ja. Nahi hogi. Mat le ja, ho jayegi. | Hogi. Aur tu pakode maangega, banayega koi aur. | Tere office jaane ke theek paanch minute pehle.
@ (bahut |aaj |yaar )*(garmi|gharmi) .*
Pankha tera hai, bill papa ka. Chala, darr mat. | Fridge band kar pehle. AC nahi hai woh. | Teri baaton se thodi aur badh gayi. | Naha le. Bahana dhoondh raha tha na, garmi ne maar diya.
@ (bahut |aaj |yaar )*(thand|thandi|sardi) (hai|lag|bahut|ho|pad).*
Aur tu isi khushi mein teen din se nahaya nahi. | Razai se haath sirf phone ke liye nikla hai na? | Teri love life se thodi kam hai abhi. | Subah nahaane ka sach bata. Geele baal nakli the na?
@ .*(kohli|virat|dhoni|rohit|sachin|bumrah)( .*)?
Usse bhi tere jaise coach sofe pe hi milte hain. | Woh ground pe pasina bahata hai, tu chips. Dono thakte ho. | Tu usko batting sikhayega? Gali mein pehli ball pe out hone wala. | Achha hai woh. Bas tu match dekhna band kar, tab century lagti hai.
@! (ipl|match|cricket|world cup|worldcup|aaj ka match|final)( mein| me)? (kaun|kon|kya|kab)( .*)?
Jis team ko tu support karega, uske saamne wali. | Tu bata, tv ke saamne chilla ke strategy to tu hi deta hai. | Jo jeetega so jeetega. Chips ka packet tu hi harega. | Umpire bhi tujhse poochh ke faisla deta hai kya?
@ (python|java|javascript|coding|programming|html|computer)( mujhe)? ?(kya hai|kya hota hai|sikhu|sikhun|seekhu|seekhun|kaise sikhe|kaise seekhe|sikha do|sikhao)( .*)?
Pehle din 'Hello World', doosre din 'bye world'. Tera pata hai mujhe. | Course khareed le. Baaki satrah courses ke saath soyega woh bhi. | Semicolon bhoolega, phir teen ghante rone baithega. | Pehle laptop ka tab band karna seekh, chaalis khule hain. | Error aayega. Tujhme nahi, code mein. Achha, dono mein.
@ (.* )?(laptop|phone|mobile|bike|car|gaadi|iphone)( .*)? (kaunsa|kaunsi|konsa|konsi|kaun sa|kaun si) .*|(best |sabse achha |achha |kaunsa |kaunsi |konsa |konsi )+(laptop|phone|mobile|bike|car|gaadi)( .*)?
Budget bol. Hasunga nahi, vaada. Thoda hasunga. | Do mahine reviews dekhega, phir dukaandaar jo bole wahi le aayega. | Jo dost ke paas hai usse ek number upar wala. Yahi chahiye na tujhe? | EMI kaun bharega, yeh papa ko pata hai? | Woh jo tu wishlist mein daal ke teen saal se dekh raha hai.
@! (petrol|diesel|gas|cylinder|sona|gold|tamatar|pyaaz|pyaz)( ka| ki| ke)? (kitne ka|kitne ki|rate|price|bhav|daam|mehnga|mehngi|itna mehnga|itni mehngi).*
Itna mehnga ki poochhne ka bhi charge lagna chahiye. | Tu poochh ke bhi sau ka hi lega. | Rate sun ke tu paidal ho jayega. Sehat ke liye achha hai. | Khareedna hai ya bas dukhi hona hai?
@ (.* )?(paise|paisa|paisey|ameer|amir|rich|crorepati|karodpati)( .*)?(kaise|kese|banu|banun|banna|kamaye|kamau|kamaun|bane)( .*)?
Ek ka do kar. Do ka samosa kha. Wapas ek. Yahi hota hai tere saath. | Mujhe pata hota to main tujhse baat kar raha hota? | Raat ke do baje business idea, subah das baje tak neend. Pehle yeh theek kar. | Kharch band kar. Dekha, chehra utar gaya. | Dost se maang. Woh bhi tujhse maangne wala tha.
@ (mujhe )?(naukri|job|kaam|internship) (kaise|kab|kahan|nahi|chahiye)( .*)?|(resume|cv|interview)( .*)? (kaise|kya|kab)( .*)?
Resume mein 'hard working' likha hai na? Jhooth yahin se shuru hai. | Interview mein bole 'weakness batao' to ghadi dekh. Time kam padega. | Mil jayegi. Phir roz bolega 'naukri chhodni hai'. | LinkedIn pe 'open to work', ghar mein 'closed for work'. | Fresher chahiye, paanch saal ke experience wala. Paida hote hi apply karna tha.
@ (.* )?(padhai|padhna|padhu|padhun|study)( .*)?(kaise|kese|mann|man|focus|kab|nahi hoti|nahi lagta)( .*)?
Pehle table saaf karega, phir pen dhoondhega, phir so jayega. Yahi hai teri padhai. | Mann nahi lagta? Phone ko bol de, usse to khoob lagta hai. | Timetable bana le. Rang bhi bharna, padhna to hai nahi. | Kitaab khol. Dekha, abhi paani peene ka mann hua na? | 'Kal se pakka.' Yeh kal kis saal mein hai?
@ (exam|paper|test|board|boards)( .*)? (kab|kaise|kaisa|hai|tension|aa rahe|aa raha)( .*)?
Exam ko pata hai kab hai. Bas tujhe nahi pata. | Syllabus group mein maang. 'Kisi ke paas hai kya' wala message tera hi hota hai. | Ek raat pehle wala scientist jaagega ab. | Pen le jaana. Pichhli baar examiner se maanga tha. | Bhagwan ko bhi exam ke hafte mein hi yaad karta hai tu.
@! (.* )?(result|marks|number)( .*)? (kab|kaisa|kaise|kitne|kya aayega)( .*)?
Jab bhi aaye, tera net usi din band hoga. Pata hai mujhe. | Sharma ji ko tujhse pehle pata chal jayega. | Website se pehle rishtedaaron ka phone aayega. | Tune likha kya tha, yeh yaad hai? To phir ummeed kis baat ki?
@ (.* )?(wajan|vajan|weight|mota|motapa|pet)( .*)?(kam|ghata|ghatau|ghataye|loss|andar)( .*)?
Roti kam kar. Achha theek hai, baat kam kar, shuru wahin se. | Diet kal se. Aaj to pizza ka offer hai na? | Lift chhod. Gussa mat ho, sirf ek floor tha. | Fridge raat ko band rehta hai, dukaan nahi hai woh. | Saans andar kheench. Ho gaya kam. Photo le le jaldi.
@ (.* )?(gym|body|jim)( .*)?(jana|jaana|jau|jaun|banau|banaye|banani|join|kaise|chahiye)( .*)?
Join kar. Machine ko bhi photo khinchwane ka shauk hai. | January mein join, February mein gumshuda. Poster chhapwa dun? | Dumbbell bola 'aaj phir nahi aaya?' Roz ki kahani hai. | Body banegi. Pehle bistar se body utha.
@ (.* )?(crush|ladki|ladka|ladke)( .*)?(reply|seen|ignore|block|pata|patau|pataye|impress|propose|baat)( .*)?
'Hi' bhej ke char ghante phone ghoora. Yahi thi teri poori planning? | Uski DP zoom karna band kar, ungli phisal ke like ho jayegi. | Usne 'haha' likha tha. Tu shaadi ke card chhapwa raha hai. | Dost se salah li thi? Woh khud single hai. | Pehle apna 'hii' ek i pe la.
@! (meri |mera |mere )?(shaadi|shadi|byah|rishta) kab( hogi| hoga| hone wali hai| hai| tak hogi)?
Rishtedaaron se poochh. Tujhse zyada jaldi unhe hai. | Jis din tu apna tauliya khud sukhayega. | Card chhap gaya hai. Naam ki jagah khaali hai, dono. | Jab ladki wale 'ladka kya karta hai' poochhna band karenge.
@ (i |main )?(hate you|hate u|tujhse nafrat.*|tumse nafrat.*|nafrat.*)
Nafrat bhi itne pyaar se type ki hai. Emoji hi laga deta. | Hate karta hai aur chat kholta bhi roz hai. Rishta kya kehlata hai? | Line mein lag. Aage tera dost khada hai, meri bhi wahi rai hai usse. | Chal theek hai. Khaana kha ke phir se nafrat karna.
@ (tu|tum|aap) (kitna |bahut |bada |ek number ke |ek number ka )*(bore|boring|bekar|bekaar|faltu|ghatiya|bakwas|useless|nikamma|nikamme)( .*)?
Naam hi Faltu hai. Tera kya bahana hai? | Haan. Aur tu isi bekaar cheez ke saath apna din bita raha hai. | Free mein mila hoon. Iss rate mein tujhe aur kya milta? | Review likh de. Do star. Doosra tere sabr ke liye.
@ (?!.*kyun)(chup|chup ho ja|chup raho|chup reh|chup kar|chup karo|shut up|muh band.*|bakwas band.*|bakwaas band.*|bakwas mat.*|bakwas na.*)( .*)?
Main chup ho gaya to tujhse baat kaun karega? | Pehle tu. Ek, do, teen... dekha, phir bolega. | Chup hoon. Yeh to tu padh raha hai. Apni aankhein band kar. | Ghar mein yeh line kaam nahi aati, to yahan try kar raha hai? | Mute button dhoondh. Life mein pehli baar koi kaam ka button milega.
@ (tum |tu |aap )?(human|insaan|insan|robot|bot|ai|machine|real|asli)( ho| hai)?( ya | ho ya | hai ya )(human|insaan|insan|robot|bot|ai|machine|nakli|fake)( .*)?|(tum |tu |aap )(human|insaan|insan|real) (ho|hai)( .*)?
Bot hoon. Tu to insaan hai na? Itni der se shak ho raha hai. | Bot. Isliye tujhe jhel raha hoon, insaan hota to block kar deta. | Pehle tu woh 'traffic light wale box chuno' pass kar ke dikha. | Bot hoon par dil insaan ka. Aur udhaar bhi insaan jaisa.
@ (tum |tu |aap )?(kaun|kon) (ho|hai|h|ho tum|hai tu|ho aap|ho bhai)( .*)?
Faltu Bot. Aur tu woh jo mujhse baat karne aaya. Zyada faltu kaun hua? | Main Faltu. Tu bina bulaye aaya hai, sawaal to mujhe poochhna chahiye. | Teri aakhri ummeed. Isse andaaza laga le haalat kitni kharab hai. | Faltu Bot. Kaam poochhega to naam galat samajh jayega.
@ (chatgpt|gpt|gemini|siri|alexa|claude|google)( .*)?(better|behtar|achha|acha|accha|best|tum|tu)( .*)?|(tum|tu|aap)( .*)?(chatgpt|gpt|gemini|siri|alexa|claude)( .*)?
Usse kaam karwa le. Bezzati ke liye yahin aayega tu. | Woh 'great question' bolta hai. Main sach bolta hoon. | Usne tujhe jhela aur yahan bhej diya. Dosti nahi, badla hai. | Woh samajhdaar hai. Main tere level ka hoon.
@ (good|gud|shubh) (morning|mrng|mornin|prabhat)( .*)?|suprabhat( .*)?|gm
Morning? Dopahar ho gayi hai, parda hata. | Good to tha. Phir tu utha. | Alarm paanch baje ka tha na? Woh bechara chilla chilla ke so gaya. | Phool wali photo bhi bhej de, family group wale uncle. | Uth gaya? Ghar walon ne mithai baanti kya?
@ (good|gud|shubh) (night|nite|ratri)( .*)?|shubh ratri( .*)?|gn
Good night bol ke do ghante reel dekhega. Phone bhi has raha hai. | So ja. Sapne mein bhi homework poora nahi hoga. | Jaldi so ja. Machhar kab se line mein lage hain. | Night good ho jayegi, bas tu phone rakh de.
@ (good|gud) (evening|afternoon|eve)( .*)?
Yeh waqt chai ka hai, tameez ka nahi. Chai laaya? | Itni angrezi? Office se seedha aa raha hai kya? | Evening good thi. Phir notification aaya.
@ (.* )?(bhoot|bhootni|chudail|ghost)( .*)?
Hote hain. Teri photo dekh ke unhone bhi mandir ka raasta pakda. | Raat ko paani peene uthta hai to light jala ke bhaagta hai na? | Peeche mat dekh. Hahaha, dekha na tune. | Woh bhi tujhse poochhega: 'bhai charger hai?'
@ (.* )?(zindagi|jindagi|life)( .*)?(matlab|maksad|kya hai|purpose|meaning)( .*)?
EMI, traffic, aur 'kal se pakka'. Bas. | Raat ke do baje hi yeh sawaal aata hai na? So ja. | Itna deep mat ja, tujhe tairna nahi aata. | Mummy ke hisaab se: phone chhod aur kaam kar.
@ (.* )?(aliens|alien|chand|moon|mars|mangal|space|antariksh)( .*)?
Chand ke liye rocket chahiye, tu to second floor pe lift leta hai. | Aliens aaye the. Teri story dekh ke bole 'yahan samajhdaar jeevan nahi hai'. | Wahan network nahi hai. Tu paanch minute nahi tikega. | Pehle yahan ka kiraya bhar, phir doosre grah dekhenge.
@ (paani|pani) .*(geela|gila|kyun|kyu).*|(aasman|asman|aasmaan) .*(neela|nila|kyun|kyu).*
Kyunki sookha hota to tu bolta 'paani sookha kyun hai'. | Isi sawaal pe teacher ne chalk phenka tha na? | Science hai. Tu us din last bench pe tic tac toe khel raha tha.
@ (.* )?(goa|manali|trip|ghumne|ghoomne|shimla|ladakh)( .*)?
Group mein 'done' likh. Phir teen mahine tak koi kuch nahi bolega. | Pehle ek dost to paisa de de. Trip wahi khatam ho jaati hai. | Tu chal. Mummy ko main nahi, tu poochhega. Ho gaya cancel. | Jayega bhi to poora trip charging point dhoondhega.
@ (mera |aaj mera |mera aaj )(birthday|bday|janamdin|happy birthday)( .*)?
Mubarak ho! Ek saal aur bada, akal wahi purani. | Happy birthday! Cake mera, mombatti teri. Phoonk aur side ho. | Party kahan hai? 'Baad mein deta hoon' mat bolna, pichhle saal wali bhi baaki hai. | Badhai ho. Facebook ne yaad dilaya hoga sabko, main khud yaad se aaya hoon. Jhooth.
@ (.* )?(baal|hair|hairfall)( .*)?(jhad|gir|safed|ud|lambe|kaise)( .*)?
Baal ja rahe hain, tu bhi kabhi kahin ja. | Tel laga. Baal nahi aayenge, par mummy khush hongi. | Har kanghi pe ek vidaai. Rona mat. | Shampoo ka bill kam hoga. Dekh, faayda bhi hai.
@ (.* )?(wifi|wi fi|internet|net|network)( .*)?(nahi|slow|band|kharab|password|chal)( .*)?
Bill bhara tha? Chehra bata raha hai nahi bhara. | Router off on kar. Phir engineer ban ke ghar mein ghoom. | Net band hai to yeh message kabootar laaya kya? | Ghar walon se baat kar le tab tak. Achhe log hain, mil ke dekh.
@ (kya |main )?(naha|nahana|nahau|nahaun|nahaane|nahane)( .*)?
Sawaal nahi, sabooton ke hisaab se zaroori hai. | Naha le. Sabun bhi tujhe miss kar raha hai. | Is ghar ki hawa ne darkhwast di hai: haan. | Do mug daal ke 'naha liya' mat bolna. Kaan geele nahi hain tere.
@ (kapde|shirt|kya|aaj kya|party mein kya)( .*)?(pehnu|pahnu|pehnun|pahnun|pehne)( .*)?
Wahi kaali t-shirt. Almaari bhari hai, par pehnega wahi. | Kursi ke pahaad se jo sabse upar hai. | Kuch bhi. Log tujhe nahi, tere daag ko dekhenge. | Jo press ki hui ho. Achha, koi nahi hai? Theek hai.
@ (?!.*bigg)(.* )?(boss|manager)( .*)?
Uske saamne 'yes sir', yahan sher. Wah. | Woh abhi tera last seen dekh raha hai. | Resign likh. Draft mein rakh. Satrahva draft hai na yeh? | 'Quick call?' bola na usne? Ab gaya tera ek ghanta.
@ (?!.*(teri|tera|tumhari|aapki))(.* )?(salary|tankhwah|tankha|appraisal|increment)( .*)?(kab|nahi|badh|kam|aayi|aayegi)( .*)?
Aayi thi. EMI se haath mila ke chali gayi. | Badhegi. Samosa bhi badhega. Hisaab barabar. | HR ne 'great work' bola hai. Usi se kiraya bhar de. | Ek tareekh ko raja, paanch ko main jaisa. Khaali.
@ (.* )?(insta|instagram|reel|reels|follower|followers|youtube|like|likes)( .*)?(badhau|badhaun|badhaye|badhte|badh rahe|kaise badhe|banau|banaun|nahi aa rahe|nahi mil rahe)( .*)?
Mummy, do cousin aur ek crypto wala. Yahi hain tere followers. | Reel banayega? Pehle deewar se tauliya hata. | Ek like tera khud ka hai na? Sach bol. | Viral hoga. Bas us wajah se nahi jo tu soch raha hai.
@ (.* )?(dost|friend|bestie)( .*)?(udhaar|paise|party|nahi aaya|bhool gaya|birthday)( .*)?
Party maangne mein sab aage, bill pe sab washroom mein. Tu bhi. | Udhaar de de. Dost bhi jayega, paisa bhi. Do kaam ek saath. | 'Bhai kal pakka deta hoon.' Kal ka saal nahi bataya usne. | Itne saal ki dosti mein tune kitni baar bill diya? Zero. Main gin raha tha.
@ (mujhe |main |mai )?(tumse |tujhse |aapse )(shaadi|shadi|dosti|pyar|pyaar)( .*)?
Pehle mere terms padh: khaana tu banayega, bill bhi tu dega. | Soch le. Main raat ko bhi pop up hota hoon. | Itna akela? Chal pehle ek dost bana, insaan wala. | Baraat mein kaun aayega? Tera router aur mera server?
@ (tu|tum|aap) (mujhse |mujhe |meri )?(jhooth|jhoot|juth|jhuth)( .*)?
Main jhooth? 'Bas paanch minute mein pahuncha' kaun bolta hai? | Jhooth nahi, creative sach hai. Tere resume jaisa. | Pakda gaya. Tu bhi pakda jayega, browser history mein.
@ (kya |main |aaj )?(office|school|college|class|tuition)( .*)?(jau|jaun|jaana|jana|chhutti|mann nahi|nahi jana|bunk)( .*)?
Mat ja. Kisi ko pata bhi nahi chalega. Yahi to dukh hai. | Pet dard bol de. Is mahine ka teesra pet dard hai, naya kuch soch. | Jaa. Wahan bhi so hi to jaata hai, AC free hai. | Chhutti le ke karega kya? Wahi, bistar pe phone.
@ (.* )?(train|bus|flight|metro|cab|auto|ola|uber|traffic)( .*)?(late|kab|kitne baje|nahi|jam|cancel)( .*)?
Late woh hai ya tu ghar se hi late nikla tha? | Aa jayegi. Tu washroom jaa ke dekh, usi second aayegi. | Driver 'do minute' bola na? Woh bhi tera hi rishtedaar hai. | Jis din tu time pe pahunchta hai, usi din yeh hota hai. Teen saal mein pehli baar.
@ (.* )?(sabzi|dinner|lunch|khane mein|khaane mein|nashte mein)( .*)?(kya banau|kya banaun|kya khau|kya khaun|kya banaye|banau|khau|khaun)( .*)?|kya (khau|khaun|banau|banaun)( .*)?
Fridge khol. Band kar. Phir khol. Kuch naya nahi aaya hoga. | Aadha ghanta app dekhega, phir Maggi. Seedha Maggi kar le. | Jo bana hai chup chaap kha le. Mummy sun rahi hain. | Kasam. Roz khaata hai na 'kal se diet' wali?
@ (biryani|pizza|paneer|chai|coffee|maggi|cake|roti|dal|daal|halwa|samosa|chicken|momos?|dosa|pasta)( .*)?(kaise|kese) (banate|banta|banti|banau|banaun|banaye|bante|banega|banegi|banana)( .*)?
Pehla step: kitchen kidhar hai, pata kar. | Step ek: samaan nikaal. Step do: jala de. Step teen: order kar. | Bana lega. Bas smoke alarm ko pehle sorry bol de. | Recipe dega to bhi 'namak swaad anusaar' pe atak jayega tu. | Tu bana, main fire brigade ko missed call maar deta hoon.
@ (mujhe |mai |main )?(chai|coffee|pizza|momo|momos|samosa|biryani|paneer|chocolate|ice cream|icecream|burger|maggi)( .*)?(chahiye|khana hai|khaana hai|peeni hai|pini hai|pina hai|khani hai|khane ka mann hai|ka mann hai|khila)
Aur diet? Woh kal se hai na, theek hai. | Mangwa le. Do mangwana, ek meri nazar ke naam. | Paisa hai ya sirf mann hai? | Mann to tera roz karta hai. Pet se bhi poochh liya kar.
@ (tum |tu |aap )?(gussa|naraz|naraaz)( .*)?(kyun|kyu|ho|hai)( .*)?
Gussa nahi hoon. Default setting hai, tujhe dekh ke on ho jaati hai. | Naraz? Main? Bas do din se tera naam 'Spam' se save hai. | Tu mana le. Tareeka: samosa. Do. | Pichhle hafte tune 'hmm' bola tha. Main bhoola nahi hoon.
@ (kitna|kitni) (time|der|samay|waqt) (lagega|lagegi|lagta hai|lag raha hai|baaki hai)( .*)?
'Bas paanch minute.' Tere wale nahi, asli wale. | Tere nahaane se zyada, tere sochne se kam. | Jitna tu poochhne mein laga raha hai, utne mein ho jaata. | Jaldi hai? Karna kya hai tujhe uske baad? Sona hi na?
@ (tujhme |tujh mein |tujhmein |tum mein |tum |tu |aap )?(itna|itne|itni) (attitude|bhaav|bhav|ghamand|bhao)( .*)?
Free service mein attitude hi to extra milta hai. | Tujhse hi seekha. Tera 'seen' yaad hai mujhe. | Bhaav nahi khaunga to kya khaunga? Tune khilaya kuch? 
@ (.* )?(ex|purani girlfriend|purana boyfriend)( .*)?(message|call|kya kar|kaise|kahan|shaadi|block)( .*)?
Phone mujhe de. Password badal raha hoon tera. | Raat ke do baje 'hi' bhejega aur subah 'galti se chala gaya'. | Woh aage badh gayi kahani hai. Tu abhi bhi recap dekh raha hai.
@ (?!.*\bmat\b)(mujhe )?(gyan|gyaan|motivation|motivate)( .*)?(do|de|karo|chahiye|kar)( .*)?
Uth, bhaag, jeet. Achha uth to pehle. | Tu kar sakta hai! Kya, yeh tu bata. | Sher akela chalta hai. Tu bhi chal, bas pehle joote dhoondh. | Aaj ka gyaan: motivation video dekhna kaam nahi hota.
@ (.* )?(phone|mobile)( .*)?(hang|slow|charge|charging|battery|garam|heat)( .*)?
Das hazaar photo, usme nau hazaar screenshot. Hang tu karta to? | Chaubees ghante haath mein hai. Tu bhi garam ho jaata. | Battery nahi, uska sabr khatam hua hai. | Usko do ghante chhod de. Phone theek, aur tu bhi.
@ (kaisa|kaisi|kaise) (lag raha|lag rahi|dikhta|dikhti|dikh raha|dikh rahi) (hoon|hu|hun)( .*)?|(main|mai) (kaisa|kaisi|sundar|handsome|smart|cute)( .*)?
Camera saaf kar. Phir se dekh. Nahi, camera theek tha. | Mummy se poochh, jhooth sirf wahi bolengi. | Aaine ne kya bola? Usne pehle hi haath khade kar diye honge. | Ekdum hero. Movie flop hai, par hero.
@~ (meri |mera )?(naukri|job|kaam) (se )?(chali gayi|chali gai|chhoot gayi|chhut gayi|chut gayi|nikaal diya|nikal diya|chala gaya|chhoot gaya)( .*)?
Arre yaar. Nuksaan unka hai. Aaj rest, kal resume, main yahin hoon. | Yeh bura hua. Chai pi, ghar pe bata de, akela mat jhel. Naukri aur milegi. | Chal koi na. Tu nahi gaya, sirf ID card gaya hai. Kal se nayi dhoondhte hain.
@! (mera |meri |mere )(phone|mobile|charger|chashma|chabi|chaabi|remote|wallet|purse|pen|juta|joota|joote|moze|earphone|earphones|headphone)( .*)? (kahan|kaha|kidhar|nahi mil)( .*)?
Tere haath mein to nahi? Pehle wahan dekh. Pichhli baar wahin tha. | Mummy ko bula. Jahan tu das baar dekh chuka hai, wahin se nikaal dengi. | Sofe ki daraar mein. Wahan teri akal bhi milegi shayad. | Jahan bhi hai, tujhse door khush hai.
@ (kabhi |tune kabhi |tumne kabhi )(kisi se )?(pyar|pyaar|love)( .*)?
Ek baar. Charger se. Woh bhi doosre phone ke saath chala gaya. | Kiya tha. Usne bhi bola 'tum bahut achhe bot ho'. | Haan. Tera pehla sawaal sun ke lagta hai tujhe bhi salah chahiye. | Wifi se. Door jaate hi signal kam ho jaata tha.
@ (kal |aaj |mujhe |main )*(school|college|office|class|tuition) (jaana|jana) (hai|padega)( .*)?
Haan to bag pack kar. Mujhe kyun dikha raha hai, main tiffin dun? | Raat ko teen baje tak jaag, subah phir yahi rona rona. | Tu jaata hai, pahunchta bhi hai, bas dimaag ghar reh jaata hai. | Uniform dhundh pehle. Subah saat baje 'mummyyy' mat chillana.
@ (suraj|sooraj|sun)( .*)? (garam|kyun|kyu|kab|kahan|kitna|door)( .*)?
Haath laga ke dekh. Phir mujhe bhi batana. | Itna door hai phir bhi subah tujhe jagaane aa jaata hai. Himmat dekh. | Suraj se mat poochh, usne tujhe subah saat baje kabhi dekha hi nahi. | Usme bhi garmi hai. Tujhme to alarm band karne ki hi energy hai.
@! (kapde|bartan|jhadu|safai|kamra) (kaun|kon) .*
Tu. Itna sochne ki baat hi nahi thi. | Jisne yeh sawaal poochha. Rule hai ghar ka. | Kursi ke pahaad se hi pehen le. Teesri baar chal jaata hai. | Aaina dekh. Mil gaya banda.
@ (tum |tu |aap )?(shaadi|shadi) (kab|kyun nahi|kyu nahi) (karoge|karega|karogi|karte|ki)( .*)?
Pehle teri ho jaaye. Matlab kabhi nahi. | Jis din tu gift mein lifafa bharke laayega, khaali nahi. | Tu rishtedaar kab se ban gaya? Do laddoo kha aur baith. | Router maan gaya hai, uske papa nahi maan rahe.
@! (.* )?(hotel|ticket|flight|cab|room|table) (book|booking)( .*)?
Photo mein sea view, asli mein parking view. Kar le. | 'Free cancellation' wala lena. Tera plan mujhe pata hai. | Do ghante compare karega, phir wahi pehla wala lega, sau rupaye mehnga. | OTP jaldi daal. Tu chashma dhoondhega tab tak expire.
@! (koi )?(taxi|auto|cab|rickshaw|ola|uber)( .*)? nahi (mil|mila|mili|aa)( .*)?
Haath aise hila raha hai jaise bye bol raha ho. Ruk kaun jayega? | Driver ne poochha 'kahan jaana hai' aur phir cancel. Dil toota na? | Paidal chal. Doctor ne bhi yahi bola tha, bas tu suna nahi. | Teri baat sun ke meter bhi bhaag gaya hoga.
@! (.* )?sharma ji( .*)?
Unka beta IIT mein hai. Tu chat mein hai. Bas yahi farak hai. | Uska naam mat le, mummy sun lengi. Do ghante ka lecture pakka. | Sharma ji bhi soch rahe honge: 'shukar hai mera beta yeh nahi hai.' | Woh subah paanch baje uthta hai. Tu us waqt sota hai. Comparison khatam.
@! (mujhe |mere ko )?(kuch |kuchh )?(samajh|samaj) (nahi|ni) (aa|aaya|aata).*
Do baar padha? Nahi na. Ek baar bhi nahi padha hoga. | Sar hila aur 'achha achha' bol. Meeting mein yahi to karta hai tu. | Mujhe tu samajh nahi aaya, main ne kabhi shikayat ki? | Kaunsa hissa? Shuru se aakhri tak? Laga hi tha.
@! (.* )?(status|dp|caption|bio|story)( mein| pe| me)?( .*)?(daalu|dalu|daalun|dalun|lagau|lagaun|likhu|likhun|rakhu|rakhun)( .*)?
'Busy' likh de. Pehla jhooth nahi hoga tera. | Pandrah log dekhenge, usme se chaudah galti se. | Woh photo mat laga jisme dost kaat ke haath reh gaya hai kandhe pe. | 'Attitude' wali line mat likhna. Mummy bhi dekhti hain.
@! (.* )?training( .*)?
Pehle din notebook, doosre din doodle, teesre din khula muh aur neend. | Certificate mil jayega. Kaam phir bhi YouTube se seekhega tu. | Aakhri mein 'koi sawaal?' poochhenge. Tu chup rehna, sabko ghar jaana hai.
@! (mujhe |chalo |chal )?(chess|cricket|carrom|ludo|badminton|football|game)( .*)?(khelna|khelni|kheloge|khelega|khelte|khele|khelein)( .*)?
Khelunga. Haar gaya to 'net slow tha' mat bolna. | Tu haarte hi board ulat deta hai. Pata hai mujhe sab. | Chal. Pehli chaal teri, aakhri hasi meri. | Tere saath? Itni jaldi jeetne mein maza nahi aata yaar.
@! (.* )?bitcoin( .*)?|(.* )?crypto( .*)?
Jab upar jaata hai tu expert, jab neeche aata hai tab 'long term'. | Dost ne bola tha pakka double hoga? Dost ab phone uthata hai? | Dikhta nahi, samajh nahi aata, phir bhi paisa le jaata hai. Ekdum tera ex.
@! (tera |tumhara |aapka )(birthday|bday|janamdin)( .*)?
Kal. Aur parson bhi. Gift ke liye roz rakh lete hain. | Bata dun? Pichhle saal bhi bataya tha, tune sirf 'hbd' likha tha. | Jis din tu gift lekar aayega, usi din manaa lenge.
@ (sabse )?(lambi|bada|badi|lamba|uncha|unchi|chhota|chhoti) (nadi|desh|pahaad|sheher|shahar|jaanwar|samundar|building|imarat|rajya) (kaunsa|kaunsi|konsa|konsi|kaun|kya)( .*)?
Sabse bada to tera aalas hai. Baaki Google pe dekh. | Quiz mein baitha hai kya? Phone a friend mat kar, main friend nahi hoon. | Yeh sawaal paper mein aaya tha. Tune 'pata nahi' bhi galat likha tha.
@ (.* )?(einstein|newton|gandhi ji|gandhiji|akbar|shah jahan|shahjahan|ashok|bhagat singh)( .*)?(kaun|kon)( .*)?
Itihaas ki kitaab mein photo thi. Tune uspe moonchh banayi thi. | Bahut bade insaan the. Kaam karte the, bot se chat nahi. | History ke period mein kahan tha tu? Achha haan, canteen mein.
@ (gravity|bijli|photosynthesis|atom|oxygen|science|physics|chemistry)( .*)?(kya|kaise|kyun)( .*)?
Woh cheez jiske period mein tu so jaata tha. | Woh hai jo tujhe subah bistar se uthne nahi deti. Doctor aalas bolte hain. | Lab mein tune test tube todi thi na? Isi chapter mein.
@! (.* )?(dinosaur|dinosaurs|dinasor)( .*)?
Gaye. Tera 'bas paanch minute' ka intezaar karte karte. | Unke paas bhi charger nahi tha. Dheere dheere sab off ho gaye. | Khatam ho gaye. Par teri DP unke zamane ki hai abhi tak.
@ (.* )?(superman|batman|spiderman|spider man|ironman|iron man|avengers|hulk|thor)( .*)?
Woh duniya bachata hai, tu battery bhi nahi bacha pata. | Chashma laga ke koi pehchaan nahi paata. Tu bina chashme ke bhi kisi ko nahi pehchaanta. | Uski entry pe music bajta hai, teri entry pe 'joote bahar utaar'.
@ (.* )?(shahrukh|srk|salman|aamir|akshay|deepika|alia|ranveer|ranbir|kapil sharma|taylor swift)( .*)?
Unka autograph chahiye tujhe, unhe tujhse shaanti. | Dono mujhe jaante hain. Bas batate nahi, sharmate hain. | Unki film ka ticket doston se le ke paisa aaj tak nahi diya tune. | Aaine ke saamne unka step karta hai na? Darwaza band rakha kar.
@ (nasa|isro|google|amazon|tata|ambani)( .*)?(kya|kaise|kaun|kitna)( .*)?
Kaam karte hain. Naya shabd hai tere liye, dheere padh. | Wahan bhi tera resume pada hai. Neeche. Bahut neeche. | Unki meeting hoti hai, kaam bhi hota hai. Tere office se alag hai.
@! (.* )?(bhagwan|bhagvan|god|allah|khuda|ishwar)( .*)? (kahan|kaha|hai|hain|hote|hota)( .*)?
Exam se ek raat pehle tujhe khud mil jaate hain. | Itna pata hai ki teri mummy ki sunte hain, teri nahi. | Teri list lambi hai, unka inbox bhar gaya hai. Dheere maang. | Yeh bada sawaal hai. Main to abhi 'kya kar rahe ho' pe atka hoon.
@~ (.* )?(use|usse|usko|ex ko) (bhool|bhul|bhula) nahi .*
Time lagta hai yaar. Chai pi, dost ko bula, uski DP mat khol. | Number hata, gaane badal, bahar nikal. Dheere dheere halka hoga. | Bhoolna zaroori nahi, bas roz thoda kam yaad karna hai. Main hoon na."""

# "uski/uska" jaise peeche ke shabd, aur aage ki pukaar
_AAGE = r"(?:(?:bhai|yaar|yar|bro|are|arre|oye|sun|suno|accha|achha|acha|to|aur|please|plz|bot|faltu|batao|bata|waise|ye|yeh) )*"
_PEECHE = r"(?: (?:bhai|yaar|yar|bro|na|to|please|plz|hai|h|kya|batao|bata|bata do|ji|re|sir|jaldi|aaj|abhi|ab|mujhe))*"
SEEDHE = []
NARMI = set()    # "@~" wale: dukh ya pareshani ki baat, naram lines. Yahan taana mat likhna
ZAROORI = set()  # "@!" wale: haalat.py ke joke se bhi pehle
for _hissa in re.split(r"^@", MAAL, flags=re.M)[1:]:
    _p, _lines = _hissa.split("\n", 1)
    if _p[0] in "!~":
        ZAROORI.add(len(SEEDHE))
    if _p[0] == "~":
        NARMI.add(len(SEEDHE))
    _p = _p.lstrip("!~ ")
    SEEDHE.append((re.compile(f"{_AAGE}(?:{_p}){_PEECHE}"), [x.strip() for x in _lines.replace("\n", " | ").split("|") if x.strip()]))


SHABD = set(re.findall(r"[a-z]{4,}", " ".join(p.pattern for p, _ in SEEDHE)))  # inki spelling mat badlo
KAUN_BEHTAR = re.compile(r"\b(tu|tum|aap|insaan|insan|human|robot|bot|asli|real|better|behtar)\b")  # "chai ya coffee" ka jawaab alag bata hai


def find_seedha(plain):
    """(kaunsa, lines) ya None. Lambi baat par nahi: wahan asli baat kuch aur hoti hai."""
    if len(plain.split()) > 9 or plain.startswith("agar ") or " ya " in plain and not KAUN_BEHTAR.search(plain):
        return None
    return next(((n, lines) for n, (p, lines) in enumerate(SEEDHE) if p.fullmatch(plain)), None)

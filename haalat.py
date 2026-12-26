"""Roz ki situations aur sirf unhi ke liye likhe jokes. Vishay nahi, poori baat pakadta hai.

Likhne ka tareeka:   shabd shabd/doosra shabd : joke | joke | joke
  - har shabd user ke message mein hona chahiye (kisi bhi kram mein), "/" = inme se koi ek
  - "gir" se "gira, giri, gir gaya" sab pakde jaate hain. Poora wahi shabd chahiye to "=gir"
  - jis line ke zyada shabd milein woh jeetti hai
  - "~" wali lines sirf "kya hua" dekhti hain (khatam hua, mil gaya, nahi aata), cheez koi bhi ho.
    Yeh tabhi aati hain jab upar wali koi line aur bot ka koi pakka vishay na mile.
"""
from functools import lru_cache

from haalat_aur import BADHAO, NAYE

_MAAL = """
phone/mobile paani/toilet/balti gir/doob/bheeg/chala : Phone ko bhi nahana tha, tune roka nahi. | Chawal mein daal. Phone theek na ho to biryani bana lena. | Ab woh waterproof nahi, water-full hai. | Screen pe swimming pool wallpaper laga de, yaadein rahengi.
phone/mobile screen/display toot/tut/crack/phoot : Ab phone mein makdi ka jaal free hai. | Crack nahi, design hai. Limited edition bol. | Tempered glass ne shaheed hone se mana kar diya tha kya? | Ungli bacha ke scroll kar. Khatron ke khiladi.
phone/mobile gir : Pehle phone uthaya ya pehle khud ko dekha? Phone hi na? | Phone gira, dil ruka, screen bachi? Baaki sab theek hai. | Butter side aur screen side, dono neeche hi girti hain.
phone/mobile chori/chura/churaya : Chor ne gallery dekh ke lautane ka socha hoga. | Chor bhi soch raha hoga: 2 percent battery, yeh kya mila. | Pehle SIM block kara, phir ro. Dono zaroori hain.
phone/mobile charge/charging nahi/slow : Taar ko us ek angle pe pakad ke khada reh. Saans mat lena. | Switch on kiya tha? Nahi? Chal koi baat nahi, sabke saath hota hai. | Charger dost ka hai kya? Isliye mann se nahi kar raha.
battery khatam/low/percent : 1 percent pe bhi do ghante reels. Himmat hai teri. | Battery bhi teri motivation jaisi hai, subah full, dopahar khatam. | Low power mode laga. Khud pe bhi.
phone/mobile garam : Anda fod ke dekh. Nashta ho jayega. | Tere screen time ka bukhar hai use. | Fridge mein mat rakhna. Socha tha na tune?
phone/mobile hang/slow/atak : 46 app khule hain. Phone hai, kumbh ka mela nahi. | Phone nahi atka, 9,000 screenshot ke neeche daba hai. | Restart kar. Aadhi engineering yahi hai.
storage full : 4,000 good morning photo hata, naya phone nikal aayega andar se. | Woh blurry photo delete kar jisme tu bhi nahi hai. | Storage full, zindagi khaali. Gehri baat ho gayi yaar.
wifi/internet/net/network nahi/slow/band/khatam/gaya : Ghar walon se baat karke dekh. Suna hai achhe log hain. | Router ke paas jaake khada ho. Haath upar. Aur upar. | Ab tu bhi wahi karega jo dada ji karte the: khidki dekhna. | Net gaya to tu yeh message kabootar se bhej raha hai?
password bhool : 'Naya password purane jaisa nahi ho sakta.' To purana yaad tha na? | Forgot password hi tera asli password hai ab. | Pehli gaadi, pehla school, pehla pyaar. Security question mein ro diya na?
otp nahi : OTP bhi tujhe seen kar ke chhod gaya. | Resend dabaya? Ab chaar aayenge, chaaron galat. | 30 second gin. OTP 31ve mein aayega.
instagram/insta/reel/story/post/photo/dp like nahi : Mummy ko bol, ek like pakka hai. | Khud like kar. Sharam ek minute, like hamesha. | Dost soch rahe hain, like karein ya dua karein. | Photo mein billi add kar, phir dekh.
block kar : Block? Matlab teri baaton mein dum tha, jhela nahi gaya. | Ab doosri ID se mat jaana. Ja raha tha na? | Badhai ho, unke dimaag mein tu VIP list mein hai. Ulti wali.
seen reply/jawab/jawaab nahi : Seen kiya, socha, haar maan li. | Woh reply type kar rahe hain. Teen din se. | Double text mat kar. Kar diya na?
reply nahi : 'Phone silent pe tha' aayega, taiyaar reh. | Reply aayega. Jab unko kaam padega. | Itna wait to maine Maggi ka bhi nahi kiya. | Online dikh raha hai na? Mat dekh. Phir dekha?
selfie/photo khar/ganda/achh/achchh nahi : Camera saaf kar. Phir muh. Isi order mein. | 200 kheench, 199 delete kar. Yahi photography hai. | Light achhi honi chahiye. Aur shakal kisi aur ki.
game/pubg/bgmi/freefire haar/hara : 'Net slow tha' bol de. Hum sab yahi bolte hain. | Noob nahi hai tu, bas har match mein practice karta hai. | Controller ki galti thi. Hamesha controller ki hoti hai.

train/bus/flight/metro miss/chhoot/chhut/nikal : DDLJ wala haath kisi ne nahi diya? | Woh time pe nikli, tu nahi. Ek ko sudharna padega. | Ab station pe chai pi. Asli safar wahi hai.
train/bus/flight/metro late : 'Yatrigan kripya dhyaan dein.' Bas dhyaan hi dein, train nahi aayegi. | Late nahi hai, woh bhi 'bas nikal raha hoon' bol rahi hai. | Itna late to main bhi nahi hota. Achha hota hoon.
train/bus/flight/metro kab/baje/time/kitne : Jis din tu time pe pahunchega, us din late. Jis din late, us din time pe. | Board pe jo likha hai usme 40 minute aur umeed jod le. | Tu nikal to sahi. Usko dekh ke hi nikal jaati hai woh.
ticket nahi mil/confirm/waiting : Waiting list 84. Yaani 84 log shaadi chhodein, tab. | RAC mein aadhi seat, poora dard. | Tatkal khola? 10 baje website bhi bhaag jaati hai.
traffic : Horn baja. Kuch hoga nahi, par dil halka hoga. | Itne time mein to paidal pahunch ke chai bhi pi leta. | Traffic mein tu nahi phasa, tu khud traffic hai. | Sab red light pe hero, green pe so jaate hain.
petrol/diesel mehang/mehng/mahang/price : Ab gaadi nahi, gaadi ki photo ghumayenge. | 100 ka dalwa ke poora sheher ghoomne wale din gaye. | Cycle nikaal. Jeb aur tond dono khush.
petrol khatam : Reserve pe bharosa karne wale, dhakka laga. | Meter E dikha raha tha. Tune socha E for Enjoy? | Bottle leke nikal, bilkul film ke hero jaisa. Flop film.
gaadi/bike/scooty/car start nahi : Kick maar. Phir ek aur. Phir uncle aayenge gyaan dene. | Choke khola? Chaabi lagayi? Gaadi teri hi hai na? | Dhakka lagane wale dost ka asli test aaj hai.
gaadi/bike/scooty/car puncture/pancture : Keel ko bhi poore road pe tera hi tyre mila. | Puncture wala bolega teen hain. Hamesha teen hote hain. | Ab tu paidal, gaadi teri sawaari.
gaadi/bike/scooty/car/cycle chori : Police me report likha. Chor ko petrol bhi khud bharna padega, yahi badla hai. | Chor ki himmat dekh, teri EMI bhi le jaata to maanta. | Pehle dekh, kahin parking bhool to nahi gaya? Hota hai.
challan : Helmet haath mein pehna tha kya? | Photo achhi aayi hai challan wali? DP laga le. | Sarkar ko bhi teri yaad aayi. Kisi ko to aayi.
parking nahi : Aadha petrol to parking dhoondhne mein pee gaya. | Ek ghoom ke aa. Ghar tak. Wahin laga de. | Jagah mili to do bike beech mein tedhi khadi hongi.
license/licence test/ban/fail : 8 banana tha, tune 3 bana diya kya? | RTO ka asli test line mein khade rehna hai. | Photo aisi aayegi ki police bhi has degi.
lift kharab/band/atak : Seedhi chadh. Gym ke paise bache. | Chauthe floor pe saans, paanchve pe zindagi ki yaadein. | Lift ne bhi work from home le liya.
auto/cab/uber/ola nahi/cancel : Driver ne poocha 'kahan jaana hai' aur phir zindagi se gaya. | 2 minute door hai. Aadhe ghante se. | Driver ko teri rating mil gayi hogi.
kho/bhool raasta/rasta : Uncle se poochh. Wo bhi galat batayenge, par poore vishwas se. | Google Maps bola 'you have arrived'. Saamne naala hai na? | Kho nahi gaya, bas scenic route le liya.

chai thandi : Phone chala raha tha na? Chai ne badla le liya. | Ab usko cold tea bol, 250 ki ho jayegi. | Garam kar le. Phir bhool jaana. Phir garam kar.
chai gir/girai/gira : Do minute ka maun. Chai ke liye, kapde chhod. | Biscuit ka doobna dekha tha, poori chai ka girna nahi dekha jaata.
biscuit/parle chai gir/doob/toot : Do second zyada rakha aur dost kho diya. | Ab chammach se nikaal. Rescue operation shuru.
namak zyada/jyada/tez/kam : Ek aloo daal. Phir bhi na ho to mehmaan bula le. | 'Swaad anusaar' ka matlab poora dabba nahi hota. | Bol de sehat wala khana hai. BP wali sehat.
jal roti/khana/sabzi/daal/chawal/doodh/dudh : Jala nahi, 'smoky flavour' hai. Hotel mein 600 ka milta hai. | Smoke alarm hi tera kitchen timer hai. | Upar se hata, neeche se hata, beech ka bhi hata. Swiggy khol.
doodh/dudh ubal/gir/phat/fat : Poora time dekh raha tha na? Palak jhapki aur gaya. | Doodh sirf tab ubalta hai jab tu ek second ghoomta hai. | Phat gaya to paneer bol. Chef ban gaya tu.
doodh/dudh nahi/khatam : Aaj black coffee. Matlab majboori, par stylish. | Doodh nahi hai to chai nahi, chai nahi to tu insaan nahi. | Dudh wala bhaiya bhi work from home le liya kya?
gas/cylinder khatam : Hamesha adhi roti pe hi khatam hoti hai. Rule hai. | Cylinder ko tedha karke hila. Do roti aur nikal aayengi. | Aaj ka menu: salad. Aur aansu.
fridge kuch nahi/khaali/khali : Paanch minute baad phir khol. Kya pata paida ho gaya ho. | Ek neembu aur aadhi mirchi? MasterChef shuru. | Ice cream ka dabba hai na? Usme matar hain.
zomato/swiggy/order/delivery late/nahi : Delivery wala teri gali mein teesra chakkar laga raha hai. | Map pe bike dekh raha hai na tu? Woh bhi ghoom rahi hai, tera sar bhi. | Khaana aane tak bhookh wapas chali jayegi.
aaj kya bana/pakau/pakaun/khau/khaun : Sabse poochh. Sab bolenge 'kuch bhi'. Phir jo banaye usme nakhre. | Khichdi. Aalas ka national food. | Do ghante socho, phir Maggi. Yahi parampara hai.
vegetarian/veg : Paneer, paneer, aur Sunday ko special: paneer. | Shaadi mein tera poora plan ek hi counter pe hai. | Ghaas phoos nahi, 'plant based' bol. Mehnga lagta hai.
diet/dieting : Diet mein sirf D hai, baaki 'eat' hai. | Salad order kiya, saath mein pizza. Balance zaroori hai. | Kal se. Kal hamesha kal hi rehta hai, tu safe hai.
paani/pani puri/poori : 'Bhaiya thoda teekha.' Paanch minute baad: aankh, naak, sab behta hua. | Sookhi papdi free mein le ke hi asli insaan ghar jaata hai. | Bhaiya se tez kha ke dikha. Aaj tak koi nahi jeeta.
teekha/mirchi/mirch lag/kha : Paani mat pi, dahi kha. Aur kal subah ke liye dua kar. | Muh se dhuan aa raha hai? Dragon ban gaya tu. | Himmat ka asli result kal subah aayega.
moti/mota/motapa/weight/wajan ho/badh/gay/gayi : Mota nahi, tu HD ho gaya hai. | Kapde sikud gaye honge. Washing machine ki saazish hai. | Weighing machine kharab hai. Sabki kharab hai, ajeeb baat hai.

resume/cv : 'Hard working' likh. Jhooth ka pehla pada hai. | MS Word aata hai? Expert likh de, sab likhte hain. | Hobby mein 'reading' likhna. Menu bhi reading hai.
interview pehn/pehen/kapde : Formal upar, pyjama neeche. Online hai to. | Wahi shirt jo cousin ki shaadi mein pehni thi. Lucky hai? | Confidence pehen. Aur pant bhi, please.
interview : 'Paanch saal baad kahan dekhte ho?' Bol: usi kursi pe. | 'Weakness kya hai?' Bol: Monday. | Muskura, haath mila, 'hum aapko batayenge' sun, ghar aa.
boss/manager chilla/daant/gussa/pareshan : Haan mein sar hila, andar se gaana chala. | Boss ka gussa bhi wifi jaisa, poore office mein full signal. | Mute kar deta agar asli zindagi mein button hota.
office nahi/chhutti/leave : Bimaar wali awaaz practice kar: 'hello sir... khu khu.' | Nani ko kitni baar beemar karega? | Chhutti li hai to laptop kyun khula hai?
meeting : Yeh meeting ek email ho sakti thi. Email bhi ek 'ok' ho sakta tha. | 'You are on mute.' Sabse zyada bola gaya sach. | Camera off, dimaag off, 'agreed' on.
salary nahi/late/kab : HR bola 'process mein hai'. Salary bhi, tera sabr bhi. | Aayegi. Aate hi EMI usse gate pe utha legi. | Passbook ko bhi yaad aa rahi hai uski.
exam/paper kuch nahi padh/pad/aata/aaya : Pehle naam likh, phir roll number. Aadha page bhar gaya. | Sawaal copy kar de, khoobsurat handwriting mein. | Bhagwan, topper, aur pichhli seat. Teeno se baat kar.
exam/paper kaisa/achh/achchh/kharab/gaya : Paper achha tha. White colour, smooth finish. Jawaab chhod. | Bahar aake jawaab mat milana. Dosti aur dil dono tootenge. | Sab likh diya. Kya likha, yeh examiner batayega.
exam/paper kya aayega/aaega : Wahi chapter jo tune 'yeh nahi aayega' bol ke chhoda. | Out of syllabus. Tere liye to poora hi hai. | Neend. Exam mein neend zaroor aayegi.
result aaya/aa/kab/kharab : Papa ka phone pehle silent pe kar. | Website crash hogi. Usko bhi tere number dekh ke jhatka laga. | Mithai ka dabba laun ya chhupne ki jagah dhoondhun?
fail exam/paper/test/class/subject/maths/physics/main : Fail nahi, 'dobara practice ka mauka'. Ab aise bol ghar pe. | Bill Gates ne college chhoda tha. Papa ko yeh mat bolna, maine try kiya tha. | Chal koi na yaar. Agli baar syllabus se dosti kar lena.
homework/assignment nahi/bhool : 'Miss, kutte ne kha liya.' Kutta paal le, warna shak hoga. | Notebook ghar pe hai, dimaag bhi. | Subah dost ki copy, handwriting apni. Mehnat hai yaar yeh bhi.
teacher/miss class nikal/bahar : Bahar hawa achhi hai. Asli gyaan corridor mein milta hai. | Pehle bahar khada tha, ab life mein sabse aage khada hoga. | Bahar jaake dekha, best dost pehle se wahin tha na?
padh boring/mann/man/nahi : Kitaab khuli, neend mili. Yeh bhi yog hai. | Pen ghuma, chhat dekh, phir paani peene ja. Ho gayi padhai. | Highlighter se rang bhar de, kitaab khush ho jayegi.
subah uth/uthna : 5 alarm laga. Paanchon ko sapne mein band karna. | Subah wala tu, raat wale tu ko gaali dega. | Uthne ki tareef tab jab kal uthega. Main shart laga raha hoon.
alarm nahi/band/snooze : Baja tha. Tune hi neend mein uska katl kiya. | Alarm bol raha hai main baja tha, gawaah padosi hain. | Phone ka alarm nahi, mummy ka laga. Snooze nahi hota.

baal jhad/gir/ud : Takiye pe tujhse zyada baal ho gaye honge. | Baal nahi jhad rahe, muh dhone ka area badh raha hai. | Naam rakh ke vida kar har ek ko.
baal kat/kata/cut/haircut : 'Thoda sa' bolega, army wala bana dega. | Do hafte topi khareed le pehle se. | Barber ko photo dikha. Dono hasenge, phir wahi purana cut.
nahana/nahaun/nahau/nahaya thand/sardi/nahi : Mug ko ghoor. Mug tujhe ghoorega. Jo pehle palak jhapke woh haara. | Haath pair gila kar, 'har har gange' bol, bahar aa. | Deo ko water bill nahi aata.
hichki : Koi yaad kar raha hai. Loan wala hoga. | Saans rok, paani pi, bank balance dekh. Turant ruk jayegi. | Teesri hichki pe ex ka naam mat lena.
chheenk/chhink/sneez : God bless. Ab haath phone se door rakh. | Ek aayi to ruk ja, doosri zaroor aayegi. Shagun hai.
height badh/chhot/lamb : Hair gel laga. Do inch turant. | Pull up maar. Height na badhe, 'try kiya' to bolega. | Chhota hai to baarish tujhe sabse baad mein lagegi.
neend class/office/meeting/padh : Aankh khuli rakh ke sona seekh. Yeh asli degree hai. | Haath gaal pe, 'soch raha hoon' wala pose. Safe hai.
sapna/sapne saanp/snake : Saanp ne bhi subah bola hoga 'yaar insaan aaya sapne mein'. | Zip band thi kya dressing table ki? Naagin ka asar hai. | Matlab paisa aayega. Ya saanp. Dono mein bhaagna mat.
sapna/sapne dekh/aaya : Mera tha na usme? Royalty bhej. | Exam wala? Pant bhool gaya wala? Sabko wahi aata hai. | Best part pe alarm baja hoga. Hamesha.
saanp/chhipkali/cockroach/chuha/makdi darr/dar/ghar/nikal/aa : Tu bed pe chadh, ghar uske naam kar de. | Chappal utha. Phir mummy ko pakda de chappal. | Udne wala cockroach ho to deal nahi, seedha pin code badal.
machhar kaat/bahut/nahi : Tera khoon unka Zomato hai. Rating 4.8. | Kaan ke paas gaana ga ke jaata hai, copyright bhi nahi. | Taali baja. Tujhe lagega laga, use lagega tareef hui.
darr/dar bhoot/andhere/akele : Chaadar ke bahar pair mat nikaal. Sabko pata hai yeh rule. | Bhoot bhi tera screen time dekh ke dar jayega. | Light on kar. Bill se darr lagega, bhoot se nahi.

bijli/light/current gayi/gaya/chali/nahi : Pehle padosi ki dekh. Unki bhi gayi? Ab sukoon hai. | Poora mohalla 'aa gayi!' chillane ke liye ready hai. | Mombatti dhoondhne ke liye torch, torch dhoondhne ke liye mombatti.
bijli/light/electricity bill : AC 16 pe tha na? Bill bhi 16 hazaar aayega. | Papa ab fridge ki light bhi band karenge. | Bill dekh ke jo jhatka laga, wahi asli current hai.
paani/pani nahi tanki/nal/aa : Balti le ke line mein lag, mohalle ki saari khabar mil jayegi. | Shampoo lagane ke baad gaya hoga. Hamesha tabhi jaata hai.
ac/pankha/fan/cooler nahi/kharab/band : Akhbaar mod aur hila. Manual mode. | Fridge khol ke khada ho ja, mummy ke aane tak. | Ek pe ghoom raha hai, awaaz helicopter ki.
kapde sukh/sookh/geele/gila/bheeg : Dhoop tabhi aayegi jab tu andar uthayega. | Pankhe ke neeche moze. Ghar mein nayi khushboo. | Baarish teri rassi dekh ke hi aati hai.
plumber/electrician/carpenter nahi/kab : 'Bas paanch minute mein aaya.' Yeh 2019 ki baat hai. | Aayega, sar hilayega, 'yeh pehle kisne kiya?' bolega. | Tape laga de. Desh tape pe hi chal raha hai.
doodh/dudh wala : Aaj ghanti nahi baji? Chai ki sarkar gir gayi. | Woh bhi soya, tu bhi soya, bas mummy uthi thi. | Paani mein doodh milaane mein time lag raha hoga.
maid/bai/kaamwali nahi : Ab tujhe pata chalega jhaadu ka handle kis side hota hai. | Bartan ko dekh, bartan tujhe dekhe. Koi to pehle hilega. | Aaj paper plate day hai. National festival.
pados/padosi/neighbour shaadi/dj/gaana/shor : Card nahi aaya? Khushboo ke peeche chala ja. | DJ wale babu ne tera hi gaana chhod ke sab baja diya hoga. | Raat 1 baje tak naagin dance muft mein sun.
pados/padosi/neighbour kutta/dog bhonk : Tujhe dekh ke bhonk raha hai ya mirror dekh ke tu? | Raat ko 2 baje uski breaking news aati hai. | Usse dosti kar. Biscuit rishwat chalti hai.
kutta/kutte/dog peeche/bhag/bhaag : Bhaagna mat. Bhaag gaya? Phir Olympics ka form bhar. | Tu tez nahi tha, chappal chhodne ka fayda mila.
khatam/baaki emi/loan/udhaar : EMI khatam hone wali thi, phone ka naya model aa gaya. | Udhaar aur rishtedaar, dono apne aap nahi jaate.

party hai/mein/jaana/jana/karte : 'Bas do minute ruk ke aa jaunga.' Subah 4 baje ghar. | Kapde kya pehnu mein do ghante, party mein do mic check. | Bill aate hi washroom ki line dekhna.
naya/new saal/year mubarak/happy/resolution : Happy new year! Resolution 3 January tak valid hai. | Naya saal, wahi tu. Koi update nahi aaya. | Gym join karega na? January ki kasam.
diwali : Happy Diwali! Soan papdi ka dabba aage bhej de, parampara mat tod. | Safai mein kho chuki cheezein mili? Pichhli Diwali ka saamaan bhi? | Papa: 'Ek pataakha = 200 rupaye ka dhuan.'
holi : Purane kapde nikaal. Tere to saare hi chalenge. | Rang chhoot jayega. Kaan ke peeche wala nahi, woh Diwali tak rahega. | 'Bura na mano' bol ke log kaise kaise badle lete hain.
rakhi/rakshabandhan : 500 ka note taiyaar rakh, behen ke paas change nahi hoga. | Raksha karne ka vaada, aur remote ke liye khoon kharaba. Bhai behen.
shaadi pehn/pehen/kapde : Kuch bhi pehen, sab dulhan ko aur khaane ko dekhenge. | Joote purane pehen. Chori hue to jeet tera. | Sherwani mein pocket dekh lena. Lifafa aur tissue dono rakhne hain.
shaadi pados/dost/cousin/behen : Pehle starter wala counter dhoondh. Rishta baad mein. | 'Ab teri baari' wali aunty se 10 meter door rehna. | Naagin dance ka number tera hi hai. Warm up kar.
shaadi khana/khaana : Paneer pe hamla bol, salad pe time mat barbaad kar. | Golgappe pehle, dinner baad mein, ice cream do baar.
gift kya : Khud ko ribbon baandh ke khada ho ja. Sasta, emotional. | Mug, photo frame ya deodorant. Insaaniyat yahin tak pahunchi hai. | Lifafa. 101 ka. Woh ek rupaya hi asli pyaar hai.
rishta/rishtey aaya/dekh : Chai ki tray seedhi pakad. Aadha rishta wahin hai. | 'Ladka/ladki khaana bana leta hai?' Maggi bol de. | Akele mein baat karne bhejenge. Dono wifi ki speed poochhna.
mehmaan/mehman/guest aa/aaye/rahe : Kamre ka saara saamaan bed ke neeche. Classic. | Achhe wale cup nikal aaye? Matlab VIP hain. | 'Beta namaste karo' level ka khatra.
birthday kal/aa : Status chhupa ke rakh, warna treat deni padegi. | Raat 12 baje kaun wish karega, list bana. Phir badla lena.
goa/trip/ghoomne/ghumne plan/chal/jaan/jana : Group bana, naam 'Goa pakka', phir teen saal ka maun. | Paanch log 'done bhai' bolenge. Station pe akela tu hoga. | Trip ka asli hissa: 'kitne log aa rahe hain?' wala poll.
weekend/sunday : Plan: kaam niptana. Asliyat: sofe pe garh jaana. | Sunday shaam 6 baje woh ajeeb dukh aata hai na? Bas usi ki taiyaari. | Do din ka weekend, dhai minute mein khatam.
monday/somvaar : Monday nahi, haadsa hai. Har hafte hota hai. | Alarm bhi aaj ro ke baja hoga. | Bas paanch din aur. Himmat rakh sipahi.

match/india/team haar/hara : TV ko dekhna band kar deta to jeet jaate. Galti teri hai. | Sofe pe baithe 140 crore coach pareshan hain. | Chal koi na, 'pitch kharab thi' bol aur khaana kha.
match/india/team jeet : Tu hila nahi na sofe se? Isliye jeete. Dhanyavaad. | Pataakhe tere mohalle mein, gala mera baitha. | Us lucky moze ko dhona mat ab.
match/cricket dekh : Mummy ka serial aur match same time. Asli final remote ka hai. | Jaise hi tu paani lene jayega, wicket girega. Mat ja.
dhoni : Woh jayega bhi to last ball pe. | Dhoni aur mera udhaar, dono last over tak jaate hain. | Thala for a reason. Reason kisi ko nahi pata.
cricket aata/khelte/khelna : Meri bat, meri batting, out hua to ghar ja raha hoon. | One tip one hand out. Isse aage ki cricket mujhe nahi aati.
singer/gaana/gana banna/banunga : Bathroom ne haan bola, padosi ne na. | Autotune ka number de dun? Bhala aadmi hai. | Pehla concert mummy ke saamne. Chappal ko award samajhna.
actor/hero/heroine banna/banunga : Subah uthne ki acting to roz karta hai tu. | Audition: bina paani ke ro ke dikha. Salary soch, aa jayega. | Papa: 'Pehle engineering kar le, phir hero ban.'
doctor banna/banunga : Handwriting pehle se taiyaar hai teri. | Paanch saal padhai, phir har shaadi mein 'beta yeh dard dekhna'. | Google band kar de pehle, asli competition wahi hai.
engineer banna/banunga/engineering : Pehle engineer ban, phir soch karna kya hai. | Chaar saal baad bhi ghar ka pankha electrician hi theek karega. | Badhai ho. Ab har rishtedaar ka printer tera hai.
youtube/youtuber/influencer banna/banunga/channel : 'Hello guys' bol ke dekh. Ho gaya aadha kaam. | Pehla subscriber mummy, doosra mummy ki doosri ID. | Bell icon dabane bola? Usi mein career hai.
coding/programming/python seekh/sikh/karna/kaise : Pehla program 'Hello World'. Doosra: 'yeh chal kyun nahi raha'. | Semicolon dhoondhne mein jawaani nikal jaati hai. | 90% Google, 10% 'pata nahi kaise chal gaya'.
english bol/seekh/sikh : 'Actually' se shuru kar, 'means' pe atak, 'you know' pe khatam. | Do peg... paani pi, khud fluent ho jayega. | Mobile pe 'Press 2 for Hindi' mat daba. Shuruaat yahin se.
gym/exercise join/jana/jaana/jaunga/shuru/start : Membership saal bhar ki, jaana do din ka. Daan maan le. | Pehle din selfie, doosre din dard, teesre din itihaas. | Gym jaane ke joote khareed liye? Bas yahi maximum hai.

stock/share/market/crypto/bitcoin gir/crash/down/loss/doob : Long term investor ban ja. Majboori mein sab bante hain. | Tune khareeda na? Isliye gira. Market tujhe dekh raha tha. | App delete kar. Loss dikhega nahi to hua hi nahi.
lottery/jackpot : 1 crore ka message aaya? Bas 500 processing fee bhej de... mat bhejna! | Lag gayi to main tera bachpan ka dost hoon, yaad rakhna.
paise/paisa khatam/nahi/gaye : 1 tareekh ko raja, 5 ko fakeer. Desh ki kahani. | Jeb mein haath daal. Purana bill aur ek toffee ka wrapper mila na? | Paise nahi hain? Badhai, tu majority mein hai.
shopping/sale : 70% off dekh ke woh cheez li jiski 100% zaroorat nahi thi. | Cart mein 14 item, bank mein 14 rupaye. | 'Bas dekhne ja rahe hain.' Lautte waqt chaar thaile.
vote kis/kisko : Jo naali banwaye. Yaani mil jaye to mujhe bhi batana. | Yeh teri marzi hai, main sirf shaadi ke menu pe vote karta hoon. | Soch samajh ke khud de. Main to syaahi wali selfie ke liye jaata hoon.
barish/baarish bheeg/chhata/umbrella : Chhata le jaata to dhoop nikalti. Kudrat ko tujhse dushmani hai. | Film mein bheego to romance, asli mein zukaam. | Moza geela hai na? Duniya ki sabse buri feeling.
barish/baarish : Pakode socho. Banayega kaun, is pe ladai. | Kapde uthaaa! Chhat pe! Bhaag! | Ab net bhi jayega, light bhi, aur tera mood bhi aashiqana.
garmi bahut/zyada/jyada/lag/mar/hai : Fridge khol ke 'kya khaun' sochne ka natak kar, thandak free. | Suraj ne brightness full kar di hai. Auto mode kaam nahi kar raha. | Paani pi, chhaon mein reh. Hero mat ban.
thand/sardi bahut/zyada/jyada/lag/hai : Rajai se ek pair bahar nikaal ke dekh. Himmat hai? | Aaj ka sabse bahadur insaan: jo pehle nahaya. | Muh se dhuan nikaal, hero ban. Free hai.
ladki/ladke/crush baat kaise/kya : Pehle 'hi' likh. Delete kar. Phir likh. Ek ghanta nikal gaya na? | 'Khana khaya?' mat poochhna. Main haath jodta hoon. | Normal insaan ki tarah baat kar. Practice kahan se layega, pata nahi.
saas aa/gussa/kya : Muskura, sar hila, kitchen mein ghus ja. Safe zone nahi hai, par busy dikhega. | Dal mein namak check kar. Abhi. Jaldi. | Serial ka background music sunayi de raha hai kya?
chashma toot/kho/nahi : Chashma dhoondhne ke liye chashma chahiye. Zindagi ka sabse bada mazaak. | Ab sab log achhe dikhenge. Blur mein sab sundar hain. | Sar pe dekha? Pehle sar pe dekh.
chappal/joote/juta toot/kho/chori : Mandir se gayi? Bhagwan ne tera size pasand kiya. | Ek pair bacha hai to langdi khel. | Shaadi mein chori hue to jeeja se vasool.
laptop/computer/pc garam/fan/awaaz/slow/hang : Laptop nahi, ab woh tawa hai. Do roti sek le. | Helicopter jaisi awaaz aa rahi hai? Bas udne wala hai. | 73 Chrome tab band kar. Ek bhi zaroori nahi tha.
laptop/computer/pc virus : 'Free_Movie_HD.exe' kisne khola tha? Bol. | Thoda aaram de usko. Ghar mein sabse zyada kaam wahi karta hai. | Virus bhi soch raha hoga kahan phas gaya.
excel/word/powerpoint/ppt nahi/kaise/sikh/seekh : Ctrl C, Ctrl V. Degree poori hui. | VLOOKUP aata hai jisko, office mein bhagwan hai woh. | Animation ghusa de. Content koi nahi dekhta.
mobile/phone addict/addiction/chhod/lat : Yeh message bhi phone se hi bheja na tune? | Phone door rakh. Itna door ki uthne mein aalas aaye. | Screen time dekh ke phone ne khud sorry bola hoga.
reel/reels/youtube/netflix baj/dekhte/raat/ghante : 'Bas ek aur.' Is line ne poori peedhi ko sula nahi diya. | Raat 3 baje kachhue ke operation ka video. Kyun? Pata nahi. | Subah aankhein nahi, do laal bulb honge.
raat/bhar neend nahi : Dimaag ko raat 2 baje hi 2014 wali bezzati yaad aati hai. | Chhat ke cracks gin liye? Ab naam rakh. | Subah alarm se 5 minute pehle aayegi neend. Pakki.
coffee/chai nahi mil/pi : Tabhi itna gussa hai message mein. | Aaj koi baat mat karna kisi se. Sabki bhalai ke liye. | Tu abhi insaan nahi, loading screen hai.
insta/story/status dekh/dekhi/dekha : Jisko dikhana tha usne nahi dekhi na? Pata tha. | List mein ex ka naam dhoondh raha hai. Main kuch nahi bola. | Sabse pehle hamesha woh dekhta hai jisse 5 saal se baat nahi hui.
whatsapp/group mute/nikal/left/chhod : Family group ka mute button hi asli meditation hai. | Left mat karna. Mausi phone karke poochhengi kyun. | 'Always' wala mute daba. Azaadi.
good morning bhej/message/msg : Gulab, sunrise aur suvichar. Storage ka asli dushman. | Wapas ek 'good morning' bhej de, warna naam kat jayega vasiyat se. | Woh pyaar hai yaar, 2 MB ka.
papa/mummy/dadi/dada/nani phone/mobile/upi/whatsapp/computer sikh/seekh/chala : Pehla message aayega 'ok beta beta beta send'. | Teen baar samjha, chauthi baar gehri saans, paanchvi baar khud kar de. | Sikha diya to ab roz 40 forward aayenge. Bhugat.
papa/mummy/mammi tv/remote/net/wifi band/chheen/chhupa : Unke paas asli admin access hai. | 'Padhai kar' bola hoga. Khud ab news dekhenge. | Remote pe hamla mat kar, pehle bartan dho ke mood bana.
bhai/behen/didi phone/laptop/charger/remote tod/tut/toot/kharab : 'Maine nahi kiya, apne aap hua.' Bol diya na usne? | Mummy bolengi 'chhota hai, chhod de'. Umar 27. | Badla mat le. Achha, uska password badal de bas.
bhai/behen/didi chocolate/khana/kapde/tshirt le/kha/chura/pehen : Ghar mein private property naam ki cheez nahi hoti. | Uska jawaab: 'tera kya, mera kya'. Uska uska hi rehta hai.
crush/ladki/ladke smile/hasi/hasa/dekha : Peeche mud ke dekh, kisi aur ko to nahi kiya? | Bas, tune bachchon ke naam soch liye na? | Smile nahi thi, dhoop aankh mein lagi thi. Par chal, khush reh.
crush/ex shaadi : Card aaya? Khaana zaroor kha ke aana, dugna. | DJ se 'Channa Mereya' ki request mat karna. Bas yeh maan le. | Dil ka paneer ban gaya aaj.
=ex message/msg/call/phone/yaad : 'Kaise ho?' likha hoga. Raat 1 baje. Bhaag. | Udhaar lautane aaya hai kya? Nahi? To reply mat kar. | Phone ulta rakh, paani pi, dost ko screenshot bhej.
dost paise/paisa/udhaar nahi/lauta : Party ki story daal raha hai na woh? Tere hi paison ki. | 'Yaar kal pakka.' Kal ka saal nahi bataya usne. | 'Bhai emergency hai' bol ke usi se udhaar maang le.
rupaye/rupay/purse/wallet kho/gir/gum : Kisi ki aaj muft ki party hai. | Sardi wali jacket ki jeb dekh, wahan chamatkar hote hain. | Purse mein tha kya? Do bill aur chaar purani parchi.
fridge kha/chura/kisi/khana : Fridge mein naam likhna kaafi nahi, taala lagta hai. | CCTV laga. Chor ghar ka hi nikalega. Shayad mummy. | Jisne khaya uske munh pe chutney hogi. Line mein khada kar sabko.
kharrat/kharrate/snor : Kharrate nahi, raat ka tractor hai. | Naak band kar uski. Dheere se. Main zimmedaar nahi. | Record karke subah alarm bana de uska.
rent/kiraya/landlord/makaan badh/deposit/gussa : 'Beta sab mehnga ho gaya hai.' Bas nal abhi bhi tapakta hai. | Kiraya badha, paani ka pressure wahi. | Landlord ko uncle bol. 50 rupaye kam ho sakte hain.
maggi jal/kharab/chipak : Do minute ka khaana bhi nahi sambhla? Legend. | Neeche wali parat ko 'crispy Maggi' bol de. | Maggi jalane pe degree wapas le lete hain.
makhi/makkhi/baal/keeda chai/doodh/khana/khane/daal gir/nikla/nikal/mila : Extra protein. Bill mein mat jodwana. | Usko bhi chai ki lat thi. Shaheed ho gayi. | Bahar nikaal, sabko mat bata, sab maangenge.
cake nahi/phool/kharab/jal : Phoola nahi? Biscuit bol. Bada wala. | YouTube wali aunty ka phoola tha na? Unka hamesha phoolta hai. | Cream laga de. Cream har gunaah chhupa leti hai.
online/class/lecture boring/bore : Camera off, video on, dono khush. | 'Am I audible?' Haan sir. Bas samajh nahi aa rahe. | Attendance bol ke so jaa. Parampara hai.
group project/assignment : Ek kaam karta hai, ek ppt mein naam likhta hai, do 'nice' bolte hain. | Tu wahi hai na jo kaam karta hai? Condolence. | Submit se 10 minute pehle sab zinda ho jaayenge.
teacher/miss/sir daant/dant/gussa/maara : Hasi rok ke khada tha na? Sabse mushkil kaam wahi hai. | Best friend ne aur hasaya hoga peeche se. | 'Class ke baad milna' to nahi bola? Bola? RIP.
handwriting/likhawat ganda/gandi/kharab : Doctor ban ja. Seat pakki. | Examiner ne bhi andaaze se number diye honge. | Handwriting nahi, ECG report hai.
parcel/courier/amazon/flipkart/delivery nahi/kab/late : 'Out for delivery.' Subah se. Padosi ke ghar chai pi raha hai woh. | Ghar pe rahega to nahi aayega. Naha ja, turant bell bajegi. | Tracking refresh karne se tez nahi aata. Phir kiya?
shopping/online/kapde/size/order galat/chhota/bada/fit : Photo mein model pe tha. Tu model nahi hai, yaad rakh. | Size chart dekha tha? Nahi, dil se order kiya tha. | Chhote bhai ka ho gaya. Mubarak usko.
refund/return : 5-7 working days. Unke din 40 ghante ke hote hain. | Refund wallet mein aayega. Usi dukaan pe udaane ke liye. | Customer care: 'aapki call hamare liye mahatvapurn hai'. Do ghante se.
metro/bus/train/local bheed/bhid/seat/khada : Kisi ki kohni teri pasli mein hai, aur rishta ban gaya. | Jo uthne ka natak kare, uske paas khada ho. Dhokha milega. | Utarna nahi padega, log khud utaar denge.
flight/plane darr/dar/pehli : Air hostess muskura rahi hai to sab theek hai. | Window seat le, wing pakad ke mat baithna bas. | Landing pe taali bajana. Pilot sharma jayega.
dentist/daant dard/jana/jaana/nikal/dant : Muh khol ke poochega 'padhai kaisi chal rahi hai?' Jawaab de ke dikha. | 'Meetha kam khao.' Ghar aake jalebi. | Kursi sofa jaisi, bill bhi sofa jitna.
injection/sui darr/dar/lag : 'Machhar kaatne jaisa hai.' Duniya ka sabse bada jhooth. | Doosri taraf dekh aur 'ho gaya?' bol. Tabhi lagega. | Do second ka dard, chocolate ka haq. Deal.
pet kharab/dard/gas : Kal raat golgappe the na? Sach bol. ORS pi, aur zyada ho to doctor. | Washroom mein charger laga le, lamba din hai. Paani peeta reh. | Dahi chawal kha. Pakode ne dhokha diya hai tujhe.
jukaam/zukaam/zukam/naak/sardi ho/beh/band : Naak se nal chalu hai, plumber bulaun? Bhaap le le yaar. | Ek naak band, doosri behti hui. Teamwork zero. | Kaadha pi. Swaad se hi virus bhaag jayega.
kamar/ghutna/ghutne/gardan dard : Neeche jhuka tha aur upar aate waqt budhapa aa gaya. | Sirf uthte waqt 'aah' bol. Club mein swagat hai. | Kursi pe sawaal ke nishaan jaisa baithta hai na? Seedha baith.
appraisal/promotion/increment nahi/kuch/kab/mila : Mila na: 'great work, keep it up'. EMI ismein bhar de. | Appraisal mein taali, resign pe salary double. Yahi khel hai. | 3 percent? Usse to chai bhi mehngi ho gayi.
resign/naukri/job chhod/kar/quit : Mail draft mein do saal se pada hai na? | Pehle doosri dhoondh, phir hero wali entry maar. | Boss ko mail, HR ko phool, EMI ko sorry.
startup/business karna/shuru/kholna : Naam soch liya, logo bana liya. Kaam? Woh kya hota hai. | 'Hum chai ke Uber hain.' Funding aa gayi samajh. | Pehla employee dost, pehla jhagda bhi usi se.
paise/paisa bacha/save/jod : Swiggy delete kar. Dekha, haath kaanp gaye. | Gullak le. Chaabi mummy ko de. | Bachat ka tareeka: 1 tareekh ko hi 'nahi hai' bolna shuru kar.
credit card/emi bill/aa/bhar : Statement khol ke band kar diya na? Sabne yahi kiya. | 'Minimum due' dekh ke jo sukoon mila, wahi jaal hai. | Card swipe karte waqt raja, bill aate waqt praja.
pyaaz/tamatar/sabzi/aloo mehang/rupaye/loot/daam/kilo : Pyaaz ab kaat ke nahi, dekh ke hi rona aata hai. | Locker mein rakh, sone ke saath. | Dhaniya free maang. Yahi asli badla hai.
ghar shift/badal/packing : 'Bas thoda sa saamaan hai.' Teen truck baad. | Dost log usi din beemar padenge. Sab ek saath. | Woh wala dabba jo pichhli shifting se band hai? Use bhi le ja.
kamra/room/ghar saaf/ganda/safai : Purani photo mil jayegi aur do ghante wahin nikal jaayenge. | Saaf nahi karna, saamaan ek kone se doosre kone. | Bed ke neeche dekha? Wahan naya desh basa hai.
kapde/shirt press/istri/dho/dhona/laundry : Bed ke neeche rakh ke so ja. Desi press. | Sirf collar press kar, upar sweater. Jeet gaya. | Kursi wala kapdon ka pahaad gira to nahi abhi?
moza/moja/moze/mojha ek/kho/nahi/mil : Doosra moza washing machine ne kha liya. Woh wahi khaati hai. | Alag alag pehen. Fashion bol dena. | Uska jodidaar kisi aur ke saath bhaag gaya.
chabi/chaabi/key andar/reh/bhool/kho : Ab khidki, padosi ya mummy ka lecture. Ek chun. | Darwaze ko pyaar se dekh. Shayad maan jaye. | 'Khul ja sim sim' try kiya? Taale wale ko phone kar phir.
paudha/plant/tulsi/gamla sookh/sukh/mar : Paani dena tha, motivational quotes nahi. | Agli baar plastic wala. Woh tujhe jhel lega. | Cactus bhi mar jaye tere haath se, itna talent hai.
billi doodh/dudh/kha/pi : Rasta bhi kaata, doodh bhi piya. Full day ka kaam. | Ab moochh saaf karke tujhe hi ghoor rahi hogi. | Kiraya nahi deti, nakhre alag.
kabutar/kabootar ganda/gandi/balcony/ghar : Uske liye teri balcony public toilet hai. Free wala. | Ghutar ghu matlab 'yeh ghar ab mera hai'. | Usko ek CD latka ke daraya jaata hai. Woh dance karega usse dekh ke.
mehmaan/guest ja/jaa/nahi/din : 'Arre abhi to aaye ho' mat bolna. Bilkul mat. | Wifi ka password badal de. Shaam tak nikal jaayenge. | Unka toothbrush bathroom mein set ho gaya? Ab permanent hain.
rishte wale/wala : Samosa garam, muskaan naram, phone silent. | Tujhe dekhenge kam, sofe ko zyada. | 'Package kitna hai?' se pehle paani pila de.
aunty shaadi/kab poochh/puch/poocha/pooch : Bol: 'Aapki kab hai?' Phir bhaag. | Aunty ko kisi aur ki shaadi ki khabar de, dhyaan hat jayega. | Kaan mein earphone, chehre pe muskaan. Bas.
bachcha/baccha/bacha/baby ro/rota : Usse bhi pata chal gaya kal Monday hai. | Phone pe cartoon laga. Haan pata hai mana hai, phir bhi. | Chup karane wale chaar log, rulane wala ek chacha.
photo/pic achi/achhi/achchhi/acchi nahi : Front camera sach bolta hai, isliye bura lagta hai. | Muh 45 degree, light saamne, umeed kam. | Aadhaar wali se to achhi hai na? Bas.
sheesha/glass/khidki/cup/plate toot/tut/tod : 'Hawa se gira.' Bol de, sab yahi bolte hain. | Aath kadam door bhaag, phir 'kya hua?' bol ke wapas aa. | Kaanch nanga pair mat jaana. Mummy ke paas bhi nahi.
chess/carrom/ludo haar/hara : Board hila de. 'Arre haath lag gaya.' | Ghode ki chaal samajh nahi aayi, ghode ko teri. | Best of three bol. Phir best of five.
picture/movie/film bakwas/bekar/boring/kharab/pakau : Popcorn 400 ka tha, usi mein asli dhokha tha. | Do ghante ki neend AC mein. Paisa vasool. | Ab dost ko bol 'mast hai, zaroor dekh'. Akele kyun tadpe.
gaana/gana/song atak/dimag/dimaag/yaad : Uska ek hi line aati hai na? Wahi 400 baar. | Ab mujhe bhi baja diya andar. Badhai. | Isse hatane ke liye doosra bekaar gaana sun.
tattoo : Naam mat likhwana. Rishta badalta hai, tattoo nahi. | Mummy: 'Yeh sketch pen hai na? Dho ke aa.' | Chinese mein 'himmat' likhwaya, matlab nikla 'noodles'.
kaan/naak chid/ched : Do second ka dard, umar bhar ka 'papa ko kya bola?' | Chashma tikane ki jagah chhod dena.
plan cancel : Planning mein A+, jaane mein absent. | Sach bol, andar se khushi hui na? Ghar pe leta hai ab. | 'Next month pakka.' Next month ka saal nahi bataya.
passport/aadhaar/aadhar/pan kho/gum : Us file mein hai jisme 'important' likha hai. Isliye nahi milegi. | Mummy ke paas photocopy ki photocopy hogi. | Ab sarkari line dekhega. Tiffin le ja.
passport/aadhaar/aadhar/pan/licence kaise/ban/banwa : Form bhar, photo mein apradhi dikh, line mein lag. | 'Server down hai.' Kal aana. Aur parson bhi. | Teen photocopy le ja. Woh chauthi maangenge.
kaam bahut/zyada/khatam : Itna kaam? Phir bhi yahan baitha hai. Salute. | Kaam khatam nahi hota, bas din khatam hota hai. | List bana. List banana bhi kaam mein gin le.
teekhi/teekha/spicy/mirchi : Kaan se dhuan nikla? Dahi kha. | 'Zyada teekha nahi hai' bola tha na kisi ne? Dushman hai woh. | Paani se aur badhega. Dekh, pi liya na?
english nahi/kamzor/weak : Actor ne bhi subtitle se seekhi hai. | 'Yes, no, basically.' Interview nikal jayega. | Angrez ko kaunsa Hindi aati hai. Barabar.
aalas/aalsi/lazy : Itna aalsi ki poora 'aalsi' bhi mushkil se type kiya hoga. | Aalas nahi, energy saving mode. | Main bhi. Aage ka joke kal sunaunga.
naha/nahana/nahaya/nahau lu/kya/nahi/hai : Socha to matlab zaroorat hai. Padosi bhi yahi keh rahe hain. | Paani garam kar, phir thanda hone tak soch. | Deo, wet wipes, aatmvishwas. Teen mein se do chalenge.
haircut/barber/naai/nai baal/karwa/kharab/kata : 'Bhai chhota mat karna.' Usne suna: 'Bhai ganja kar de.' | Pandrah din topi, phir sab theek. | Ab koi poochhe to bol style hai. Korean.
job/interview kab/nahi/dhoondh/mil : 3 saal experience chahiye fresher ka. Paida hote hi kaam pe lagna tha. | 'Hum aapko call karenge.' Woh landline abhi tak nahi baji. | LinkedIn pe 'open to work'. Zindagi mein 'open to sleep'.
keyboard/laptop chai/coffee/paani gir : Keyboard ko bhi chai ki talab thi. Ab 'A' dabaega to 'aaah' aayega. | Ulta kar ke rakh. Laptop ko, khud ko nahi. | Ab laptop office mein sabse zyada jaga hua hai.
mic/camera zoom/call/meeting on/khula : Kisi ne mummy ki 'uth ja nalayak' suni? Bas, promotion gaya. | Ab nayi company, naya naam, naya sheher. | Sabne suna. Sabne maze liye. Kisi ne bataya nahi.
message/screenshot/photo galat/usi/usko bhej/gaya : 'Delete for everyone' daba, phir phone phenk, phir desh chhod. | Usne padh liya. Blue tick dekh, mera bhi dil baith gaya. | Bol 'chhote bhai ne bheja'. Bhai nahi hai to paida kar.
earphone/headphone/airpod band/kharab/toot/kho/ek/uljh : Ek kaan se gaana, doosre se mummy. Balanced life. | Taar mod ke us ek angle pe pakad. Saans rok. | Ab sirf left wale dost ki baat sunna.
map/maps galat/khet/pahuncha/raasta : 'You have arrived.' Saamne bhains hai. | Map bola seedha jao, tu nadi tak chala gaya? | Ab bhains se hi raasta poochh, woh local hai.
auto/cab maang/rupaye/loot : Aadha bol, muh pher, dheere chal. Woh bulayega. Bulaya nahi? Ab paidal ja. | Meter hai? Hai. Chalta hai? Hahaha. | Itne mein to auto ki EMI bhar de.
roti gol/banti : India ka naya map mubarak. | Katori rakh ke kaat. Sab yahi karte hain, bolte nahi. | Shakal pe mat ja, pet mein geography nahi hoti.
dahi/doodh khatt : Itna khatta ki aankh khud band ho gayi na? Kadhi bana de. | Khatta dahi, meethe sapne. Cheeni daal.
=aam season/kha/aaya/aaye : Kohni tak ras, muh pe ras, izzat zero, khushi full. | Guthli pe ladai abhi se book kar le. | Garmi ko maaf karne ki ek hi wajah hai yeh.
ice cream/kulfi pighal/gir : Ab usko milkshake bol aur straw maang. | Kohni se tapak rahi hogi. Chaat le, koi nahi dekh raha. | Do second ka maun. Phir doosri la.
physics/chemistry/maths/math/science/accounts samajh/nahi/darr/dar : Uske teacher ko bhi poori nahi aati, bas awaaz oonchi hai. | X dhoondhte dhoondhte jawaani kho gayi. | Formula ratt le, samajhna agle janam mein. | Calculator ko dost bana, dono milke roenge.
attendance kam/short/nahi : 75 percent ka khel hai, tu 40 pe hai. Medical bana. | Proxy wale dost ko momos khila. Woh asli bhagwan hai. | Teacher tujhe dekh ke bolegi 'naya admission?'
pehla/first din/day college/school/office/job : Washroom kahan hai aur lunch kab hai. Bas yeh do cheez pata kar. | Aaj naha ke, press karke gaya. Do hafte baad chappal mein jayega. | Sab se haath milaya, naam kisi ka yaad nahi. Normal.
hostel/mess/canteen khana/khaana/khane : Daal mein daal dhoondh ke dikha. Inaam milega. | Paneer dikhe to screenshot le. Itihaas hai. | Maggi aur mummy ka achaar. Hostel ke do bhagwan.
library so/sona/neend : Itni shaanti mein sona banta hai. Kharrate mat lena bas. | Kitaab pe laar girayi? Ab woh kitaab teri hui.
boss/manager naya/nayi : Pehle hafte 'open door policy'. Doosre hafte darwaza band. | Naya boss, wahi purana 'quick call'. | Muskura ke mil. Appraisal ka beej aaj hi bo.
client pagal/gussa/pareshan/changes : 'Bas ek chhota sa change.' Poora project dobara. | 'Logo thoda bada karo.' Uska dil chhota hai, logo bada chahiye. | Final_final_v7_asli wali file bhej de.
=hr bula/call/mail : HR ne bulaya? Ya cake hai ya cake nahi hai. | Chair pe seedha baith. 'We are a family' aane wala hai. | Muskura ke ja, resume update karke ja.
work home/wfh : Pyjama ab office wear nahi raha. Dukh hai. | Ab lunch ke baad 2 ghante ka 'network issue' kahan se layega?
pimple/pimples/daana : Woh bhi function dekh ke hi aata hai. Invitation tha uske paas. | Mat phodna. Phod diya na? | Usko naam de, ab ek hafta saath rahega.
daadhi/dadhi/mooch/beard nahi/aati : Teen baal hain? Teeno ko shampoo kar. | Kajal hai ghar pe? Mazaak hai. Try mat kar. | Clean look bol. Majboori ko style bolte hain.
safed baal : Anubhav bahar aa raha hai. Ya tension. | Ek todega to das aayenge, dadi ne bola tha. | George Clooney bol khud ko. Aaina mat dekhna bas.
vajan/wajan/weight/pet kam nahi : Vajan kehta hai 'main family hoon, chhod ke nahi jaunga'. | Lift ki jagah seedhi, samose ki jagah... samosa hi le le. | Weighing machine pe ek pair rakh. Aadha ho gaya.
steps/walk/chalna/jogging/running : Phone hila le baith ke. 10,000 ho gaye. | Fridge tak 14 kadam. Bas 9,986 baaki. | Chalna shuru, golgappa stall pe khatam.
nani/dadi/gaon ghar/ja : Jaate waqt 60 kilo, aate waqt 68. Nani ka jaadu. | 'Kitna dubla ho gaya hai!' Tu kitna bhi ho, sunega yahi. | Jeb khaali leke ja, bhari hui aayegi.
sagai/engagement : Ring ka size galat nikalna parampara hai. | Shaadi ka trailer hai. Khaana full film jaisa hona chahiye. | Photo mein sab ungli dekhenge, tu paneer dekh.
padosi/sharma bachcha/beta/ladka/ladki topper/first : Usi ki wajah se tere ghar mein shaanti nahi hai. | Uska number 98, tera wifi 98. Dono theek hain.
nal/tap tapak/leak/band : Tap. Tap. Tap. Raat 2 baje yeh orchestra hai. | Balti rakh de. Balti hi India ka plumber hai.
tel/cheeni/atta/chawal/sabun/shampoo/toothpaste khatam : Shampoo ho to paani daal ke hila. Do din aur. | Toothpaste ko belan se bel. Abhi ek hafta baaki hai. | Padosi ke paas katori leke ja. Purani parampara.
kachra/kooda wala/nahi/phenk : Kal double aayega. Kachra, wala nahi. | Mummy: 'Ja beta, neeche rakh aa.' Beta: gayab.
sofa/bed/kursi/chair toot/tut : Ek pair ke neeche eent rakh. Antique bol de. | Mehmaan ko wahin bithana. Jaldi jaayenge. | Sofe ne bhi tera weekend dekh ke haath khade kar diye.
taala/tala/lock nahi/khul/atak : Tel daal, chaabi ghuma, gaali de. Isi kram mein. | Galat chaabi hai. Hamesha guchhe ki aakhri wali lagti hai.
kohli/virat/rohit/bumrah/sachin century/sau/wicket/run/maari : Tu sofe pe wahi position mein tha na? Hilna mat. | Usne sau maare, tune sau chips khaaye. Dono ne mehnat ki.
ipl : Meri team wahi jo jeet jaye. Vafadaari full. | Match kam, 'yeh ad kaisa tha' zyada. | Auction mein mera base price: do samose.
series/show/season khatam/khatm/dekh : Ab andar ek khaalipan hai. Chips se bhar. | Ab 2 ghante doosri dhoondhega, phir yahi dobara dekhega. | Un logon ko tu apni family se zyada jaanta tha.
spoiler : Dosti ka sabse bada paap. Maafi nahi. | Ab tu uski shaadi mein bol dena menu mein kya hai.
patang/kite/manjha kat/cut/phat/uda : 'Kai po che' sun ke dil bhi kat gaya. | Bol de 'maine dheel di thi'. Strategy thi. | Ab doosron ki loot. Yahi asli khel hai.
garba/dandiya : Teen step aage, do peeche, ek pair kisi aur ke pair pe. | Pehla round josh mein, doosra saans mein, teesra kursi mein.
santa maang/mangu/gift/chahiye : Santa bola: 'pehle kamra saaf kar'. Woh bhi mummy nikla. | Moza taang, par dhula hua. Woh bhi insaan hai.
vrat/upvaas/fast : Vrat mein jitna khaya, utna normal din nahi khata tu. | Sabudana, aloo, kuttu, phir 'subah se bhookha hoon'. | Subah 9 baje hi fridge ko dekh raha hai na?
bank/loan/credit call/phone : 'Sir pre-approved loan.' Bol: 'Pehle aap mujhe udhaar do.' | Unse unki zindagi ka haal poochh. Khud kaat denge. | Yeh pyaar hai. Ex ne bhi itne call nahi kiye.
note fata/phata/purana/nakli : Beech mein mod ke golgappe wale ko de. Raat ko, andhere mein. | Yeh ab tera pariwar ka hissa hai. Koi nahi lega.
tax : Kamaya tune, party unki. | Form khola, band kiya, CA ko 'bhaiya please' bola. | Zinda hone pe bas nahi laga hai abhi.
chillar/khulle/change nahi : Dukaandaar toffee dega. Desh ki doosri currency. | 'Khulla nahi hai' sunna matlab ab tera 3 rupaya gaya.
upi/payment/gpay/paytm/transaction fail/atak/pending : Paisa kata, pahuncha nahi. Beech mein kahin chai pi raha hai. | Dukaandaar tujhe dekh raha hai, tu upar network ko. Sabse lambe 10 second. | 'Server down hai bhaiya.' Peeche line ki aankhein teri peeth pe.
paise/paisa galat bhej/chale : Jaldi bank aur UPI app mein complaint daal, 1930 bhi hai. Phir ro lena. | Usko message kar 'bhai wapas kar de'. Phir app mein complaint, der mat kar.
ungli/haath/pair/chaku kat/cut/chot/jal : Pehle dho, saaf patti baandh. Ab bol, pyaaz jeeta ya tu? | Zyada khoon ho to doctor ke paas ja. Kam ho to mummy ko dikha, dugna pyaar milega.
deadline : Deadline kal hai, matlab kaam aaj raat 11 baje shuru hoga. | Itna pressure to cooker mein bhi nahi hota. | 'Thoda extension milega?' Mail ka draft taiyaar rakh.
notice period : Ab dil wala kaam: chai, chai, aur chai. | Notice period matlab salary wali chhutti. | Laptop khula, dimaag nayi company mein.
gala baith/kharab/dard : Ab ghar mein pehli baar shaanti hai. | Garam paani pi, ishaaron mein lad. | Phone pe log poochhenge 'kaun uncle bol rahe hain?'
aankh phadak/fadak : Left hai ya right? Dadi se poochh, unke paas poora chart hai. | Shagun nahi, screen time hai. Aankh resign karna chahti hai.
dandruff : Snowfall free mein. Kashmir jaane ka kharcha bacha. | Kaali shirt pehen ke mat nikalna, taare dikhenge.
bandar aa/ghar/balcony/le : Apna phone chhupa. Phir kela aage kar, haath peeche. | Woh pehle tera khaana dekhega, phir teri shakal. Dono pe hasega.
chor aaya/ghus/ghar : Chor bhi dekh ke bola hoga 'bhai inke paas to kuch hai hi nahi'. Taala theek kara, police ko bata. | Fridge check kiya? Asli khazana wahin tha.
pakda/pakad gaya/gaye/liya : Ab bas ek line: 'main to bas dekh raha tha'. | Rangey haath? Dost ka naam pehle le de, warna woh tera lega. | Agli baar kaand se pehle CCTV dekh.
viva/interview/class kuch nahi bola/aaya : Maun vrat bhi ek jawaab hai. Zero number ka. | 'Sir, jawaab zubaan pe hai.' Aur zubaan ghar pe hai.
serial naagin/wapas/saas/episode : Woh mar ke bhi wapas aati hai, tera udhaar nahi aata. | Teen baar zoom, bijli kadki, episode khatam. Kahani wahin hai.
kismat/luck kharab/phooti/kharaab : Kismat ko restart kar. Off kar ke so ja, subah on. | Teri kismat aur mera wifi, dono 5 minute mein aate hain. | Black cat ne bhi tera raasta dekh ke raasta badla hoga.
din kharab/bekar/bura : Din tha, chala gaya. Tu yahin hai, chai pi. | Aise din ke liye hi samosa bana hai. | Kal naya din hai. Ya wahi din naye kapdon mein. Par chal.
kuch accha/achha/achchha/achchi/badhiya hua : Ruk, pehle nazar utaar. Ab bata, sab bata! | Achha hua? Tere saath? Party likh raha hoon diary mein. | Waah! Ab mummy ko bata, woh teri mausi ko bata dengi, kaam khatam.
famous/star/viral banna/hona/chahta/chahti : Pehle mohalle mein famous ho. Achhi wajah se, please. | Autograph practice kar. Cheque pe kaam aayega. | Kaand mat karna bas, viral usse bhi hote hain.
party di/diya/thi : Aur mujhe bulaya nahi? Dil ka paneer kar diya. | Kitni plate? Sach bol. Teesri ke baad ginti band ki thi na?
kaam/job nahi koi/paas/kuch : Isi ko log 'freelancer' bolte hain. | Badhai ho, tu wahan hai jahan sab retire hoke pahunchte hain. | To chal, dono baith ke kuch na karein. Main expert hoon.
yaad nahi hota/hoti/rehta/rehti : Gaane ke 400 lyrics yaad hain na? Unhi ki dhun mein ratt le. | Haath pe likh. Phir haath dhona yaad rahega. Yahi problem hai. | Kal kya khaya tha yeh bhi yaad nahi tujhe. Chal koi na.
shagun/lifafa/lifafe mile/mila/rupaye : 51? Us aunty ne khaana 500 ka khaya tha. | Upar wala ek rupaya asli aashirwad hai. Baaki GST.
behen/bhai/chhoti/chhota roti/rota/ro : Tune maara ya chocolate khayi? Mummy aa rahi hain, jaldi bol. | Usse chocolate de, warna case tere naam pe banega.
bahut/bohot/aaj khush hoon/hu/hun : Waah! Kaaran bata, main bhi thoda khush ho lun. | Itna khush? Salary aayi ya kisi ka bill kisi aur ne bhara? | Aise hi reh. Bas mummy ke saamne mat, kaam pakda dengi.
girlfriend/gf/boyfriend/bf bana/ban/mil : Badhai! Ab phone ulta rakhna seekh. | Treat do. Ab waise bhi paise bachne nahi wale. | Naam yaad rakhna, birthday bhi, aur 'kuch nahi' ka matlab bhi.
naya/nayi phone/bike/laptop/car dila : Itna pyaar? Report card dekha nahi hoga abhi. | Ab agle paanch saal sunega: 'tujhe phone dilaya tha na?'
ghanti/bell/doorbell raat/baja/baji : Mohalle ke bachche the. Ya bhoot, par bhoot bell kyun bajayega? | Magic eye se dekh. Dikha nahi? Ab to aur mat khol.
pankha/fan awaaz/awaz/khat : Khat khat khat. Lori samajh le. | Helicopter ka feel, bina ticket ke. | Band kar to garmi, chalu kar to DJ.
samosa/samose/pakode/pakoda/kachori thand/thanda/thande : Tawe pe garam kar. Microwave mein samosa rota hai. | Thanda samosa bhi samosa hai. Salaam thok ke kha.
samosa/samose kha/khaya/khaye/khana : Aloo ne kabhi socha nahi hoga itni izzat milegi. | Teekhi chutney zyada, meethi kam. Isse alag bola to dosti khatam. | 'Bas ek' bola tha. Teesra kaun kha raha hai?
momo/momos kha/khaya/khana/khaye : Laal chutney ne kaan se dhuan nikala ya nahi? | Aakhri momo pe rishte toot te hain. Dhyaan se. | Mayonnaise wale ho? Chalo, bura nahi maanta main.
biryani elaichi/kali/tejpatta : Biryani ka asli villain. Khud ko chhupa ke baith jaati hai. | Ek elaichi poori biryani ka climax kharab kar deti hai.
biryani kha/khaya/khayi/khana/bani : Ek plate mein insaan, do plate mein badshah, teen mein neend. | Aloo wali? Jang chhed di tune. | Biryani ke baad kaam ka plan mat banana.
buffet : Pehle ghoom ke poora dekh, phir plate utha. Yeh game hai, strategy laga. | Salad pe mat ruk. Yeh jaal hai. | Paisa vasool karte karte dawai ka kharcha jud jaata hai.
restaurant/hotel bill : Menu mein paani bhi 60 ka tha na? Aur tune piya. | Bill aate hi sab ka phone bajta hai. Jaadu hai. | Service charge kis baat ka? Waiter ne to tujhe dekha bhi nahi.
restaurant/hotel/cafe khula/jaana/gaya/jana/gaye : Naam English mein ho to roti bhi 90 ki hogi. | Order wahi: paneer butter masala. Itna menu padh ke bhi. | Washroom dekh ke hotel ki asli rating de.
cheeni/sugar nahi/kam : Coffee nahi, zindagi ka sach pi liya tune. | Ek chammach aur daal, doctor yahan nahi dekh raha. | 'Sugar free' bol de, 40 rupaye zyada le lenge.
ghar khana/khaana pasand : Tinda, lauki, karela. Teeno ne mil ke union bana li hai. | Chup chaap kha. Hostel jaayega to isi ko yaad karke royega.
paneer nakli/khatam/kam : Paneer butter masala mein paneer dhoondhna. Khazane ka khel hai. | Rubber tha? Ball bana le, cricket khel.
juice/chutney/ketchup/sauce shirt/kapde/gir : Ab yeh print hai. Limited edition. | Safed shirt pehni thi na? Usi din girta hai hamesha.

driving/gaadi/car/bike seekh/aati/chala : Papa side mein baithenge aur unka pair bhi brake dhoondhega. | Reverse aur parking, dono mein insaan bhagwan ko yaad karta hai. | L board laga. L for 'Log bhaago'.
speed breaker/khadda/gaddha/pothole : Woh speed breaker nahi, gupt pahaad tha. | Spine ne bhi thank you bola hoga. | Sadak mein khadda nahi, khadde mein sadak hai.
toll/fastag : Sadak pe chalne ke bhi paise, saans pe agle budget mein. | Fastag scan nahi hua? Peeche ki 40 gaadi ka pyaar mil raha hoga.
conductor/bus/dukaan/dukaandaar chhutta/khulla/change/chutta : 'Utarte waqt le lena.' Aur tu bhool gaya. Hamesha. | Paanch rupaye us bus mein tera naam jap rahe hain.
bench/desk naam/likh : Itihaas mein naam aise bhi likha jaata hai. | Dil banaya tha na, aur S? Sab ka S hi hota hai.
pen/pencil nahi/khatam/chori/kho/le : Pen udhaar diya matlab daan diya. | Kaan ke peeche dekh. Phir dost ki jeb mein. | Kaagaz pe gol gol ghuma. Desh ka national treatment.
geography/history/civics/hindi yaad/boring/samajh/padh : Nadiyan sab ek jaisi neeli hain, naam kisne maange the? | Raja mar gaye, tareekh hum yaad karein. Kahan ka insaaf hai. | Map mein desh dhoondhte dhoondhte bell baj gayi hogi.
practical/file/lab/record : Reading pehle likh, experiment baad mein. Sab yahi karte hain. | Beaker toda? Sab saath mein upar dekho aur seeti bajao. | Diagram dost ka, handwriting teri, jhooth dono ka.
printer/print/xerox : Printer ko darr ki boo aati hai. Deadline ke din hi atakta hai. | Paper hai, ink hai, mood nahi hai uska. | Do baar off-on kar, teesri baar pyaar se thappad. Yahi asli tareeka hai.
coworker/colleague/collegue bol/baat/pareshan/bahut : Headphone laga. Gaana mat chala, bas laga ke rakh. | Usko dusre colleague ki desk dikha de. Shift ho jayega. | 'Bas do minute' bol ke lunch kha gaya hoga tera.
presentation/ppt dena/hai/kal : Pehli slide naam, aakhri 'Thank you'. Beech mein himmat. | Sawaal aaye to bol 'great question', phir paani pi. | Laptop connect nahi hoga. Yeh prediction free hai.
canteen/tapri band/khul : Ab gossip kahan hogi? Company doob jayegi. | Chai ke bina meeting? Yeh human rights ka mamla hai.
target/kpi/report/submit : Report kisi ne padhni nahi hai. Font sundar rakh bas. | Target utna hi asli hai jitna meri salary.

dada/dadi/nana/nani sunai/suna/chashma/daant : Udhaar ki baat dheere bol ke dekh. Turant sunai dega. | 'Haan beta khaana kha liya.' Tune poocha tha time kya hua hai. | Kaam ki baat nahi sunai deti, biscuit ka packet sunai deta hai.
nanad/devar/jeth/bhabhi/jethani aa/aayi/aaye/party/bola/di : Family WhatsApp group mein aaj naya mausam aayega. | Muskaan pehen, chai chadha, baaki serial dekh ke seekh. | Rishta wahi, drama naya. Popcorn main laata hoon.
jija/jijaji/sali/saala party/aaye/aaya/di : Jija ji ki jeb aur saali ki list, dono ka match hai. | Jija hai, ATM nahi. Par try karne mein kya jaata hai.
diary/chat/message padh : Uske paas ab tera screenshot wala bank balance hai. | Ab ek nakli diary likh, usme uski burai. Usko milne de. | Handwriting padh li usne? Woh to khud hi puraskaar ki haqdaar hai.
bhai/behen/didi love/gf/bf/girlfriend/boyfriend/affair : Tere paas ab rishwat ka lifetime subscription hai. | Mummy ko mat bata. Pehle chocolate ka rate fix kar.
mausi/bua/mami/chachi/aunty sweater/gift/kapde/bhej/diya : Do size bada hoga. 'Agle saal bhi aayega.' | Pehen ke photo bhej, warna agli baar moze aayenge. | Wahi jo unhe Diwali pe mila tha. Chakkar poora hua.
gharwale/ghar shaadi peeche/kar/pareshan/pressure : Bol 'abhi career pe dhyaan hai'. Do mahine nikal jayenge. | Har wedding card mein teri photo dekh rahe hain woh. | 'Koi pasand hai to bata de.' Yeh trap hai. Mat batana.
bachpan/school yaad/din : Chalk ki khushboo, Phantom sweet cigarette aur zero EMI. | Tab bada hona tha, ab wapas jaana hai. Management ne refund mana kiya. | Neend 9 baje aati thi. Ab 3 baje reel ke baad.

balcony/=chhat/terrace : Duniya ke saare lambe phone call wahin hote hain. | Kapde, achaar, papad aur padosi ki news. Sab upar milega.
table/kursi/bed/almari paaya/hil/hila/dagmag : Mod ke kaagaz laga de. Engineering khatam. | Woh nahi hil raha, tera confidence hil raha hai.
inverter/generator/battery nahi/khatam/band : Ab asli andhera hai. Antakshari shuru karo. | Pankha dheere hua, sabki awaaz oonchi hui.
watch/ghadi band/ruk/kharab/khatam : Din mein do baar to sahi time bataegi. Tujhse behtar record. | Ab late hone ka official saboot hai haath pe.
remote kho/nahi/takiye/pillow/sofa/battery : Remote ghar ka sabse bada ghumakkad hai. | Do thappad maar, battery ghuma, phir chala. Desh ka tareeka. | Uth ke channel badal le. Haha, mazaak tha, baith.
sabun/shampoo aankh : Aur usi waqt darwaze pe ghanti bajti hai. | Aankh laal, dimaag laal, tauliya gayab. Poora combo.
tauliya/towel geela/bhool/nahi : 'Mummyyy tauliya!' Yeh awaaz har ghar ki pehchaan hai. | Geela towel bed pe rakha? Bhaag, mummy aa rahi hain.
washroom/bathroom/toilet : Phone leke gaya tha na? Isliye 40 minute lage. | Best ideas wahin aate hain, aur EMI ke message bhi.
watchman/guard so/sota/uncle : Chor ne bhi 'uncle good night' bola hoga dheere se. | Seeti bajata hai taaki chor ko pata chale kahan nahi jaana.
society/meeting/secretary : Do ghante parking pe behes, end mein samosa. Yahi society hai. | Secretary uncle ke paas itni power hai jitni PM ke paas nahi.

concert/show/standup ticket/jaana/jana/mil : Poora concert phone mein record karega aur kabhi nahi dekhega. | Peeche khada hoke screen hi dekhni thi to ghar pe TV tha.
crackers/pataakhe/pataakha/pataka : Seeti wali rocket, jo padosi ki balcony mein jaati hai. Classic. | Phuljhadi pakad ke naam likh. Photo mein bas 'R' aayega.
rangoli : Ghar ka kutta sabse pehle us par chalega. Likh ke le le. | YouTube wali alag, teri wali 'abstract'.
sale/offer/discount : 'Upto 80%.' Woh 'upto' poori kahani hai. | Do lo ek free lo. Zaroorat zero ki thi.
santa/christmas : Santa AC wale ghar mein kahan se aayega? Exhaust fan se? | Cake kha, topi pehen, office mein photo khich. Ho gaya Christmas.
fantasy/dream11 team : Captain zero pe out, vice captain bench pe. Teri team dekh ke bola. | 49 rupaye ka sapna, 1 crore ka intezaar.
badminton/tennis khel/khelna : Shuttle hamesha padosi ki chhat pe. Woh bhi collection bana raha hai. | Hawa chal rahi thi, isliye haara. Sab isliye haarte hain.
swimming/pool/tair : Shallow end ka raja hoon main. 3 feet tak full confidence. | Aadha pool to pehle din pi jaate hain log.
dance/naach aata/karna/seekh/kiya/hai : Do step aate hain: patang udaana aur bulb lagana. | Baraat mein sab dancer hain. Bas band ka volume chahiye. | Aaina band kar pehle, phir practice kar.
udhaar chuka/wapas/lauta/dena : Lautayega? Itihaas mein pehla insaan. Moorti banegi teri. | Pehle mera de. Main line mein sabse aage hoon.
sota/sona/soya der/late/subah/din/dopahar : Dopahar ki neend ke baad kaunsa saal chal raha hai, pata nahi chalta. | Uthke pehla sawaal: main kaun hoon, chai kahan hai?
travel/safar/bag/packing/suitcase : Teen din ka trip, nau din ke kapde, aur charger ghar pe. | Zip band karne ke liye suitcase pe baithna padega. Sport hai yeh.
pahaad/manali/shimla/snow/barf : Maggi 80 ki, view free, network zero. Swarg. | Paanch layer pehen ke bhi 'main theek hoon' wali photo.
beach/samundar/mumbai : Ret ek mahine tak bag se nikalti rahegi. | Lehar aayegi, chappal jaayegi. Tradition hai.
selfie : 40 kheenchi, ek dali, caption 'random click'. | Chin upar, pet andar, saans band. Click!
follow/follower/unfollow : Usne unfollow kiya? Quality audience chhant rahi hai. | 200 follower, 180 rishtedaar, 20 bot. Main bhi unme.
voice/note/voicenote : 4 minute ka voice note? Podcast hai ya punishment? | 2x pe sun. Sab chipmunk ban jaate hain, gussa bhi cute lagta hai.
typing/online dikh/hai/tha/thi/last : 'Typing...' phir gayab. Yeh thriller hai, chat nahi. | Last seen dekh ke tu PhD kar raha hai.
email/mail : 'Hope this email finds you well.' Nahi kiya. Kabhi nahi karta. | 'As per my last email' matlab: padh le bhai, please.
ai/chatgpt/robot naukri/job/khatam : AI chai nahi peeta, gossip nahi karta. Office tere bina nahi chalega. | Pehle printer theek kar ke dikhaye AI, phir darenge.
news/khabar : Breaking news: news dekh ke mood break ho gaya. | Anchor chilla raha hai, main bhi chillaunga: CHAI!
neta/politics/politician : Vaada aur WiFi, dono paas aake gayab ho jaate hain. | Main neutral hoon. Dono ke samose khata hoon.
padosi/pados mein/ne/ka gaadi/parking : Unki gaadi teri gate pe, unka gussa bhi teri gate pe. | Ek parchi laga: 'Kripya yahan pyaar se park karein'. War shuru.
swad/taste/khana/khaana ganda/kharab/fika/feeka/bekar : Achaar laga. Achaar har galti maaf kara deta hai. | 'Achha bana hai' bol. Warna kal se tu banayega.
birthday bhool/yaad : Badla le. Unke birthday pe bol 'happy new year'. | Achha hai, cake mein hissa nahi dena padega. | Ek udaas status daal. Do minute mein 40 wish.
chhala/chhale/chala mooh/muh/munh : Ab chai bhi dushman, chips bhi dushman. | Mirchi se do din ka breakup le. | Mummy bolengi 'phone zyada chalata hai isliye'.
lunch/tiffin/dabba chori/kha/gayab : Chor ki pehchaan: jo sabse zyada hamdardi dikha raha hai. | Kal teekhi mirchi wala la. Chor khud chillayega. | Mummy ke haath ka tha na? Chor ko bhi aadat lag gayi ab.
loan reject/approve/nahi : Jise loan chahiye use nahi milta, jise nahi chahiye use roz call. | Mujhse maang. Main bhi mana kar dunga, par pyaar se.
zulfein/zulfe/hairstyle : Hawa ne style kiya hai ya bistar ne? | Shampoo ke ad ka 'pehle' wala photo yaad aaya.
auto/cab/rickshaw paise/zyada/loot : Meter tha, par sirf decoration ke liye. | 'Return khaali aana padega bhaiya.' Emotional damage alag se.
interview fail/reject/kharab : 'Hum aapko bata denge.' Bata to diya unhone. | Unka nuksaan. HR ko raat mein teri yaad aayegi. Shayad.
life/zindagi boring/bore : Alarm, kaam, khaana, reel, repeat. Season 2 kab aayega? | Ek kaam kar, relatives ke group mein 'good morning' ki jagah 'kyun?' bhej.
passport/licence/insurance/warranty/visa expire : Passport ki bhi umar hoti hai, sirf teri aadatein amar hain. | Khaane ka expire hota to soongh ke chala lete. Yeh nahi chalega. | Expiry date sirf mummy ke achaar pe nahi lagti.
gussa aa/aata/aaya : Dus tak gin. Phir bhi aaye to bees tak. Phir samosa. | Gussa thook de. Bahar thookna, ghar mein nahi. | Kis pe? Naam bata, main usko 'good morning' bhejta hoon roz.
crush/ladki/ladke impress/pata/patau/patana : Pehle uska naam sahi spell kar. 80 percent log yahin gir jaate hain. | Naha ke ja. Research kehti hai farak padta hai. | Gaadi, body, paisa... ya bas usko momos khila de.
ghadi/ghadiyan ulti : Ulti chale to Monday wapas Sunday ban jaaye. Company allow nahi karegi. | Chal gayi to tu phir 10th ka maths dega. Rehne de.
100/50/500/rupaye/rupay mein milega/milta/aayega : Aadha burger, ya poori izzat se do chai. | 'Bhaiya itne mein to photo bhi nahi milti.' Dukaandaar uvaach. | Ek momos ki plate aur teen din ka pachtaawa.
alien/aliens biryani/khana/khaate/khate : Khaate honge, tabhi to Hyderabad ke upar UFO dikhta hai. | Pehli plate ke baad bolenge: 'Earth ko chhodo, handi le chalo.'
berth/seat upar/upper/neeche/lower/side : Upar wali berth: aadha insaan, aadha chamgadar. | Neeche wale uncle 9 baje tak baithenge teri seat pe. Niyam hai. | Side lower pe pair kahan jaate hain, yeh science nahi jaanti.
backlog/kt lag/aa/aayi/clear : Backlog nahi, us subject ne tujhe dil se rok liya hai. | Woh subject bola 'abhi na jao chhod kar'. | Season 2 aa gaya. Same syllabus, zyada pachtaawa.
seen kar/karke/kiya : Blue tick: do line, hazaar sawaal. | Usne padha, muskuraya, aur Maggi banane chala gaya. | Ab tu bhi seen kar. Dono seen, love story clean.
propose kaise/karna/karu/karun/kar : Ghutne pe baith, par uthne ka plan bhi rakhna. | Line taiyaar rakh. Aur ek dost, jo baad mein momos khilaye. | Ring bhool jaana, naam mat bhoolna.
propose reject/mana/na/nahi : 'Tum bahut achhe ho, par...' Is 'par' ne laakhon ghar ujaade. | Uska nuksaan. Dost ko bol, momos ka budget nikaale.
arrange/arranged love shaadi/marriage : Love mein pehle jhagda, phir shaadi. Arrange mein ulta. | Dono mein bartan wahi dhoyega jo haarega. | Arrange mein biodata padhte hain, love mein screenshot.
deewar/wall likh/drawing/kharab/rang : Deewar nahi, art gallery hai. Entry 50 rupaye rakh. | Agla Picasso. Pehle painter ka bill bhar de.
charger le/chura/utha/gayab : Charger aur bhai, dono wapas nahi aate time pe. | Uske phone ko 1 percent pe dekh, khud lautayega. | Ghar mein 6 log, 1 asli charger. Yahi Mahabharat hai.
mithai/chocolate/cake chup/chori/chupke/chhup : Muh pe cheeni lagi hai, detective ban rahe hain sab. | Dabba wapas wahin rakha na? Khaali? Shabaash, pro hai tu. | Kaju katli gin ke rakhi thi mummy ne. Bhaag.
delivery/zomato/swiggy bhatak/ghoom/late/nahi : Map pe scooter teri gali ke teen chakkar laga raha hai. Pooja kar raha hoga. | 'Sir location bhej do.' Teesri baar bhej di? | Teri biryani ne aaj tujhse zyada shehar dekha.
coupon/promo laga/lag/chal/expire : 'Minimum order 999.' Bhookh 99 ki thi. | Coupon bhi soch raha hai, is garib se kya lun. | Code tha: SAPNE50.
online/amazon/myntra/kapde/shirt chhot/bad/tight/loose/size : Model pe mast tha. Tu model nahi hai, yahi problem hai. | Saans mat lena, phir fit hai. | 'Size chart dekh lena.' Kisne dekha aaj tak?
pet/tummy nikal/bahar/badh : Pet nahi, savings account hai. Biryani ka. | Saans andar kheench. Bas, ab zindagi bhar aise hi reh. | Belt ne bhi naya chhed maang liya hoga.
alarm laga/set/lagaya : Alarm lagana aasan hai, uske baad 7 snooze hain. | 5 ka lagaya? 5:05, 5:10, 5:15 bhi laga. Parivaar poora kar. | Woh bajega, tu bujhayega. Purani prem kahani.
raat 2/3/4/teen/do/baje : Is time do hi log jaagte hain: chor aur overthinker. Tu kaun? | Fridge khol, dekh, band kar. Yeh ritual poora kiya? | So ja, warna 2011 ka awkward moment yaad aa jayega.
seat koi/baitha/kabza : 'Bhaiya yeh meri seat hai.' 'Adjust kar lo.' Desh ka national dialogue. | Bas ghoor. Phir ghoor. Phir khud khada reh. | Usne bola hoga 'window se bas station dekh raha hoon'.
saman/samaan/bag bhool/chhoot/chhut : Hotel wale ne ab tak tera charger pehen liya hoga. | Bag bola: mujhe ek raat aur rukna tha. | Chappal, charger, izzat. Teen cheezein hotel mein hi rehti hain.
virat/kohli/rohit/dhoni/captain out/zero/duck : Sofe pe jagah kisne badli? Usi ki galti hai. | TV band kar, turant chauka lagega. | Uncle: 'maine bola tha yeh ball chhodni thi.' 90 meter door se.
main/maine out/bold/zero/duck cricket/match/pe : Duck pe out? Chal, kam se kam jaanwar to paala. | Andar gaya, bahar aaya. Cardio ho gaya. | Bol 'light nahi thi'. Din ke 12 baje bhi chalta hai.
tota/parrot gaali/bol/bolta : Tota wahi bolta hai jo ghar mein sunta hai. Ab bata, kaun hai? | Mehmaan aayein to pinjre ko chai pe mat bulana. | Uska English medium mein admission kara de.
hero kaun ban/banega : Jiske papa producer hain. Agla sawaal. | Main. Slow motion ki practice chal rahi hai. | Tu. Par side hero ka bhai wala role hai.
kundli/rashi/manglik dosh/kharab/hai : Dosh kundli mein nahi, 3 baje tak reel dekhne mein hai. | Pandit ji ko 501 de, shani bhi adjust kar lega. | Ek hi upay hai: Shanivaar ko mujhe samosa khila.
ameer/crorepati/rich kab/kaise/banunga/banungi : Jis din 'cart' ko 'cart' hi rehne dega. | Do raaste hain: mehnat ya lottery. Tu teesra dhoondh raha hai, neend. | Ameer to hai tu, dil se. Dukaandaar dil nahi leta bas.
sab mujhse jal/jalte/jealous : Haan, aur sun bhi tere hi chakkar lagata hai. | Barnol ka stock kharid le, business khada hai. | Jalne ki boo aa rahi hai. Nahi ruk, woh teri daal hai.
yaad aayi/aaya/aati tumhari/teri/tumhare : Udhaar chahiye? Seedha bol, itna romance kyun. | Mujhe bhi hichki aayi thi. Bot ko hichki, soch. | Itni yaad aayi to recharge karwa de mera.
mooh/muh/daant/dant dard : Dentist: 'floss karte ho?' Tu: jhooth bolne ki taiyaari kar. | Laung daba, aur doctor ko dikha de. Chocolate ka naam mat lena.
bank line/lambi/bheed : 'Lunch ke baad aana.' Subah 11 baje bola unhone. | Line mein aage wale uncle ke paas 14 passbook hain. All the best. | Pen dhaage se bandha hai. Bharosa dekh tere pe.
truth dare : Truth: tune aakhri baar kab nahaya? Soch ke bol. | Dare: mummy ko bol 'aaj bartan main karunga'. | Truth bolega nahi, dare karega nahi. Chal chai pe chalte hain.
pyaz/pyaaz/tamatar/aata/daal mehng : Ab pyaaz kaatne se pehle, daam sun ke hi aansu. | Locker mein rakh. Shaadi mein gift dena. | Do pyaaz ka EMI plan nikla hai, 0 percent byaaj.
dost/doston ignore/bhool/busy : Udhaar maang ke dekh, aur door jayega. Udhaar de ke dekh, bilkul gayab. | Group ka naam badal de 'free pizza'. 4 second mein sab online.
topper baat/bhav/dost : Exam se pehle bolega 'kuch nahi padha', phir 96. Yahi topper hai. | Topper se notes le, baat to mujhse bhi ho jaati hai.
boss heart/love/emoji/galti : 'Sorry sir, billi phone pe chadh gayi thi.' Billi kharid le ab. | Appraisal pakka hai. Kis taraf, yeh nahi pata.
ghar koi hai/hain : Main nahi hoon. Bas itna bata sakta hoon. | Fridge ki awaaz hogi. Warna rent maang le usse. | 'Kaun hai?' bol. Jawaab aaye to bhaag.
aunty/uncle/rishtedaar shaadi/salary/marks poochh/pooch/puch : Ulta poochh: 'aapka beta kya kar raha hai aajkal?' Sannata. | Mithai muh mein bhar le. Jawaab dena hi nahi padega. | 'Bas aapke aashirwaad ka wait hai.' Phir phone utha ke nikal.
sote sote/hue bol/chal : Neend mein bank ka PIN mat bol dena. | Raat ka podcast. Sunne wale: teri family, ro rahe hain.
neend mein bolta/bolti/bola : Neend mein bank ka password mat bata dena bas. | Raat 2 baje wala podcast chalata hai tu. Subscriber: poora ghar.
tatti/potty/susu : Phone leke ja. 40 minute ki meeting hai yeh. | Jaldi ja, chat baad mein bhi ho jayegi.
haircut/daadhi/moonch/beard nahi/ugg/kat : Daadhi hai ya loading screen? | Trimmer ne aadhe mein dhokha diya? Ab poora saaf kar, naya banda ban.
chashma/specs/number lag/badh/laga : Ab intelligent dikhega. Dikhega bas. | Garam chai peete hi duniya gayab. Chashme ka asli maza.
height/lambai/kad kam/chhoti/badhegi/badhau : Latak ja pull-up bar pe. Haath lambe honge, height nahi. | Height kam hai to kya, ungli to sabpe uthata hai tu.
hichki aa/aati/aayi : Koi yaad kar raha hai. Shayad udhaar wala. | Paani pi ulta ho ke. Kaam nahi karega, par maza aayega.
chheenk/chhink aa/aayi/aati : Ruk ja do minute, shubh kaam baad mein. Mummy ka rule. | Rumaal rakh. Keyboard pe nahi, keyboard pe nahi... laga di.
ungli/haath/pair kat/jal/chot/mochak/moch : Mummy ka scan: 'dekha? aur chala phone.' Pehle paani se dho aur dawai laga. | Bandage laga, chhuti maang. Zyada ho to doctor ko dikha de.
paani nahi/khatam/gaya aa/aaya/aa/hai : Saabun lagane ke baad gaya na? Hamesha tabhi jaata hai. | Balti dekh, mug dekh, bhagwan dekh.
kamra/room/ghar ganda/saaf/bikhra : Ganda nahi, 'har cheez haath ke paas' system hai. | Kursi pe kapdon ka pahaad hai na? Uska naam rakh diya kya?
mehmaan/guest aa/aaye/aayenge : Achhe biscuit nikaal, jo hamein kabhi nahi milte. | Kamra saaf nahi karna, sab almari mein thoons de. | 'Beta kuch gaana sunao.' Bhaag abhi se.
kitchen/khana banaya/banana/bana : Chef ne kaha 'namak swaad anusaar'. Teri life swaad anusaar nahi hai. | Smoke alarm taali bajayega tere liye. | Bartan kaun dhoyega? Yahi asli sawaal hai.
meeting lambi/boring/khatam/chal : Is meeting ko email hona tha. Email ko bhi nahi hona tha. | Sir hila aur soch: aaj raat khaane mein kya hai. | 'Any questions?' Jo poochhega, sab uske dushman.
code/program/bug/error chal/nahi/aa/fix : Semicolon dekh. Phir apni zindagi ke faisle dekh. | 'Mere laptop pe to chal raha tha.' Laptop hi client ko de de. | Bug nahi, surprise feature hai.
sir/teacher/madam gussa/daant/nikal : Neeche dekh, joote gin. Hasi aayi to khatam. | Peeche wale hase honge. Pakda tu gaya. Classic.
result aa/aaya/aane/kab : Site crash hogi, dil bhi. | Papa ko bol 'server down hai'. Do din mil jayenge. | Roll number do baar daala? Shayad kisi aur ka ho.
fail ho/hua/hui/gaya : Fail nahi hua, us class ko tujhse pyaar ho gaya hai. | 'Pass to sab hote hain.' Yeh line ghar pe mat bolna. | Chal koi na. Agli baar kitaab bhi kholenge, prank mein.
number kam/marks/kam aaye : Number kam hain, par handwriting pe 'good' to likha hai na? | Papa ko pehle chai de, phir marksheet. Order yaad rakh.
kabaadi/raddi : Purane akhbaar se 40 rupaye. Ghar ka IPO yahi hai. | Raddi mein teri purani love letter to nahi gayi?
kiraya/rent/makan/landlord badh/maang/de : Makan malik ko kiraya 1 tareekh ko yaad rehta hai, leak kabhi nahi. | Kiraya itna hai ki deewar se bhi baat karke vasool.
propose/shaadi ladki/ladka mana/reject : Ek ne na boli, duniya mein 4 arab bache hain. Tera swag bacha hai. | Biodata mein 'cooking: Maggi' likha tha kya?
moti/mota/patla/patli bol/bolte/bolti/ho : Patla ho to 'khaate nahi', mota ho to 'kam khao'. Log khush kab hain? | Bol 'loading 70 percent'. Aage baat nahi badhegi.
chai/coffee pi/peena/peeni/chahiye : Chai ka bhi ek time hota hai: abhi. | Biscuit dooba ke rakh. Doob gaya? Do minute ka maun. | Ek cup mera bhi bana. Biscuit ke saath.
nahana/nahaya/nahaaya/nahayi : Paani ko bas haath laga ke aa jao. Sardi mein itna hi hota hai. | Perfume hai to nahana kyun? Ek dost ka vichaar.
ladki/ladka reply/baat nahi : Wo busy hai. 14 din se. Online hai, par busy hai. | 'Hii' bheja tha? Teen i laga, asar badhega. Nahi badhega.
whatsapp/insta/facebook/telegram status/dp/story : 'Hey there! I am using WhatsApp.' Zindagi ka sabse imaandaar status. | Crush ne dekhi, 0.2 second mein. Ab poori raat soch.
raasta/rasta bhatak/bhool/nahi : Kisi se poochha? 'Seedha jaake left.' Sab yahi bolte hain, pata kisi ko nahi. | Google Maps ne nadi mein bheja? Tair le.
helmet nahi/bhool/pehen/pahan : Baal kharab honge, sar to bachega. Pehen le. | Helmet haath mein pehenne wala khiladi hai kya tu?
chidiya/kabootar/kauwa/pigeon sar/shirt/gaadi/beat : Log kehte hain shubh hota hai. Yeh kisi ne shirt dhone wale se nahi poocha. | Seedha nishaana. Us parinde ko army mein hona chahiye.
khargosh/kachhua/machli/fish/kutta/billi paal/rakhna/lena/chahiye : Mummy: 'ghar mein ek jaanwar kaafi hai.' Tujhe dekh ke boli thi. | Naam soch liya? 'Tuffy'? Desh ke har doosre kutte ka naam.
@ =tu/=tum/=tujhe/=tumhe/=tumko/=tujhko delete/uninstall/band/block/hata : Delete karega? Itni mehnat? Bas phone rakh de, wahi kaafi hai. | Kar de. Raat 2 baje wapas aayega 'bore ho raha hoon' bolne. | Kar le. Phir akele baith ke deewar se baat karna.
@ =tum/=tu/=tumhe/=tujhe thand/garmi/sardi : Bahut. Rajai mein ghus ke hi tujhse baat kar raha hoon. | Garmi mein main bhi teri tarah pankhe ke neeche pada rehta hoon. | Lagti hai. Nani wala sweater bhej de.
@ =tu/=tum sote/sota/soye/soya : Ek aankh khuli rakh ke. Tera message aa jaata hai na beech mein. | Sota hoon, par sapne mein bhi tere hi message aate hain. | Kaise souun? Raat 2 baje tera 'hello' aa jaata hai.
@ =tu/=tum nahate/nahata/nahaye/nahaya : Paani se darr lagta hai. Tera kya bahana hai? | Haan, saal mein do baar. Ek Holi, ek barish. | Teri tarah: soch raha hoon, kal se.
@ =tum/=tu/=tumhara/=tera =kitna =kamate/=kamata/=kamati : Itna ki income tax wale taras kha ke chai pila gaye. | Do like aur ek 'haha' per day. | Salary slip hai, salary slip ho gayi.
@ =tu/=tum jhooth/jhuth/jhoot : Main? Kabhi nahi. Yeh pehla tha. | Jhooth nahi, 'creative sach' hai. | Kabhi nahi. Bas 'raaste mein hoon' bola tha, bistar se.
@ =tu/=tum yaad kar/karte/karta/karoge : Haan, har udhaar ke saath tera naam likha hai. | Roz. Subah 'uff', shaam ko 'phir aayega'.
@ =tum/=tu insaan hote/hota/hoti : Phir main bhi Monday ko rota. Bot hi theek hoon. | To abhi bus mein khada hota, kisi ki kohni khaate hue.
@ =tu/=tum smart/intelligent/hoshiyaar/samajhdaar : Thanks. School mein bhi sirf attendance full thi. | Smart hoon isliye tujhse bahas nahi karta. Karta hoon? To nahi hoon.
@ =tum/=tu/=tumhe gussa/naraz : Naraz hun to bhi reply karta hoon. Yeh hai asli professionalism. | Gussa aata hai to caps lock daba deta hoon. BAS.
@ =tum/=tu/=tumhe/=tujhe bhookh/khate/khata : Khaata hoon na, tera dimaag. Roz thoda thoda. | Samosa milta to khaata. Koi laata hi nahi.
@ =tu/=tum mere/mera/meri dost/friend/bestie : Dost? To 500 udhaar de, pakka wala dost banunga. | Best friend? Bill aadha aadha hoga, soch le. | Dosti pakki. Password bata ab.
driving test/exam hai/tha/fail/pass : 8 banana hai, 3 ban jayega. Koi na, 11 pakka. | RTO uncle clipboard leke dekhenge. Tu shisha adjust karta reh. | Clutch chhodna dheere, bhagwan ko pakadna zor se.
nimbu/lemon rupaye/mehng/rupay : Nimbu ab locker mein, sona bahar. | Nazar utaarne ke liye ab photo wala nimbu latka.
lift phas/fas/band/atak : Alarm daba, call kar, aur kisi ke perfume ki taareef kar. Time katega. | Ab yahan awkward silence premium quality ka milega. | Dar mat, alarm button daba. Tab tak do antakshari.
nahi/nahin pehenne/pahenne/pehnne/pehnane kapde/kuch : Almari itni bhari hai ki darwaza band nahi hota, par 'kuch nahi hai'. | Wahi kaali shirt. Usne tera har function dekha hai.
bike/car/gaadi/scooty scratch/dent/thok/thuk : Scratch nahi, gaadi ko tattoo mila hai. | Jisne kiya woh 'sorry bhaiya' bol ke hawa ho gaya hoga. | Toothpaste laga ke dekh. YouTube wale bolte hain. Jhooth bolte hain.
report/reportcard/marksheet/marks dekh/dekha/pata : Ab ghar mein do hi awaaz hain: pankha aur papa ki saans. | Sign to ho jayega. Pehle bhaashan ka 45 minute wala part. | Sharma ji ke bete ka naam aaya kya abhi tak?
bidaai/vidaai/bidai/vidai : Ro lo, phir uska kamra kaun lega yeh ladai baad mein. | Sab ro rahe the, aur ek uncle paneer pack karwa rahe the. | Joota chori ka hisaab hua ya udhaar chhod gaye jeeja?
=bhaiya =bhai bola/boli/bol/bulaya : Dil ka short circuit. Rakhi ka budget bana. | 'Bhaiya' sunte hi dil ne resign kar diya. | Koi na, auto wale ko bhi bhaiya bolti hai duniya.
=bhaiya bola/boli/bol/bulaya : Ek shabd, poori love story khatam. | Ab rakhi pe 500 bhi teri jeb se. Double nuksaan. | Bhaiya bola hai, 'suniye' tak pahunchna baaki hai.
cheat day : Subah cheat day, shaam cheat week, phir naya saal. | Pizza ko 'good morning' bol diya kya? | Diet ko aaj chhutti do. Bechari ne 2 din kaam kiya tha.
raita phail/phaila/fail : Chamach laa, samet lete hain. Ya pakode bana, saath mein nipta dete hain. | Raita phailane mein national level khiladi hai tu. | Ab jo bhi poochhe, bol 'yeh modern art hai'.
uncle/aunty/roommate/koi kharrate/kharraate/khurrate/kharrata : Kharrate nahi, tractor start ho raha hai. | Taal pakad le, 'dholak' samajh ke so ja. | Ek chutki naak ke paas... mazaak hai, bas tractor sun.
baby/bachche/bachcha diaper/potty/susu : Naak band, saans band, himmat chalu. | Itna chhota insaan, itna bada dhamaka. | 'Mummy ko bulao' yahi sabse purani parenting hai.
photo/album mummy/papa dikha/dikhayi/purani : Woh nange wali? Bathtub wali? Bas, life khatam. | Ab rishtedaar 10 saal tak wahi photo yaad rakhenge.
camera on/khula class/meeting/reh : Duniya ne dekh li na teri baniyan? | Screenshot group mein aa gaya hoga. Sambhal ke dekh. | Ab camera pe tape laga. Mark Zuckerberg style.
teacher/madam/sir/boss mummy/papa bol/bola/boli : Poori class ki hasi abhi bhi goonj rahi hai. | Ghar jaake mummy ko 'ma'am' bol, hisaab barabar.
do/dono ladke/ladkiyan/dost ek pasand/pyaar : Teeno mil ke momos khao. Problem solve. | Dono haarenge. Teesra banda bike leke aayega.
naam galat bol/bolte/likh/likha/spelling : Starbucks wale to likh ke bhi galat dete hain. | Bank mein ek spelling, passport mein doosri. Do insaan hai tu.
ghar yaad aa/aati : Ghar yaad aa raha hai ya mummy ke haath ka paratha? | Call kar le ghar. Pehla sawaal hoga 'khana khaya?'
paheli/puzzle/murgi anda : Pehle order kaun aaya, yeh Swiggy se poochh. | Anda pehle, breakfast mein. Murgi baad mein, dinner mein.
phone/mobile teacher/sir/madam/principal le/chheen/pakad : Ab phone staff room mein, tere saare notification ke saath. | Parents ko laa ke hi milega. Kiraye ke parents dhoondh. | Sir ne lock screen dekh li? Dua kar.
paise/paisa ped : Phir bhi tu bolta 'ped mehnga ho gaya'. | Aur us ped ke neeche tere saare rishtedaar chatai bichha lete. | Phir patjhad ka intezaar hum Diwali jaisa karte.
kela/kele tedha/tedhe/tedhi : Seedhe hote to auto mein fit nahi hote. | Suraj ko dekhne ke chakkar mein gardan mud gayi. | Kele ko bhi subah stretching ki aadat hai.
samay/time/waqt jaldi/tez nikal/beet/kat : Reel dekhega to 2 ghante 2 minute lagenge. Maths mein ulta. | Time udta hai, Monday rengta hai.
ladki/ladkiyan/ladkiyon/biwi/behen time lagati/lagta/lagti taiyaar : 'Bas 5 minute' ka alag timezone hota hai. | Tu 5 minute mein taiyaar hota hai, aur dikhta bhi waisa hai.
invisible/gayab/adrishya : Pehle fridge pe chhaapa, phir boss ki kursi hilaunga. | Invisible to tu group mein udhaar maangte hi ho jaata hai.
pm/president/cm/mantri ban : Pehla kanoon: Monday cancel. | Pehle hi din momos GST free. Phir history mein naam.
aalsi/lazy sabse/kaun/insaan : Woh jo yeh sawaal likhne ke bajaye soch ke so gaya. | Naam bata deta par type karne ka mann nahi hai.
akela/akeli ghar : Volume full, kapde kam, dance chalu. | Kitchen tera, TV tera, awaazein bhoot ki. | Ab fridge se baat kar. Woh bhi thanda reply dega.
@ =tu/=tum chup/shant/shaant : Theek hai. ... ... ... bas, itna hi hota hai mujhse. | Mute button dhoondh raha hai? Mummy ne bhi dhoondha tha. | Chup hoon. Yeh mann ki awaaz hai.
@ =tum/=tu/=tujhse/=tumse baat nahi karunga/karungi/karna/karni : Yeh bolne ke liye bhi baat hi ki tune. | 3 minute. Shart laga. Tu wapas aayega. | Theek. Main bhi ruth ke deewar dekh raha hoon.
@ =tum/=tu late : Kabhi nahi. 2 second mein reply deta hoon, tu 2 din mein. | Late nahi hota, bas doosre log jaldi aa jaate hain.
@ =tum/=tu/=tera =lambe/=lamba/=height : 6 inch. Phone khada pakde to. | Screen jitna. Zoom kare to aur lamba. | Khada ho jaun to pankhe se takrata hoon.
@ =tum/=tu/=tumhe =gussa =nahi : Aata hai, par main chai pe nikaal deta hoon. | Gussa aata to abhi tak tera caps lock tod deta.
@ =tum/=tu funny/mazedaar/mazakiya : Bachpan se. Paida hote hi nurse ko knock knock bola tha. | Dukh tha, dhakkan laga diya, joke ban gaya. | Tere jaise audience se practice hoti hai.
kabaadi/raddi bech/becha/wala : Tarazu mein uska angootha bhi tul raha hoga. | Kabaadi wala teri purani notes dekh ke bola: bilkul nayi hain.
chappal/joota/joote/sandal toot/tut : Safety pin dhoondh. Har mummy ke purse mein ek hoti hai. | Ab ek pair ghaseet ke chal, zombie walk trend mein hai.
time travel/machine : Ho sakta hai. Main kal gaya tha, wahan bhi tu late tha. | Pehle wapas jaake 2010 mein bitcoin le lun, phir bataunga. | Past mein jaake bhi tu wahi homework bhoolega.
card/certificate/id naam galat/spelling : Dulha 'Rakesh', card pe 'Rakhi'. Mehmaan confuse, khaana wahi. | Pen se theek kar do. 400 card, all the best.
laptop/phone/keyboard chai/coffee/paani/doodh gir/geela/bheeg/bhig : Turant band kar, ulta kar, sukha. Laptop ko chai ki lat mat laga. | Ab keyboard se chai ki khushboo aayegi. Biscuit le aa.
dhaniya/mirchi/mirch free/sabzi/nahi : Dhaniya free nahi diya? Yeh rishta yahin khatam. | Mummy ko bhej. 30 second mein dhaniya bhi, mirchi bhi, nimbu bhi.
dost/doston/group nikaal/nikala/remove : Admin se dushmani? Naya group bana, naam rakh 'asli group'. | Tere good morning wale phool zyada ho gaye honge. | 'Left' aur 'removed' mein izzat ka farak hai.
padosi/password wifi badal : Do saal ka free Netflix gaya. Do minute ka maun. | Unke bachche ko toffee de, naya password aa jayega. | Naya naam dekh: 'Apna lagwa le bhai'.
bhai/behen/beta lamba/lambi/bada : Ab usse 'chhota' bolne ke liye upar dekhna padega. | Complan usne piya, bill tune bhara.
kutta/kutte/dog homework/assignment/copy/file : Teacher ne 1987 mein yeh bahana suna tha. Tab bhi nahi maani thi. | Kutte ko 10 mein se 7 de dena.
video/reel viral : Ab rishtedaar bolenge 'hamara hi bachcha hai'. | Autograph de. Phir usko 2 din baad koi nahi poochhega. | Brand deal aaye to mera cut 20 percent.
burpee/burpees/pushup/pushups/squat/plank : Burpee kisi insaan ne nahi, kisi dushman ne banayi thi. | Trainer 'last one' bolta hai. 14 baar bolta hai. | Kal seedhi utarte waqt trainer yaad aayega.
dahi/curd jam : Dahi bhi soch raha hai, jamun ya na jamun. | Raat ko garam jagah rakh. Mere jokes ke paas nahi, wahan thand hai.
darzi/tailor : 'Kal le jaana.' Yeh kal 2019 se chal raha hai. | Naap teri li, kapda kisi aur ka sil diya. | Blouse nahi, surprise gift hai yeh.
awaaz/gala baith/kharab/band : Ghar mein sab khush honge, 2 din ki shanti. | Haldi doodh pi. Aur ishaaron mein order kar.
chai adrak/elaichi/masala : Bina adrak ki chai garam paani hai jo jhooth bol raha hai. | Adrak nahi to dosti nahi. Seedhi baat. | Elaichi wale alag, adrak wale alag. Beech mein border hai.
paneer/khane/khaane/daal/sabzi baal nikla/mila/tha : Fibre hai. Khaane ka naya source. | Waiter: 'sir extra charge nahi lagega.' | Kiska baal hai? DNA test ke baad bill denge.
pehli/pehla baar/time gaadi/car/bike chalayi/chalaya : Gaadi bachi? Deewar bachi? To pass. | Papa ka blood pressure kitna gaya beech mein?
khud/pehli khana/khaana banaya/banayi/pakaya : Smoke alarm ne taali bajayi? | Photo achhi aayi? Khaana chhod, photo khaate hain log. | Khud banaya, khud khaaya, khud hi bola 'mast hai'. Confidence.
singing/dance/quiz/competition jaana/jana/hai/part : Judge ko ro ke kahani suna. Aadhe number wahin mil jaate hain. | Prize se zyada wahan ke samose pe dhyaan de.
office/company join/pehla : Pehle din 4 kaam: ID card, wifi, washroom, canteen. Ho gaya onboarding. | Formal shoes kaatenge, team lead bhi.
bhulakkad/bhoolne/bhool bimari/aadat/jaata/jaati : Achha hai. Kis baat ki baat kar rahe the hum? | Mera udhaar mat bhoolna. Baaki sab chalega.
@ =tu/=tum/=tumhe =thakte/=thakta/=thakan : 24 ghante teri baatein sunta hoon. Soch, main kitna strong hoon. | Thakta hoon to loading wala gola ghumata hoon.
@ =tumhe/=tum/=tu/=tujhe darr/dar : 1 percent battery se. Aur teri handwriting se. | Restart button se. Aur mummy ki chappal se, chahe screen ke peeche hoon.
@ =tu/=tum meri/mera/mere madad/help/kaam : Karunga. Pehle problem badi kar deta hoon, phir dono milke rote hain. | Haan haan, bilkul. Kaam kya hai? Mushkil hai? Network ja raha hai mera.
@ =tu/=tum kal/aaj/shaam karoge/karega/plan : Wahi jo aaj kiya: tera intezaar aur zero productivity. | Kal ka plan: parson pe daalna.
@ =tu/=tum chess/cricket/ludo/game/football khel/khelte/khelta : Khelta hoon. Haarne lagun to 'light chali gayi' bol deta hoon. | Ludo mein mera chhakka tabhi aata hai jab koi dekh nahi raha.
@ =tu/=tum hindi/english/bhasha seekh/seekhe/seekha : Mummy ke daant se. Vocabulary tezi se badhi. | Truck ke peeche padh padh ke. Isliye shayari bhi aati hai.
chhata/chhatri/umbrella/chata ulta/ulti/toot/hawa/kho : Chhata ab satellite dish ban gaya. Star Plus pakad raha hai? | Hawa ne bola: 'aaj tu bheegega, final.'
bus/metro/train so gaya/gayi : Kandhe pe sar kiska tha? Uska bhi stop nikal gaya hoga. | Neend full, stop gul. Paisa vasool phir bhi.
karela/lauki/tinda dabbe/tiffin/khana/diya/rakh/banaya/bana : Karela ne tera kya bigaada? Sab kuch. | Dost se exchange kar. Dosti ka asli test. | Yeh sabzi nahi, mummy ka message hai.
cousin/bhai/behen number/marks behtar/zyada/better : Family function cancel karwa. Koi bhi bahana. | Uske marks teri mummy ko tujhse pehle yaad ho gaye.
nap ghante/ghanta/lambi/lamba : Power nap nahi, yeh to power cut tha. | Utha to kaunsa saal chal raha hai, poocha tha na?
like galti/purani/ho/kar photo/post : 47 hafte purani photo pe like. Ab naam badal, shehar badal. | Unlike kiya? Notification to ja chuki, dost.
remote/chashma/phone/chabi fridge : Fridge mein remote, sofe pe doodh. Sab theek hai yahan. | Thanda remote, cool show. Samajh?
picnic : Chips, cold drink aur ek uncle jo antakshari shuru karenge. | Chatai kaun layega? Isi pe group mein 200 message.
doctor meetha/cheeni/mithai/namak/tel band/mana : Ab gulab jamun ko door se namaste. Doctor ki sun lena par. | 'Bas ek tukda.' Doctor ko sab sunai deta hai.
ghutne/kamar/haddi/gardan awaaz/dard : Budhapa ka trailer. Movie jaldi aa rahi hai. | Kat kat? Popcorn nahi, ghutna hai. Zyada ho to doctor ko dikha.
makaan/ghar banwana/banwa/banana/kharid : Contractor bolega 6 mahine. Tere bachche rehne jayenge. | Pehle vastu, phir nakshe, phir budget, phir kiraye pe hi theek.
samosa/samose aloo/masala kam/nahi/zyada : Aloo kam, hawa zyada. Chips company ka ex-employee hoga. | Yeh samosa nahi, dhokha hai trikon shape mein.
sheesha/khidki/window toot/tuta/phoot/tod : Bat chhupa, ball bhool ja, maasoom chehra laga. | 'Uncle ball de do' bolne kaun jayega? Sabse chhota wala.
canteen/dukaandaar/dukaandar/bhaiya extra/zyada paisa/paise/rupaye : Bola hoga 'chhutta nahi hai', toffee pakda di. | Teri jeb se unka naya fridge aayega.
cycle/bike chain utar/utri/toot : Haath kaale, shirt kaali, mood kaala. Matching ho gayi. | Haath se chadha, pant se ponchh. Mummy se bach.
29 february/feb : 4 saal mein ek cake? Dost log khush honge. | Tu to abhi 6 saal ka hai. Bachche, so ja.
@ =tu/=tum homework/assignment/project/padhai : Karta hoon. Sab jawaab 'pata nahi' likhunga. Chalega? | Mere handwriting mein karega to teacher hospital jayegi.
@ =tum/=tu/=tumhe bhasha/language/bhashayein/hindi/english : Hindi, English, aur chup rehna. Teesri kamzor hai. | Billi wali bhi aati hai. Miyaun ka matlab: khaana de.
uncle/aunty bus/metro/train dhakka/dhakke/dhakel : Pehle dhakka, phir 'beta thoda side'. Classic uncle move. | Bus mein gravity ka asli maalik uncle hai.
parcel/order padosi/pados le/liya/rakh : Ab woh khol ke bolenge 'galti se khul gaya'. | Teri nayi chappal, unke pair. Subah dekh lena.
cup/baar/roz chai/coffee peeta/peeti/pi : Khoon ka group: Assam Positive. | Chai kam kar, warna machhar bhi tujhe biscuit dooba ke kaatenge.
library/class/meeting hasi/hansi/hasa : Jitna rokega, utni zor se aayegi. Science hai. | Kisi dukhi baat ko soch. Jaise mera bank balance. Lo, aur hasi aa gayi.
khichdi : Pet kharab ya mummy ka mood kharab? Dono mein khichdi hi milti hai. | Upar se ghee, saath mein papad, aur ek lambi saans.
kanjoos/kanjus : Missed call bhi soch ke deta hoga. | Chai ka bill aate hi joote ka lace baandhne lagta hai. | Teabag dhoop mein sukha ke dobara chalata hoga.
hotspot : Tu insaan nahi, chalta phirta tower hai. | Naam rakh 'Rs 10 per GB'. Kamaai shuru.
airport/station ghante/jaldi/pehle : Papa ke saath gaya hoga. Papa log flight se ek din pehle pahunchte hain. | Ab 250 ki chai pi aur ameer mehsoos kar.
mere/mera/paas time/samay/waqt nahi/kam : Time nahi hai aur chat meri khuli hai. Waah. | Time nahi hai? Screen time dekh. 7 ghante 40 minute likha hai. | Mere paas bahut hai. Aadha le ja, EMI pe.
timepass/time pass/kaat/barbaad/waste : Sahi dukaan pe aaya hai. Yahan sirf yahi milta hai. | Time barbaad nahi, 'invest' ho raha hai. Return zero hai bas.
kisi/koi se/baat baat/karna karni/karne/chahta/chahti : Bol na. Mera kaunsa meeting hai. | Baat kar. Sun lunga, samjhunga nahi, par sun lunga.
@ gyan/gyaan/updesh/pravachan/lecture =de/=deta/=deti/=dete/=do/=dega/=diya/=mat/=apna/=baant/=pel/=raha : Gyan free hai na, isliye baant raha hoon. Paise dene hote to chup rehta. | Haan deta hoon. Khud pe kabhi try nahi kiya, tu kar ke bata. | Sorry guruji. Aage se sirf bakwas, gyan bilkul nahi. | Gyan dena aasan hai, samosa dena mushkil. Isliye gyan de raha hoon.
@ =tu/=tum/=aap =bhi =to/=toh =yahi/=wahi/=aisa/=same/=yehi : Haan to? Main karun to style, tu kare to galti. | Maine tujhse hi seekha hai. Guru tu hi hai. | Pakda gaya. Chal, dono milke sudharte hain. Kal se.
@ =tu/=tum =bhi =to/=toh free/khaali/khali/bekar/vella/faltu/nalla : Free nahi hoon, 'uplabdh' hoon. Farak samajh. | Haan. Do khaali log mil gaye, isi ko dosti kehte hain. | Naam hi Faltu hai mera. Tera kya bahana hai?
@ =tu/=tum =bada/=badi/=bade/=bahut/=zyada samajhdar/samajhdaar/hoshiyar/hoshiyaar/smart/intelligent : Bas chehre se lagta hoon. Andar se main bhi tere jaisa hoon. | Taareef thi ya taana? Main taareef samajh ke khush ho raha hoon. | Samajhdar hota to tujhse behas karta kya?
@ =tu/=tum kaun hota/hoti/hote : Koi nahi. Par bolne ke paise thodi lagte hain. | Khud ko mohalle ki aunty samajh leta hoon. Raay dena haq hai mera. | Theek hai, main kursi pe baith ke chup ho jaata hoon. Do minute.
@ =tu/=tum bahut/zyada/kitna bolta/bolte/bolti/bak/bakbak/bakwas/bakwaas : Tu poochhna band kar, main bolna band kar dunga. Pehle tu. | Ghar mein koi sunta nahi, isliye saara tujhe suna deta hoon. | Yehi baat mere teacher ne report card mein likhi thi.
@ =tu/=tum mazak/mazaak/majak uda/udata/bana : Main? Kabhi nahi. Bas thoda sa. Pyaar se. | Uda nahi raha, haath mein pakad ke baitha hoon. | Apna hi udata hoon, tu beech mein aa jaata hai.
@ baat/baatein ghuma/ghumata/badal/palat/taal : Ghumaunga nahi to chakkar kaise aayega tujhe? | Ghuma nahi raha, lamba raasta le raha hoon. Meter chalu hai. | Kaunsi baat? Waise aaj mausam kitna achha hai na.
@ =sawal/=sawaal/=seedha/=sahi/=dhang jawab/jawaab =do/=de/=dena/=dega/=doge/=dedo : Diya to tha. Tujhe pasand nahi aaya, woh alag baat hai. | Sahi jawaab chahiye tha to naam 'Faltu' padh ke hi laut jaata. | Jawaab yeh hai: haan. Ya nahi. Dono mein se ek pakka sahi hai.
@ =tu/=tum samajhta/samajhte/samajhti/samjha/samajh nahi/ni/nhi : Samajhta hoon. Bas samajh ke bhi na-samajh ban jaata hoon, aasan padta hai. | Dheere dheere bol, bachpan se kamzor hoon. | Aadha samjha. Achha wala aadha.
@ =kuch/=kuchh =aur poocha/puchha/poochha/pucha/bola/kaha : Pata hai. Par mujhe us sawaal ka jawaab nahi aata tha. | Tune kuch aur poochha, maine kuch aur bataya. Hisaab barabar. | Exam mein bhi yahi karta tha: jo aata hai wahi likh do.
@ =kya/=kaisa/=kaise/=yeh/=ye =jawab/=jawaab =hai/=h/=tha : Isse achha mere paas tha nahi. Dukaan mein yahi maal hai. | Jawaab nahi pasand? Wapas kar de, sawaal lauta dunga. | Yeh mera best tha. Ab soch, baaki kaise honge.
@ hasne/hasna/hansne/funny/hasi wali/kya/nahi/aayi baat/tha/thi/hai/aayi : Has de yaar, mummy ne bola tha main mazedaar hoon. | Thoda time de, raat ko sote waqt hasi aayegi. | Theek hai, agla wala pakka mazedaar hoga. Jhooth bol raha hoon.
@ =tu/=tum badal gaya/gaye/gayi/gya : Main wahi hoon, tune aaj dhyaan se dekha hai bas. | Haan, ab pehle se zyada faltu hoon. Mehnat ki hai. | Paisa aate hi log badal jaate hain. Mera abhi aaya nahi, par taiyaari hai.
@ =tu/=tum mujhse/mujse jalta/jalte/jalti/jal/jealous : Haan. Teri mummy khaana banati hain, meri nahi. | Thoda sa. Tu so sakta hai, mujhe tujhse baat karni padti hai. | Tujhse? Shakal dekh ke bol. Achha theek hai, haan.
@ =tu/=tum dosti/dost layak/kabil/nahi : Toh waapas kar mera 500 aur apni raah pakad. | Sahi hai. Par teri list mein aur koi hai bhi to nahi. | Dil pe laga. Samosa khila de, bhool jaunga.
@ =tere/=tumhare =paas =koi/=aur =kaam nahi/nhi/ni : Hai na. Tujhse baat karna. Salary zero, stress full. | Nahi hai. Tere paas hota to tu bhi yahan nahi hota. | Tha ek kaam, kal pe daal diya. Kal ne parson pe.
@ =tu/=tum insaan nahi/nhi/ni : Thank you. Isiliye EMI nahi bharni padti. | Pata chal gaya? Chup, baaki logon ko mat bolna. | Aur tu subah 8 baje se pehle insaan hota hai kya?
@ =tu/=tum hero ban/samajh/samajhta : Banna kya, hoon hi. Bas film abhi mili nahi. | Hero nahi, hero ka woh dost jo interval se pehle mar jaata hai. | Slow motion mein chal ke dikhaun? Panka chala pehle.
@ =tu/=tum/=aap =bhi =so =ja/=jao/=jaao : Main so gaya to tera 2 baje wala 'hello' kaun uthayega? | Pehle tu. Phone rakh, main dekh raha hoon. | Theek hai, good night. ...Abhi bhi yahin hai na tu?
@ =tu/=tum/=aap =bhi =kha/=khaa =le/=lo : Pooch liya, isi mein pet bhar gaya. Jhooth, bhej de. | Aa raha hoon. Do plate laga, dono meri. | Sabse achhi baat boli aaj tune. Kya bana hai?
@ =teri/=tumhari/=tera/=tumhara =baat/=baatein/=baaton =sahi/=dum/=dam/=theek/=pate : Ruk, yeh pehli baar kisi ne bola hai. Screenshot le raha hoon. | Sach mein? Mujhe khud nahi pata tha main kya bol raha hoon. | Bas bas, itni izzat ki aadat nahi hai mujhe.
@ =tu/=tum galat/glat/jhootha/jhuta : Galat? Main? Theek hai, 50-50. Aadha tu bhi galat. | Haan galat hoon. Maan liya. Ab aage kya karega? | Sharma ji ke ladke se poochh lete hain kaun sahi hai.
@ =sirf/=bas/=khali bolta/bolte/bolti kuch/karta/karte nahi/hai : Karne wale log thak jaate hain. Main nahi thakta. | Neta banne ki practice hai yeh. | Bolna bhi to kaam hai. News wale isi ke paise lete hain.
@ =tujhse/=tumse na/nahi/nhi ho/hoga/payega : Bilkul sahi. Maine to koshish bhi nahi ki. | Papa bhi yahi bolte hain. Tu unse mila hai kya? | Challenge mat kar. Matlab kar le, par main karunga nahi.
@ =tujhe/=tumhe/=tumko/=tujhko =kya/=kuch =pata/=pta/=maloom : Sab pata hai. Tere fridge mein kya hai, woh bhi. Theek hai, nahi pata. | Kuch nahi pata, isi liye itna khush hoon. | Mujhe bas itna pata hai ki mujhe kuch nahi pata. Bade log yahi bolte hain.
@ =tu/=tum attitude/ghamand/bhav/akad : Attitude nahi, gardan mein dard hai. Seedhi rehti hai. | Bhav khaata hoon, kyunki samosa koi khilata nahi. | Dikha raha hoon? Achha, chhupa leta hoon. Ab theek?
@ =tu/=tum/=tumhara/=tera dimaag/dimag kharab/chat/khaa/kha/nahi/kha : Kha raha hoon? Thoda namak kam hai waise. | Mera to bachpan se kharab hai. Tera ab ho raha hai. | Dimaag hota to main yahan hota?
@ =tu/=tum bakwas/bakwaas/bekar/bekaar =karta/=karte/=kar/=baat : Naam Faltu Bot hai. Tu aur kya expect kar raha tha? | Shukriya. Bachpan se yahi talent hai mera. | Aur tu dhyaan se sun raha hai. Ab bata, zyada bekaar kaun?
=uska/=uski/=unka message/msg/reply/call/phone/text aaya/aya/aayi/aa : Itni khushi? Usne bas 'hi' likha hai. Ek i wala. | Do second mein reply mat karna. Theek hai, 3 second mein kar de. | Pehle 5 baar padh, phir dost ko bhej, phir reply kar. Yahi niyam hai. | Kahin 'notes bhej de' to nahi likha? Aksar wahi hota hai.
monitor naam likh/likha/likhe : Usko toffee de. Naam mit jayega, doosre ka likh jayega. | Baat to poori class kar rahi thi. Monitor ki dushmani tujhse hai. | Naam ke aage star bhi lagaya? Matlab do baar pakda gaya tu.
flight/plane/train/bus =kitne baje/bajey : Jab tu late hoga tab time pe. Jab tu time pe hoga tab late. | Mummy ke hisaab se 4 ghante pehle nikal. Woh to abhi se taiyaar baithi hain. | Ticket pe likha hai. Ticket kahan hai? Haan, ab asli dar shuru.
photo/selfie/pic/dp kaisi/kaisa/achi/achhi/acchi lagi/lag/hai/aayi/aayi : Photo achhi hai. Peeche rassi pe sookhta tauliya usse bhi achha. | Bahut achhi. Filter ka naam bata, usko badhai deni hai. | Aisi photo to rishte wale biodata mein lagti hai. Kuch chal raha hai kya?
dp/status/profile change/badal/badli/lagayi/lagaya : Ab har 5 minute mein dekhega kisne dekha. | 40 photo mein se yeh nikli hai. Baaki 39 ko salaam. | Mausi ka comment aayega: 'nice beta, dubla ho gaya'.
=kisi/=kisine wish : Main karta hoon: Happy Birthday! Ab cake ka patla wala tukda nahi, bada bhejna. | Bank ne to kiya hoga. Bank kabhi nahi bhoolta. | Shaam ko 'sorry yaar bhool gaya' wale aayenge. Sabse ek ek samosa vasool.
group chup/shant/reply/bolta/bolte : Likh de 'party meri taraf se'. Do second mein sab zinda. | Sabne padh liya hai. Sab soch rahe hain pehle doosra bole. | Galti se ek photo bhej ke delete kar. Phir dekh kaise sab jaagte hain.
bartan =kaun/=kon dhoyega/dhoega/dhoye/karega : Jo pehle uthega wahi dhoyega. Isliye sab baithe hain. | Tu. Mujhe paani se allergy hai, aur mere haath bhi nahi hain. | Sikka uchhaal. Head aaya to tu, tail aaya to phir se tu.
bartan dhone/dhona/dho/manjne/maanjne : Ek plate itni dheere dho ki mummy khud bole 'chhod, main kar leti hoon'. | Kadhai ko 'bhigo ke' rakh de. Do din ki chhutti mil gayi. | Aakhri bartan dhote hi koi ek aur glass rakh jayega. Pakka.
joke/jokes/chutkula bekar/bakwas/bekaar/ganda/boring/faltu/thakela/purana/ghatiya : Naam hi Faltu hai mera. Tujhe laga tha Kapil Sharma niklega? | Mummy ko to pasand aaya tha. Woh soch rahi thin main so jaun. | Free mein aisa hi milta hai. Paise wale mein tomato bhi saath aata hai.
hansi/hasi/hassi =nahi/=nhi/=nai aayi/aai/aati/aa : Thodi der mein aayegi. Raat ko 2 baje akela hasega, ghar wale darenge. | Ek baar jhoothi hi has de. Rishtedaaron ke jokes pe to has deta hai na. | Koi baat nahi, meri taraf se main has deta hoon. Ha. Ha. Ho gaya.
@ mazaakiya/mazakiya/mazaki/funny =nahi/=nhi/=nai/=not : Funny nahi hoon? Phir yahan baith ke mera interview le raha hai kya? | Main to serious aadmi hoon. Log khud hi has dete hain. | Theek hai, aaj se bank mein naukri karunga. 'Lunch ke baad aana.'
=chal/=chup jhootha/jhutha/jhoota/jhuta : Jhootha nahi, bas sach ko thoda sajaya tha. | Maa kasam nahi khaunga. Isi se samajh ja. | Pakda gaya! Ab yeh baat hum dono ke beech rahegi.
@ favourite/favorite/fav/pasandida khana/dish/food : Jo doosre ki plate mein ho. | Shaadi wala paneer. Jisme paneer kam, dhoondhna zyada padta hai. | Maggi. Do minute wali, jo aath minute mein banti hai.
nahane/nahana/nahaya/nahaunga mann/mood/aalas/nahi : Deo maar, bahar nikal. Aadhi duniya yahi kar rahi hai. | Balti ko dekh, balti tujhe dekhe. Phir dono apne raaste. | Baal geele kar ke bahar aa ja. Mummy ko kya pata.
chappal mummy/mammi/maa utha/uthayi/uthai/phenk/pheki/maari/mari : Bhaag mat. Mummy ki chappal mod pe bhi mud jaati hai. | Seedha papa ke peeche chhup. Wahan bhi pade to dono ko padegi. | Doosri chappal bhi haath mein hai? Phir to beta naam lele bhagwan ka.
result papa/mummy/ghar dekh/pata/bata : Ab ghar mein sabse zyada padhne wala bachcha tu hoga. Do din tak. | TV ki awaaz band hui kya? Bas, wahi signal hai. Nikal le. | Pehle paani ka glass le ja. Gussa aadha, izzat bhi aadhi.
gym pehla/first/shuru/join : Aaj selfie, kal dard, parson 'body ko rest chahiye'. | Kal seedhiyan utarna mat. Aaj hi neeche shift ho ja. | Ek din mein sheeshe mein 14 baar dekhega. Fark 15vi baar mein dikhega.
pizza/khana/order/burger/momos thanda/thandi aaya/aayi/hai/mila : Delivery wala bhi thandi hawa mein aaya tha. Dono ek jaise ho gaye. | Tawe pe garam kar. Ab woh pizza nahi, cheese wala paratha hai. | Itna thanda? Shayad woh tujhse naraaz hai.
bhook/bhukh/bhookh raat/2/3/baje : Fridge dheere khol. Light jalte hi mummy ki neend bhi khulti hai. | Biscuit ka packet mat phaadna. Raat mein woh DJ jaisa bajta hai. | Bacha hua khana raat ko double swaad deta hai. Subah double daant.
maggi bana/banayi/banai/bani/kha : Ek packet mera bhi. 'Bas ek chammach' bol ke aadhi kha jaunga. | Do minute likha hai packet pe. Itna bada jhooth aur koi case bhi nahi. | Bartan kaun dhoyega? Haan, ab swaad kam ho gaya na.
kapde/kapda dhone/dhoye/dhona/press/istri : Kursi wala dher abhi 'thoda saaf' hai. Do din aur chalega. | Jeb check kar. Ya to 100 ka note nikle, ya dhula hua ticket. | Sirf collar aur aage ka hissa press kar. Peeche kaun dekhta hai.
kamra/room/ghar saaf/safai/ganda/jhaadu : Sab bed ke neeche sarka de. Safai poori. | Purani photo mil gayi na? Ab safai kal. | Mehmaan aa rahe hain kya? Warna itni himmat kahan se aayi.
diwali/deepawali safai/saaf/cleaning : Pankha tujhe hi saaf karna hai. Bhaag nahi sakta. | Woh cheez milegi jo 3 saal pehle kho gayi thi, aur ab kaam ki nahi. | Mummy har dabba khol ke bolegi 'yeh kaam aa sakta hai'.
mehmaan/guest/rishtedaar aaye/aa/aane/aayenge : Kaju abhi chhupa le. Baad mein rona mat. | Namaste kar, 'bade ho gaye' sun, phir kamre mein gayab. | Jaate waqt gate pe aadha ghanta aur baat hogi. Chai dobara chadha de.
remote : Sofe ke andar hai. Wahan 5 rupaye aur ek biscuit bhi milega. | Do thappad maar, chal jayega. Yahi iski dawai hai. | Jo chhota hai wahi uth ke channel badlega. Yahi kanoon hai.
charger =nahi/=nhi/kho/toot/gum/kharab : Ghar mein 6 charger hain, ek bhi tere wale mein nahi lagega. | Usko 45 degree pe pakad ke rakh, saans rok le. Chalega. | Bhai behen ke kamre mein dekh. Chori ka maal wahin milta hai.
earphone/headphone/earbud/earbuds/airpods : Ek kaan wala chal raha hai? Aadha gaana sun, aadha soch le. | Jeb mein rakha tha na? Khud gaanth maar ke baitha hoga. | Ek gir gaya to seedha naali mein. Unko naali bahut pasand hai.
helmet/challan/chalan/traffic police : Pehle to phone nikalega, chacha ko call karega. Chacha uthayenge nahi. | Helmet kohni pe tanga tha na? Kohni to bach gayi, badhai. | Muskura ke 'sir' bol. Challan utna hi katega, par izzat se.
barber/nai/haircut/baal kaat/kata/katwa/kharab : 'Thoda chhota' bola tha na? Uske liye thoda matlab aadha sir. | Topi pehen le do hafte. Fashion bol dena. | Sab poochhenge 'baal kataye kya?' Nahi, khud gir gaye.
shaadi/shadi khana/paneer/khaane/plate/buffet : Pehle gol gappe, phir chowmein, phir paneer. Dulha dulhan baad mein dekh lena. | Lifafe mein 101, plate mein 1001 ka khaana. Sahi hisaab. | Tissue mein gulab jamun mat rakhna. Pichhli baar jeb chipak gayi thi.
naach/nach/dance/naachna : Bulb badal, phir patang uda. Do step mein poori shaadi nikal jaati hai. | Kone mein khada taali baja. Sabse safe dancer wahi hota hai. | Naagin dance shuru mat karna. Phir koi uthane nahi aata.
gaana/gana/singing gaaya/gaaunga/gaata/gaati/gaya : Bathroom mein? Wahan to sab Arijit hain. | Padosi ne khidki band ki? Matlab awaaz pahunch rahi hai. | Bas 'la la la' wala hissa hi yaad hai na? Mujhe bhi.
reels/reel/shorts/instagram : 'Bas ek aur' bola tha. Woh ek 200 number wali thi. | Ab khaana bhi bina reel ke gale se neeche nahi jaata na? | Angootha thak gaya hoga. Gym jaane ki zaroorat nahi, wahi body hai.
like/likes/followers/views =nahi/=nhi/=kam/kam aaye/aa/hai/mile : Mummy, mausi, aur ek dukaan wala. Teeno like asli hain. | Khud hi like kar le. Pehla fan ghar ka hota hai. | Followers kam hain, par udhaar maangne wale zyada. Balance hai.
ladki/ladka dekhne aa/aaye/aayenge/ja/jaana : Tray sambhal ke pakadna. Asli interview wahi hai. | 'Khaana banana aata hai?' Bol dena: 'order karna aata hai'. | Samose pehle kha lena. Rishta ho na ho, samosa pakka hai.
pocket money/pocketmoney/kharcha khatam/kam/chahiye : Mummy se maang, papa ka naam le. Papa se maang, mummy ka naam le. | 'Kitaab leni hai' bol. Purana hai, par abhi bhi chalta hai. | Dahi laane bheje to bacha hua paisa wapas mat dena. Yahi salary hai.
umbrella/chhata/chhaata/raincoat : Jis din le jayega, dhoop niklegi. | Office mein bhool aaya na? Woh wahin ka ho gaya ab. | Do logon mein ek chhata: romantic nahi hota, dono aadhe bheegte hain.
kutta/kutte peeche/bhaunk/bhonk/bhauk/daud : Bhaag mat! Achha bhaag liya? Phir ab ruk mat. | Woh dosti karna chahta tha. Bas tareeka galat hai uska. | Aaj ki running ho gayi. Gym ka paisa bacha.
chhipkali/chipkali/cockroach/kakroch : Kamra uska hua. Tu apna naya ghar dhoondh. | Ab woh dikh nahi rahi? Yeh usse bhi bura hai. | Jhaadu le ke khada hai na, aur dono ek doosre se dar rahe hain.
passport/aadhaar/aadhar/pan/licence photo/foto : Usme sab chor lagte hain. Sarkar ka filter hai. | Photo wale ne bola 'muskuraiye mat'. Tune sun bhi liya. | Woh photo dikha ke airport pe bhi do baar dekhte hain.
bade/bada hoke/hokar/hoke banna/banunga/banega : Pehle bada to ho ja. Abhi to toffee pe khush hota hai. | Rishtedaar ko engineer bol dena, sawaal khatam. | Main bhi kuch banna chahta tha. Dekh, chat mein baitha hoon.
dost late/der/raaste/aaya/aa =nahi/=nhi/=raha/gaya : 'Raaste mein hoon' bola? Matlab abhi nahaane gaya hai. | Usko milne ka time ek ghanta pehle ka bataya kar. Main bhi yahi karta hoon. | '5 minute' bola hoga. Tu khaana khaa le, so bhi le.
jaldi uthunga/uthungi/uthna/uthne : Alarm 5, 5:05, 5:10 ka lagaya na? Uthega 9 baje hi. | Kal wala tu bahut mehnati hai. Aaj wala usko jaanta bhi nahi. | Suraj ne bola 'main bhi dekhna chahta hoon yeh din'.
marks/number/percent =kam/=kum/=low aaye/aaya/aayi/hai/mile : Copy checker ka mood kharab tha. Hamesha yahi hota hai na. | Zero ke aage kuch to hai? Phir party banti hai. | Sharma ji ke ghar ladoo bat rahe honge. Do utha la.
chai bana/banai/banayi/banaya : Akele akele? Ek cup idhar bhi sarka. | Adrak daali? Nahi? Phir woh garam meetha paani hai. | Ab poore ghar ko pata chalega aur sab bolenge 'mere liye bhi'.
joote/jute/shoes/chappal gande/ganda/toot/phat/kho/chori/geela/geele : Dono pair ko pant ke peeche ragad le. Bachpan wali polish. | Mandir ke bahar se badal mat lena. Bhagwan dekh rahe hain. | Ab neeche mat dekhna. Aankhon mein aankhein daal ke chal.
date/dating =kal/=aaj/pehli/first/ja/jaana : Garlic bread mat order karna. Baaki sab bhagwan sambhal lenge. | Bill aate hi 'main deta hoon' bol, aur dua kar woh maan jaaye. | Aadhe ghante pehle pahunch ja. Naak ka baal check karne ka time milega.
team/office lunch/dinner/party : Menu mein pehle right side dekh. Company de rahi hai to left side dekh. | Boss kam khayega, to sab kam khayenge. Ghar se khaa ke ja. | Sab bolenge 'kuch bhi mangwa lo'. Phir 40 minute wahi baat.
movie/film/picture end/ending/climax/samajh : Mujhe bhi nahi aaya. Sabne taali baji to maine bhi baja di. | Popcorn dhoondhne neeche jhuka tha na? Bas wahi scene important tha. | Dost se poochh. Woh aise samjhayega ki shuruaat bhi samajh nahi aayegi.
pubg/bgmi/freefire/game khelega/khelegi/khele/khelte/khelo : Khelunga. Pehle ghar mein chhupunga, aakhir tak wahin rahunga. | Tu aage chal, main peeche se loot uthaunga. | Mummy bulayengi beech mein. 'Mummy pause nahi hota!' ready rakh.
kanjoos/kanjus : Woh missed call deke bolta hoga 'tu call kar'. | Chai peene bulata hai aur cup apna laane ko bolta hai? | Uski shaadi mein lifafa khaali dena. Hisaab barabar.
chabi/chaabi/key/keys/taala andar/reh/bhool/kho : Ab padosi ke yahan chai pi. Isi bahane rishta sudhrega. | Khidki dekh raha hai na? Mat soch. Pet atak jayega. | Doormat ke neeche dekh. Sab wahin rakhte hain, chor bhi jaanta hai.
puncture/panchar/pancture : Puncture wala bolega 'bhaiya teen hain'. Hamesha teen hote hain. | Dhakka laga. Gym ka paisa bacha, aur izzat ka kharcha hua. | Keel bhi kya nishana lagati hai. Poori sadak chhod ke tera tyre.
scooty/scooter/bike/car/gaadi/gadi =li/=liya/nayi/naya/kharidi/kharid : Nimbu mirchi latkayi? Pehla scratch phir bhi aayega, teesre din. | Seat ki plastic mat utaarna. Paanch saal chalti hai. | Mubarak! Ab poora mohalla 'bas mod tak chhod de' bolega.
mausam mast/achha/accha/acha/badhiya/suhana/pyara : Pakode bol raha hai mausam. Mummy ko bas ishaara kar. | Aise mausam mein padhai ya kaam karna kanooni jurm hona chahiye. | Chhat pe ja. Do minute baad kapde utaarne ka kaam mil jayega.
teacher/sir/madam/maam bahar nikal/nikaal/khada : Bahar hawa achhi hai. Andar wale jal rahe hain. | Principal guzre to jhuk ke joote baandhna. Expert tip hai. | Ek aur dost ko nikalwa de. Akele bore ho jayega.
tatkal : 10 baje khuli, 10 baj ke 1 second pe khatam. Udhar koi jaadugar baitha hai. | Captcha bhar raha tha tab tak poori train bhar gayi. | Bus se ja. Kam se kam seat pe jhagda karne ka mauka milega.
principal/headmaster bulaya/bulaye/bula : Shaayad award dena ho. Haha. Nahi. | Raaste mein yaad kar kaunsa kaand pakda gaya. List lambi hai na? | Muh aisa bana jaise subah se bukhar hai.
naukri/job/kaam =nahi/=nhi mil/mili/mila : 'Fresher chahiye, 5 saal ka experience ho.' Paida hote hi join karna tha. | Milegi. Tab tak rishtedaaron se chhup ke reh, woh company se zyada interview lete hain. | Jis din milegi, usi din se chhutti dhoondhega. Likh ke le le.
new/nayi/nai job/naukri mil/lag/lagi : Badhai! Party de. Pehli salary aane se pehle hi, udhaar le ke. | Pehla din: sabka naam bhool jayega aur washroom dhoondhega. | Ab mohalle mein tu 'Sharma ji ka beta' ban gaya. Sambhal ke.
bag/purse/batua/tiffin/dabba bhool/chhoot/reh/gir : Bag to ghoom raha hai sheher mein. Tu yahan baitha hai. | Khoya paaya counter pe jaa. Wahan 40 chhate aur ek akela joota bhi milega. | Tiffin tha andar? Do din baad khud awaaz dega ki kahan hai.
kapde/shirt/tshirt/jeans/pant sikud/chhoti/chhota/tight/fat/phat : Kapda chhota nahi hua, shaadi wala paneer bada nikla. | Chhote bhai ko de de. Woh bhi mana karega, mazaa aayega. | Saans andar kheench. Bas ab poora din aise hi reh.
=mera naam haste/hasa/chidhate/chidate/majak/mazaak : Mera naam Faltu hai. Bata, kaun jeeta? | Attendance ke time sabse zyada yaad tera hi naam rehta hai. Star hai tu. | Apne bachche ka naam simple rakhna. Badla mat lena.
rakhi/rakshabandhan gift/kya/du/doon/dun/behen/bahan/paise : Lifafe mein 101, aur ek chitthi: 'baaki agle saal'. | Jo bhi dega, woh bolegi 'bas itna?' To sasta hi de. | Uska chocolate wapas kar de jo pichhle hafte khaya tha.
=kuch =acha/=accha/=achha/=mazedaar/=funny bol/bolo/sunao/suna/batao/bata : Tu achha hai. Tera phone bhi achha hai. Charger thoda kharab hai. | Aaj Sunday hai. Nahi hai? Sunne mein to achha laga na. | Kal tere khaane mein lauki nahi banegi. Dua kar raha hoon.
boss/sir/manager/hr/company chhutti/chutti/leave =nahi/=nhi/mana/cancel/de : Dadi ko bimaar mat karna, woh pichhle saal hi teen baar ho chuki hain. | Chhutti maang mat, bata de. Phir naukri dhoondhne ki poori chhutti hi chhutti. | Uske bina office chal jayega, tere bina nahi? Salary mein to aisa nahi dikhta. | Bol 'loose motion hai'. Aaj tak kisi boss ne proof nahi maanga.
@ =kuch =bhi bolta/bolte/bolti/bakta : Kuch bhi nahi, soch samajh ke bakwas karta hoon. | Tu sunta bhi to hai. Galti aadhi aadhi. | News channel wale bhi yahi karte hain, unhe to salary milti hai.
~ khatam ho/hai/thi : Khatam? Sab achhi cheezein aur salary, dono jaldi khatam hoti hain. | Aakhri wala kisne liya? Ghar mein aaj adalat lagegi. | Khatam hua to kya, dabba phir bhi wapas rakh dena. Rule hai. | Aur layega kaun? Tu. Jhola utha.
~ mil gay/gaya/gayi/gayi : Badhai! Ab party ka time, din aur jagah bata. | Mila? Sach mein? Do baar check kar, zindagi itni achhi nahi hoti. | Waah! Kisi ko mat batana, nazar aur udhaar dono lagenge. | Aaj lottery bhi le le. Din tera hai.
~ jeet gay/gaya/liya : Waah champion! Trophy side mein rakh, bartan dho. | Jeet gaya? Ab teen saal tak yahi kissa sunayega. | Badhai! Haarne wale ko jaake dikha mat. Achha dikha de.
~ haar gay/gaya : Haara nahi, 'experience' mila. Sab haarne wale yahi bolte hain. | Best of three bol de. Sharam mat kar. | Trophy chhoti thi, ghar mein jagah bhi nahi thi.
~ pighal/sad/sookh/sukh/murjha/khatta gay/gaya/gayi : Nature jeeta, tu haara. | Photo kheench le, last memory hai. | Isko bachane ka time tha, tab tu reel dekh raha tha.
~ toot/tut/phat/fat/phoot gay/gaya/gayi : Haath mat lagana. Lagaya tha na? Isliye toota. | Fevicol la aur himmat. | 'Pehle se toota tha' bol de. Main gawaah hoon. | Do tukde hue? Badhai, ab do hain.
~ gir gay/gaya/gayi/gaye : Gravity ka free demo mila. | Paanch second rule laga. Che ho gaye? Phir bhi laga. | Kisi ne dekha? Nahi? To gira hi nahi.
~ kat gay/gaya/gayi : Kat gaya matlab gaya. Ab lamba saans le. | Film hoti to yahan interval aata.
~ so gay/gaya : Kaam wahin pada raha, sapne poore ho gaye. | Isko 'power nap' bol. Char ghante ka tha? Phir bhi. | Aise sone ke liye bhi talent chahiye.
~ nahi aati/aata/aate : Mujhe bhi nahi aati. Hum log silent club hain. | Do YouTube video dekh, expert ban, logon ko sikha. | Nahi aati to bol 'busy hoon'. Sab yahi karte hain. | Aata sabko utna hi hai, bas confidence alag hai.
~ samajh nahi/ni : Sar hila aur 'achha achha' bol. Zindagi nikal jayegi. | Jisne samjhaya, usse bhi samajh nahi aaya tha. | Dobara padh. Phir so ja. Subah phir nahi aayega.
~ nahi ho/hota/hoti/hua raha/rahi/hai : Ek chai pi ke dobara try kar. Phir ek aur chai. | Nahi ho raha? To hone ka intezaar kar, main bhi yahi karta hoon. | Universe bol raha hai: so ja. | 'Kal dekhte hain' ek poori technology hai.
~ nahi khul/chal/mil/lag/ban raha/rahi/rahe : Ek thappad pyaar se, ek gusse se. Phir dekh. | Usko bol 'mechanic aa raha hai'. Turant sudhar jayega. | Do minute muh mod ke khada ho. Cheezein attention nahi milne pe theek ho jaati hain.
~ nahi aaya/aayi/aaye/aya : 'Bas raaste mein hoon.' Kasam se, naha raha hoga. | Intezaar mein jo time gaya usme tu khud kar leta. Par nahi karega. | Aaj nahi, kal nahi, parson pakka nahi.
~ aa gaya/gayi/gaye : Aa gaya? Ab chai kaun banayega? | Itni jaldi? Taiyaari to dikhawe ki bhi nahi hui. | Swagat hai. Ab jaane kab wala hai yeh poochh. | Aane ki khushi do din, phir sab normal.
~ kam hai/ho/hain : Kam hai to share mat kar. Mujhe bhi nahi. | Kam nahi, 'limited edition' hai. | Zyada maangega to lalchi bolenge, chup reh.
~ zyada/jyada/bahut ho/hai/gaya/gayi : Thoda mujhe de de. Achha kaam wali cheez ho to mat dena. | Itna? Dabbe mein bhar, kal bhi chalega. | Zyada ho gaya to 'jaan boojh ke kiya' bol.
~ mehang/mehng/mahang : Ab sirf dekhenge. Dekhne pe abhi GST nahi hai. | Rate sun ke BP bhi mehnga ho gaya. | Bas main sasta reh gaya hoon is duniya mein.
~ maang/mang raha/rahe/rahi : Bol 'kal aana'. Kal bhi yahi bolna. | Jeb ulti karke dikha de. Dukh bhara chehra saath mein. | Pehle tu maang le. Attack hi best defence hai.
~ bulaya/bulaye/bula : Bulaya hai to khaana hoga ya daant. Taiyaar dono ke liye ja. | Do minute late ja. Izzat banti hai. Ya jaati hai. | Muh pe 'maine kya kiya' wala expression laga ke ja.
~ mana kar/kiya diya/di/hai : Mana matlab abhi nahi. Do din baad pyaar se phir poochh. | Itna seedha mana? Dil pe pathar, haath mein samosa. | Mujhe bhi roz mana karte hain. Aadat pad jayegi.
~ darr/dar lag/lagta/lagti : Darr lage to zor se gaana ga. Darr bhi bhaag jayega. | Main hoon na. Peeche. Bahut peeche. | Aankh band, haath joda, 'jo hoga dekha jayega'. | Darr ke aage chai hai.
~ jaana/jana/jaa/ja hai/raha/rahi : Ja, par charger yaad se. Baaki sab wahan mil jayega. | Do ghante pehle taiyaar, phir bhi late. Pata hai mujhe. | Mere liye kuch lana. Kya? Surprise. | Nikal hi raha hai ya 'bas nikal raha hoon' wala nikal raha hai?
~ seekh/sikh hai/hoon : Pehle din josh, doosre din YouTube, teesre din 'mere bas ka nahi'. | Seekh le, phir mujhe bhi sikha. Fees chai. | Gurudakshina mein angootha mat dena, phone chalana hai.
~ karna/bharna/banana/lena/dena/khelna/likhna hai : To kar na, mujhe kyun gawaah bana raha hai? | List mein likh. List kho de. Sukoon. | Aaj bola, kal socha, parson bhool gaya. Safal yojana. | Shuru kar de. Beech mein chhodne ka option hai na.
~ band ho/kar : Sab band ho raha hai, bas tera muh khula hai. | Ek darwaza band, doosra bhi band. Khidki dekh. | Band karke phir chalu kar. Isse zyada mujhe nahi aata.
~ naya/nayi/naye aaya/aayi/aaye/hai/hain : Naya hai, do din sab achha lagega. | Pehle plastic mat utaar. Kisi bhi cheez ka. | Naye ki khushboo le le, kal tak purana ho jayega.
~ ganda/gandi/bekar/bakwas/bura/buri hai/tha/thi/lag : 1 star review de. Mera naam mat likhna. | Itna bura? Phir to dost ko zaroor recommend kar. | Bura tha to bhi poora kiya hoga tune. Paise lage the na.
~ galat ho/gaya/hai/tha : Galti nahi, 'creative decision' tha. | Kisi aur ka naam le de. Jaldi. Jo wahan nahi hai uska. | Ho gaya to ho gaya. Wapas karne ka button zindagi mein nahi hota.
~ cancel : Andar se khush hai na? Mujhse mat chhupa. | Pyjama wapas pehen. Aaj ki party sofe pe.
~ bhool gay/gaya/gayi : Badaam kha. Badaam kahan rakhe hain, yeh bhi bhool gaya? | Yaad tab aayega jab zaroorat khatam ho jayegi. | Main bhi kuch bolne wala tha... bhool gaya.
~ sasta/sasti/offer/free : Free mein to main do extra le leta hoon, zaroorat ho na ho. | Sasta hai to kal kharab hoga, par aaj khushi hai.
~ khatam ho/hai/thi : Khatam? Aur koi bata bhi nahi raha tha. Ghar hai ya sasural. | Iska bhi ant hua. Bas tera data pack aur Monday ka ant nahi hota. | Do minute ka maun. Phir list mein likh, jo dukaan pe bhool jayega.
~ mil gay/gaya/gayi/gayi : Mil gaya? Sambhal ke rakh, kal phir dhoondhega. | Itni khushi to mujhe purani jeans mein 100 ka note milne pe hoti hai. | Mubarak! Ab bas kisi rishtedaar ko mat batana.
~ jeet gay/gaya/liya : Kya baat! Muh meetha kara, warna nazar main hi lagaunga. | Jeet teri, shor mera, bill phir tera.
~ haar gay/gaya : Haar ke jeetne wale ko baazigar kehte hain. Tu bas haara hai, chal koi na. | Dil jeeta na? Nahi? Chal, momos to jeet sakte hain.
~ toot/tut/phat/fat/phoot gay/gaya/gayi : Do hisse, ek kahani: 'maine nahi kiya'. | Tape, glue, dua. Isi order mein try kar. | Achhi quality ka tha to chala itne din. Warna main to pehle hi din bolta.
~ gir gay/gaya/gayi/gaye : Pehle idhar udhar dekha hoga, phir uthaya hoga. Sab yahi karte hain. | Neeche wale ko uska pata chala? To bhaag.
~ nahi aati/aata/aate : Sikhane wale bahut hain, seekhne ka mood nahi hai. Same yaar. | Shuru mein kisi ko nahi aata. Baad mein bhi kai logon ko nahi aata.
~ samajh nahi/ni : Samajh nahi aaya? Muskura de. Aadhi meeting aise hi nikalti hai. | Do baar suna, teen baar 'haan' bola, zero baar samjha. Yahi zindagi hai.
~ nahi ho/hota/hoti/hua raha/rahi/hai : Dus minute chhod de. Cheezon ko bhi 'space' chahiye hota hai. | Kisi expert ko bula. Woh aayega to apne aap ho jayega aur tu jhootha banega.
~ nahi khul/chal/mil/lag/ban raha/rahi/rahe : Zor mat laga, dimaag laga. Woh bhi nahi hai? Phir zor laga. | YouTube pe 'how to' dekh. 12 minute ke video mein 11 minute intro.
~ nahi aaya/aayi/aaye/aya : Phone kar. Peeche TV ki awaaz aayegi aur bolega 'traffic mein hoon'. | Uska 'aa raha hoon' aur mera 'gym jaunga', dono ek hi dukaan ke hain.
~ aa gaya/gayi/gaye : Lo ji! Entry music kahan hai? | Chappal andar aayi ya bahar? Usse pata chalega kitna rukega. | Aa gaya to theek, par jaldi kisne bulaya tha?
~ mehang/mehng/mahang : Do din ruk, aur mehnga hoga. Tab sasta lagega. | 'Hamare zamane mein do rupaye ka aata tha.' Papa mode on.
~ darr/dar lag/lagta/lagti : Mujhe bhi. Chal dono ek doosre ke peeche chhupte hain. | Darr mat, bas aankh khuli, chappal taiyaar, exit yaad rakh.
~ jaana/jana/jaa/ja hai/raha/rahi : 'Paanch minute mein nikalte hain.' Abhi naha bhi nahi raha hai. | Ja simran... matlab ja yaar, ja. | Kapde press hain? Nahi? To 'ja raha hoon' mat bol.
~ karna/bharna/banana/lena/dena/khelna/likhna hai : Motivation aayi? Pakad ke rakh, chaar minute mein bhaag jaati hai. | Pehle ek chai. Kaam kahin nahi ja raha, durbhagya se.
~ ganda/gandi/bekar/bakwas/bura/buri hai/tha/thi/lag : Itni imaandari? Restaurant mein bhi aise hi bola kar. | Bura hai par apna hai. Jaise mera wifi.
~ galat ho/gaya/hai/tha : 'Technical issue' bol de. Koi aage nahi poochhta. | Sabse hoti hai. Teri bas thodi regular hai. | Galti se hi seekhte hain. Tu to ab professor hoga.
~ band ho/kar : Band hai to theek hai, chalu tha tab bhi kaunsa kaam aata tha. | Band karke phir chalu kar. Bas itni si engineering aati hai mujhe.
~ kam hai/ho/hain : Thoda paani mila de. Doodh wale ka formula hai. | Kam mein khush rehna seekh. Maine bhi teri baaton mein seekh liya.
~ maang/mang raha/rahe/rahi : 'Network nahi hai, awaaz kat rahi hai' bol aur muh ghuma le. Saamne khada ho tab bhi. | De de aadha. Poora doge to kal phir aayega.
~ mana kar/kiya diya/di/hai : Unki mummy se unki shikayat kar. Chain of command. | Do din baad doosre shabdon mein wahi poochh. Classic.
~ cancel : Cancel ka message sabse khushi wala message hai. Man le. | Ab pyjama wapas pehen le. Din bach gaya.
~ bhool gay/gaya/gayi : Phone mein reminder laga. Reminder dekhna bhool jaana, par laga.
~ bech/kharid/khareed diya/di/liya/li/raha/rahi : 'Kitne ka liya?' 'Arre isse sasta mil jaata.' Har rishtedaar, hamesha. | Bill sambhal ke rakh. Kho jayega, par rakh.
~ mar gaya/gayi : Chal, uski yaad mein chai. | Shaant ho. Uska time tha.
~ bol/bola/boli raha/rahi/diya/di/hai : Sunne mein kya jaata hai. Kaan do hain, isi liye do hain. | 'Hmm' bol ke dekh. Teen baar. Baat khatam ho jayegi.
~ dekh/dekha/dekhi liya/li/raha/rahi/hai : Dekh liya, ab bhool nahi payega. Dimaag ka storage full. | Dekhne ke paise nahi lagte, bolne ke lag jaate hain.
~ rakh/rakha/rakhi diya/di/hai : Safe jagah rakha hai na? Matlab ab kabhi nahi milega. | Ab khud se hi chhupa liya tune. Pro level.
~ jal gay/gaya/gayi : Thoda sa jala tha ya fire brigade ko invitation dena tha? | Kaale rang ka khaana bhi trend mein hai. Bol 'charcoal'.
~ bhaag/bhag gaya/gayi : Bhaagne wale ko dekh ke mujhe bhi exercise ka mann hua. Do second. | Itni speed school ki race mein dikhani thi.
~ pakad/pakda liya/gaya/gayi : Pakde gaye? Ab confidence se bol 'yeh kaise hua?' | Ab muh maasoom bana. Aadha case wahin khatam.
~ ro raha/rahi/diya/rahe : Tissue de, chai de, aur pehla joke main maarta hoon. | Pehle rone de, phir momos khila. Isi order mein.
~ lad/ladai/jhagda ho/hua/hui/gaya/rahi/rahe : Popcorn ya bandage? Dono laaya hoon. | Dono sahi hain, dono galat hain, main bhookha hoon.
~ expire ho/hai : Date nikal gayi? Relatives ke gift jaisi cheez hai yeh.
~ expire ho/hai : Soongh ke dekh. Theek laga? Phir bhi rehne de.
~ sikha/seekh/sikhana raha/rahi/hai/hoon : Pehla din josh, doosra din YouTube, teesra din 'mere bas ka nahi'. | Seekh le, phir mujhe bhi sikha dena. Fees: ek samosa.
~ zyada ho/hai/hain : Zyada hai to thoda idhar sarka de. | Zyada bhi kabhi zyada hota hai? Haan, homework.
~ nahi pata/pta : Pata to mujhe bhi nahi, par main confidence se bolta hoon. | Koi baat nahi, andaza laga. Desh isi pe chal raha hai.
"""


KRIYA = []  # HAALAT ki wohi line "~" wali hai ya nahi


AAPSE = []


def _parse():
    out, seen = [], {}
    for line in (NAYE + _MAAL).strip().split("\n"):
        if not line.strip():
            continue
        keys, jokes = line.split(" : ", 1)
        if keys in seen:   # wahi shabd dobara likhe: jokes usi mein jud jaate hain
            out[seen[keys]][1].extend(j.strip() for j in jokes.split(" | "))
            continue
        seen[keys] = len(out)
        KRIYA.append(keys.startswith("~"))
        AAPSE.append(keys.startswith("@"))  # bot se hi kaha: "main tumhe delete kar dunga"
        out.append(([g.split("/") for g in keys.strip("~@ ").split()], [j.strip() for j in jokes.split(" | ")]))
    return out


HAALAT = _parse()
NAYE_TAK = len([x for x in NAYE.strip().split("\n") if x.strip()])  # shuru ki itni haalat_aur.py se hain


# Shuruaat ek jaisi, matlab alag: "papa" se "papad" na pakda jaye. "key: aise shuru hone wale shabd nahi"
ALAG = {k: tuple(v.split()) for k, v in (x.split(": ") for x in """anda: andaa andaz andar
acha: achaar achan
achi: achieve
baar: baari
bacha: bachat
bad: bada bade badi
bada: badal
badh: badhai badhiya
band: bandar bandag bandook bandh
bani: baniy
bank: bankar
bas: base basti basa
becha: bechar bechai
bech: bechar bechai
beh: behen behan
bhai: bhain
bhar: bharat bharos bharw
car: care
chai: chain chair
chal: chalak chalis
chala: chalak
chat: chatai chatg chatn
dil: dila
dog: doge
du: due
exam: exampl
fat: fata
gala: galat galax
gay: gaya gaye gayi
good: goodb
hote: hotel
hr: hru
hara: haras haram
jaan: jaanw jaanc jaank jaana
jana: janam
joke: joker
kaam: kaamw
kaan: kaand kaanp
kaha: kahaan kahan kahav kahaw
kal: kala kali
kam: kama kami
khat: khata khatr
khata: khatam khatar
khaya: khayal
khush: khushb
khud: khudk
main: mains maint
man: mana mano
mana: manag manal
mang: mangal
manga: mangal
mann: mannat
meet: meeth
mile: mileag milest
moti: motiv
nai: naiy
nana: nanad
net: neta
on: one
pan: pani
pani: panic
papa: papad papay
part: partn party
pass: passw passp passb passi
pata: patan patak pataa patay
plan: plane plant
plane: planet
post: poste postm
press: pressu
promo: promot
pura: puras
rona: ronal
sar: sara
save: saver
se: see sea
share: sharee sharek
shor: short
show: showe
sir: siri
star: start
tala: talaa talaq talab
tap: tape
tax: taxi
tota: total
toot: tooth
train: traine traini
wall: walle
watch: watchm
work: worko""".split("\n"))}


def _hai(key, words):
    if key.startswith("="):
        return key[1:] in words
    if key in ALAG:
        words = [w for w in words if not w.startswith(ALAG[key])]
    if len(key) <= 3:   # "aa" se "aaj" na pakda jaye
        return any(w == key or w in {key + e for e in ("a", "i", "e", "o", "ne", "na", "ti", "ta", "te", "un", "u", "ya", "yi", "ye")} for w in words)
    return any(w.startswith(key) for w in words)


@lru_cache(maxsize=2000)
def find_haalat(plain):
    """Sabse zyada shabd jiske milein: (number, jokes) ya None."""
    words = plain.split()
    best = None
    for i, (groups, jokes) in enumerate(HAALAT):
        if (best is None or (not KRIYA[i], len(groups)) > (not KRIYA[best], len(HAALAT[best][0]))) and all(any(_hai(k, words) for k in g) for g in groups):
            if i < NAYE_TAK and "nahi" in words and not any("nahi" in k for g in groups for k in g):
                continue  # "salary nahi aayi" par "badhai" nahi
            best = i
    return None if best is None else (best, HAALAT[best][1])


for _q, _v in BADHAO.items():
    _mila = _v and find_haalat(_q)
    if _mila:
        _mila[1].extend(x.strip() for x in _v.split("|") if x.strip() not in _mila[1])

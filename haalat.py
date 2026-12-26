"""Roz ki situations aur sirf unhi ke liye likhe jokes. Vishay nahi, poori baat pakadta hai.

Likhne ka tareeka:   shabd shabd/doosra shabd : joke | joke | joke
  - har shabd user ke message mein hona chahiye (kisi bhi kram mein), "/" = inme se koi ek
  - "gir" se "gira, giri, gir gaya" sab pakde jaate hain. Poora wahi shabd chahiye to "=gir"
  - jis line ke zyada shabd milein woh jeetti hai
  - "~" wali lines sirf "kya hua" dekhti hain (khatam hua, mil gaya, nahi aata), cheez koi bhi ho.
    Yeh tabhi aati hain jab upar wali koi line aur bot ka koi pakka vishay na mile.
"""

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
instagram/insta/reel/story/post/photo/dp like nahi : Mummy ko bol, ek like pakka hai. | Khud like kar. Sharam ek minute, like hamesha. | Algorithm bhi soch raha hai yeh kya daal diya. | Photo mein billi add kar, phir dekh.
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
laptop/computer/pc virus : 'Free_Movie_HD.exe' kisne khola tha? Bol. | Usko paracetamol mat dena. Antivirus de. | Virus bhi soch raha hoga kahan phas gaya.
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
printer/print/xerox : Printer ko darr ki boo aati hai. Deadline ke din hi atakta hai. | Paper hai, ink hai, mood nahi hai uska. | 'PC LOAD LETTER' ka matlab aaj tak kisi ko nahi pata.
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

balcony/chhat/terrace : Duniya ke saare lambe phone call wahin hote hain. | Kapde, achaar, papad aur padosi ki news. Sab upar milega.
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
~ nahi khul/chal/mil/lag/ban/rah raha/rahi/rahe : Ek thappad pyaar se, ek gusse se. Phir dekh. | Usko bol 'mechanic aa raha hai'. Turant sudhar jayega. | Do minute muh mod ke khada ho. Cheezein attention nahi milne pe theek ho jaati hain.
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
~ galat ho/gaya/hai/tha : Galti nahi, 'creative decision' tha. | Kisi aur ka naam le de. Jaldi. Jo wahan nahi hai uska. | Ctrl Z zindagi mein nahi hai yaar.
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
~ nahi khul/chal/mil/lag/ban/rah raha/rahi/rahe : Zor mat laga, dimaag laga. Woh bhi nahi hai? Phir zor laga. | YouTube pe 'how to' dekh. 12 minute ke video mein 11 minute intro.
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
"""


KRIYA = []  # HAALAT ki wohi line "~" wali hai ya nahi


def _parse():
    out, seen = [], {}
    for line in _MAAL.strip().split("\n"):
        if not line.strip():
            continue
        keys, jokes = line.split(" : ", 1)
        if keys in seen:   # wahi shabd dobara likhe: jokes usi mein jud jaate hain
            out[seen[keys]][1].extend(j.strip() for j in jokes.split(" | "))
            continue
        seen[keys] = len(out)
        KRIYA.append(keys.startswith("~"))
        out.append(([g.split("/") for g in keys.strip("~ ").split()], [j.strip() for j in jokes.split(" | ")]))
    return out


HAALAT = _parse()


def _hai(key, words):
    if key.startswith("="):
        return key[1:] in words
    if len(key) <= 3:   # "aa" se "aaj" na pakda jaye
        return any(w == key or w in {key + e for e in ("a", "i", "e", "o", "ne", "na", "ti", "ta", "te", "un", "u", "ya", "yi", "ye")} for w in words)
    return any(w.startswith(key) for w in words)


def find_haalat(plain):
    """Sabse zyada shabd jiske milein: (number, jokes) ya None."""
    words = plain.split()
    best = None
    for i, (groups, jokes) in enumerate(HAALAT):
        if (best is None or (not KRIYA[i], len(groups)) > (not KRIYA[best], len(HAALAT[best][0]))) and all(any(_hai(k, words) for k in g) for g in groups):
            best = i
    return None if best is None else (best, HAALAT[best][1])

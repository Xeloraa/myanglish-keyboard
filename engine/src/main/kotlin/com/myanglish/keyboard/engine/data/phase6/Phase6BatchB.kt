package com.myanglish.keyboard.engine.data.phase6

import com.myanglish.keyboard.engine.data.Phase6Format
import com.myanglish.keyboard.engine.data.RomanMapping

/**
 * nouns / food / drink / shopping / school / work / tech.
 * Hand-curated Phase 6 development rows. Not an imported dictionary.
 */
internal object Phase6BatchB {
    val rows: List<RomanMapping> = Phase6Format.parse(
        """
        biyar	ဘီယာ	drink	S	C	beer loanword
        biyarkaung	ဘီယာကောင်း	drink	S	C	good beer
        biyarthauk	ဘီယာသောက်	drink	S	C	drink beer
        kawfi	ကော်ဖီ	drink	S	C	coffee loanword
        kawfichin	ကော်ဖီချင်	drink	S	C	want coffee
        kawfigyi	ကော်ဖီကြီး	drink	S	C	big coffee
        kawfithauk	ကော်ဖီသောက်	drink	S	C	drink coffee
        laphetyay	လက်ဖက်ရည်	drink	S	C	tea
        laphetyaychin	လက်ဖက်ရည်ချင်	drink	S	C	want tea
        laphetyaygyi	လက်ဖက်ရည်ကြီး	drink	S	C	big tea
        laphetyaythauk	လက်ဖက်ရည်သောက်	drink	S	C	drink tea
        nwarno	နွားနို့	drink	S	C	cow milk
        nwarnothauk	နွားနို့သောက်	drink	S	C	drink milk
        ohnno	အုန်းနို့	drink	S	C	coconut milk
        ohnnothauk	အုန်းနို့သောက်	drink	S	C	drink coconut milk
        pelayno	ပဲနို့	drink	S	C	soy milk
        yayaye	ရေအေး	drink	S	C	cold water
        yaykauk	ရေခဲ	drink	S	C	ice
        yaykaukthauk	ရေခဲသောက်	drink	S	C	drink iced water
        yaynway	ရေနွေး	drink	S	C	hot water
        yaynwetchin	ရေနွေးချင်	drink	S	C	want hot water
        yaythaukchin	ရေသောက်ချင်	drink	S	C	want water
        yaythit	ရေသန့်	drink	S	C	clean water
        yaythitbuu	ရေသန့်ဗူး	drink	S	C	water bottle
        yaythitthauk	ရေသန့်သောက်	drink	S	C	drink bottled water
        ahatha	အရသာ	food	S	C	taste
        ahathakaung	အရသာကောင်း	food	S	C	tasty
        ahathasote	အရသာဆိုး	food	S	C	bad taste
        ahluh	အာလူး	food	S	C	potato
        chawpyit	ချိုဖြစ်	food	S	C	is sweet
        chethin	ချက်ဟင်း	food	S	C	cook curry
        chethtamin	ချက်ထမိန်း	food	S	C	cook rice
        eikyarkway	အီကြာကွေး	food	S	C	a-kyaw snack
        hin	ဟင်း	food	S	C	curry dish
        hinchet	ဟင်းချက်	food	S	C	cook a dish
        hingyi	ဟင်းကြီး	food	S	C	big curry
        hinkauung	ဟင်းကောင်း	food	S	C	good dish
        hinlay	ဟင်းလေး	food	S	C	little curry
        hngetpyaw	ငှက်ပျော	food	S	C	banana
        hsah	ဆား	food	S	C	salt; sarr remains eat variant
        hsahsi	ဆီ	food	S	C	oil alt
        htaminchet	ထမိန်းချက်	food	S	C	cooked rice meal
        htaminkaung	ထမိန်းကောင်း	food	S	C	good rice
        htaminkyaw	ထမိန်းကြော်	food	S	C	fried rice
        htaminnaw	ထမိန်းနော်	food	S	C	meal okay
        kanan	ကဏန်း	food	S	C	crab
        khanpyit	ခါးဖြစ်	food	S	C	is bitter
        khaukhswe	ခေါက်ဆွဲ	food	S	C	noodles
        khayan	ခရမ်း	food	S	C	eggplant
        kyatoh	ကြက်ဥ	food	S	C	egg
        kyattharrchin	ကြက်သားချင်	food	S	C	want chicken
        kyatthun	ကြက်သွန်	food	S	C	onion
        kyawhtamin	ကြော်ထမိန်း	food	S	C	fry rice
        laphetthoke	လက်ဖက်သုပ်	food	S	C	tea-leaf salad
        maneksaa	မနက်စာ	food	S	C	breakfast
        minyu	မီနူး	food	S	C	menu loanword; menu English omitted
        mohinga	မုန့်ဟင်းခါး	food	S	C	mohinga
        mohingachin	မုန့်ဟင်းခါးချင်	food	S	C	want mohinga
        mont	မုန့်	food	S	C	snack
        montchin	မုန့်ချင်	food	S	C	want a snack
        montgyi	မုန့်ကြီး	food	S	C	big snack
        naylelsarmont	နေ့လယ်စာ	food	S	C	lunch
        ngapi	ငါးပိ	food	S	C	fish paste
        ngapichin	ငါးပိချင်	food	S	C	want ngapi
        ngarrtharr	ငါးသား	food	S	C	fish meat
        ngweshin	ငွေရှင်း	food	S	C	settle the bill
        nyasar	ညစာ	food	S	C	dinner
        ohn	အုန်း	food	S	C	coconut
        ohnthi	အုန်းသီး	food	S	C	coconut fruit
        panthi	ပန်းသီး	food	S	C	apple
        paungmont	ပေါင်မုန့်	food	S	C	bread
        pazun	ပုစွန်	food	S	C	shrimp
        pelay	ပဲ	food	S	C	beans
        sarchinmyar	စားချင်များ	food	S	C	want to eat a lot
        sarkaung	စားကောင်း	food	S	C	tasty
        sarmashikaung	စားမကောင်း	food	S	C	not tasty
        sarsayagyi	စားစရာကြီး	food	S	C	a big meal item
        sarthauk	စားသောက်	food	S	C	eat and drink
        sarthauksine	စားသောက်ဆိုင်	food	S	C	restaurant
        sarthauksinee	စားသောက်ဆိုင်	food	S	V	ee of sarthauksine	sarthauksine
        sarthauksinewin	စားသောက်ဆိုင်ဝင်	food	S	C	enter a restaurant
        satpyit	စပ်ဖြစ်	food	S	C	is spicy
        siyay	ဆီ	food	S	C	oil
        thakhwa	သခွား	food	S	C	cucumber
        thaukchinmyar	သောက်ချင်များ	food	S	C	want to drink a lot
        thayet	သရက်	food	S	C	mango
        thoke	သုပ်	food	S	C	salad
        thokechin	သုပ်ချင်	food	S	C	want salad
        thokehtamin	သုပ်ထမိန်း	food	S	C	rice salad
        weatthar	ဝက်သား	food	S	C	pork
        ainkji	အင်္ကျီ	noun	S	C	shirt
        akhan	အခန်း	noun	S	C	room
        akuanyi	အကူအညီ	noun	S	C	help
        akyin	အကျင့်	noun	S	C	habit
        ateik	အိတ်	noun	S	C	bag
        bedar	ဘဲ	noun	S	C	duck; bay omitted (English)
        chye	ခြေ	noun	S	C	foot
        dhaa	ဓား	noun	S	C	knife
        duu	ဒူး	noun	S	C	knee
        einmyar	အိမ်များ	noun	S	C	houses
        einnaw	အိမ်နော်	noun	S	C	home okay
        einshin	အိမ်ရှင်	noun	S	C	host householder
        hkinn	ခြင်	noun	S	C	mosquito; chin remains want
        hna	နှာ	noun	S	C	nose
        hnget	ငှက်	noun	S	C	bird
        hngetlay	ငှက်လေး	noun	S	C	little bird
        htabee	ထဘီ	noun	S	C	htamein
        htainkhin	ထိုင်ခုံ	noun	S	C	chair
        htee	ထီး	noun	S	C	umbrella
        karrmyar	ကားများ	noun	S	C	cars
        khetyin	ခက်ရင်း	noun	S	C	fork
        khoung	ခေါင်း	noun	S	C	head
        khwe	ခွေး	noun	S	C	dog
        khwelay	ခွေးလေး	noun	S	C	puppy
        khwet	ခွက်	noun	S	C	cup
        khwint	ခွင့်	noun	S	C	permission
        kutin	ကုတင်	noun	S	C	bed
        kyao	ကျော	noun	S	C	back; kyaw remains fry
        kyaungi	ကျောင်း	noun	S	V	dropped final letter	kyaung
        kyel	ကြယ်	noun	S	C	star; kyal remains wide
        kyong	ကြောင်	noun	S	C	cat; kyaung remains school
        kyonglay	ကြောင်လေး	noun	S	C	kitten
        kywat	ကြွက်	noun	S	C	mouse
        laminn	လမင်း	noun	S	C	moon
        laymyay	လယ်မြေ	noun	S	C	farmland
        lett	လက်	noun	S	C	hand; let omitted (English)
        longyi	လုံချည်	noun	S	C	longyi
        mii	မီး	noun	S	C	fire
        miipho	မီးဖို	noun	S	C	stove
        mwaye	မြွေ	noun	S	C	snake; mway remains born
        myay	မြေ	noun	S	C	earth ground
        myetsi	မျက်စိ	noun	S	C	eye
        myin	မြင်း	noun	S	C	horse
        myinlay	မြင်းလေး	noun	S	C	pony
        name	နာမည်	noun	S	C	intentional Myanglish for နာမည်
        nar	နား	noun	S	C	ear
        nwar	နွား	noun	S	C	cow
        nwarlay	နွားလေး	noun	S	C	calf
        ohh	အိုး	noun	S	C	pot
        palin	ပုလင်း	noun	S	C	bottle
        panhla	ပန်းလှ	noun	S	C	pretty flower
        pankan	ပန်းကန်	noun	S	C	plate
        parsat	ပါးစပ်	noun	S	C	mouth
        phanat	ဖိနပ်	noun	S	C	shoe
        phonemyar	ဖုန်းများ	noun	S	C	phones
        phonen	ဖုန်း	noun	S	V	dropped e of phone	phone
        poe	ပိုး	noun	S	C	insect
        poso	ပုဆိုး	noun	S	C	paso
        pwekaung	ပွဲကောင်း	noun	S	C	good event
        pwesote	ပွဲဆိုး	noun	S	C	bad event
        pyatinpauk	ပြတင်းပေါက်	noun	S	C	window
        sarbine	စားပွဲ	noun	S	C	table
        sarokemyar	စာအုပ်များ	noun	S	C	books
        seik	စိတ်	noun	S	C	mind
        sike	ဆိတ်	noun	S	C	goat
        takaa	တံခါး	noun	S	C	door
        thantshinyay	သန့်ရှင်းရေး	noun	S	C	cleaning
        thit	သစ်	noun	S	C	wood
        thitpin	သစ်ပင်	noun	S	C	tree
        uhote	ဦးထုပ်	noun	S	C	hat
        weat	ဝက်	noun	S	C	pig; wet omitted (English)
        weatlay	ဝက်လေး	noun	S	C	piglet
        yaykwe	ရေခွက်	noun	S	C	water cup
        yaymyar	ရေများ	noun	S	C	lots of water
        yaynashae	ရေနည်း	noun	S	C	little water
        yaynaw	ရေနော်	noun	S	C	water okay
        yayoh	ရေအိုး	noun	S	C	water pot
        yin	ရင်	noun	S	C	chest
        yinkaung	ယင်ကောင်	noun	S	C	fly insect
        zunn	ဇွန်း	noun	S	C	spoon; zun remains June
        atann	အတန်း	school	S	C	class year; tann remains class
        atanngyi	အတန်းကြီး	school	S	C	senior class
        atannlay	အတန်းလေး	school	S	C	junior class
        baupin	ဘောပင်	school	S	C	pen
        baupinya	ဘွဲ့ရ	school	S	C	graduate
        datu	ဓာတု	school	S	C	chemistry
        einsaa	အိမ်စာ	school	S	C	homework
        einsaakaung	အိမ်စာကောင်း	school	S	C	good homework
        einsaalote	အိမ်စာလုပ်	school	S	C	do homework
        einsaashi	အိမ်စာရှိ	school	S	C	have homework
        ingaleik	အင်္ဂလိပ်	school	S	C	English language; english omitted
        ingaleikk	အင်္ဂလိပ်	school	S	V	doubled k of ingaleik	ingaleik
        ingaleikkaung	အင်္ဂလိပ်ကောင်း	school	S	C	good at English
        kawlij	ကောလိပ်	school	S	C	college loanword; college omitted
        kawlijwin	ကောလိပ်ဝင်	school	S	C	enter college
        kawlip	ကောလိပ်	school	S	C	college
        khephyet	ခဲဖျက်	school	S	C	eraser
        khetan	ခဲတံ	school	S	C	pencil
        kyaunghtwat	ကျောင်းထွက်	school	S	C	leave school
        kyaungkhann	ကျောင်းခန်း	school	S	C	classroom
        kyaungnaw	ကျောင်းနော်	school	S	C	school okay
        kyaungtha	ကျောင်းသား	school	S	C	male student
        kyaungthakaung	ကျောင်းသားကောင်း	school	S	C	good student
        kyaungthalay	ကျောင်းသားလေး	school	S	C	little schoolboy
        kyaungthamyar	ကျောင်းသားများ	school	S	C	students
        kyaungthu	ကျောင်းသူ	school	S	C	female student
        kyaungthulay	ကျောင်းသူလေး	school	S	C	little schoolgirl
        kyaungwin	ကျောင်းဝင်	school	S	C	enter school
        mhatsuu	မှတ်စု	school	S	C	notes
        pathawi	ပထဝီ	school	S	C	geography
        pyinnya	ပညာ	school	S	C	knowledge
        pyinnyakaung	ပညာကောင်း	school	S	C	good at studies
        pyinnyashi	ပညာရှိ	school	S	C	educated person
        pyinnyayay	ပညာရေး	school	S	C	education
        saa	စာ	school	S	C	letter text; sar remains eat
        saakyan	စာကြောင်း	school	S	C	sentence
        saamayaung	စာမေးပွဲအောင်	school	S	C	pass an exam
        saamayphyae	စာမေးပွဲဖြေ	school	S	C	sit an exam
        saamaypwe	စာမေးပွဲ	school	S	C	exam
        saamaypwechi	စာမေးပွဲရှိ	school	S	C	there is an exam
        saaphat	စာဖတ်	school	S	C	read a text
        saaphatchin	စာဖတ်ချင်	school	S	C	want to read
        saaphatnay	စာဖတ်နေ	school	S	C	is reading
        saayaye	စာရေး	school	S	C	write a text
        sakyaytite	စာကြည့်တိုက်	school	S	C	library
        sayagyi	ဆရာကြီး	school	S	C	head teacher
        sayama	ဆရာမ	school	S	C	female teacher
        sayamalay	ဆရာမလေး	school	S	C	young female teacher
        sayamanaw	ဆရာမနော်	school	S	C	teacher fem okay
        sayar	ဆရာ	school	S	C	teacher
        sayarkhaw	ဆရာခေါ်	school	S	C	teacher calls
        sayarlay	ဆရာလေး	school	S	C	young teacher
        sayarmyar	ဆရာများ	school	S	C	teachers
        sayarnaw	ဆရာနော်	school	S	C	teacher okay
        sayarpay	ဆရာပေး	school	S	C	teacher gives
        sayarr	ဆရာ	school	S	V	doubled r of sayar	sayar
        takkatho	တက္ကသိုလ်	school	S	C	university
        takkathogyi	တက္ကသိုလ်ကြီး	school	S	C	big university
        takkatholay	တက္ကသိုလ်လေး	school	S	C	small university
        takkathothwa	တက္ကသိုလ်သွား	school	S	C	go to university
        takkathowin	တက္ကသိုလ်ဝင်	school	S	C	enter university
        tann	တန်း	school	S	C	grade class
        thincha	သင်္ချာ	school	S	C	mathematics
        thinchaee	သင်္ချာ	school	S	V	ee of thincha	thincha
        thinchakaung	သင်္ချာကောင်း	school	S	C	good at math
        thinkhansar	သင်ခန်းစာ	school	S	C	lesson
        thippan	သိပ္ပံ	school	S	C	science
        yazawin	ရာဇဝင်	school	S	C	history
        yupebade	ရူပဗေဒ	school	S	C	physics
        zibawa	ဇီဝဗေဒ	school	S	C	biology
        akywe	အကြွေး	shopping	S	C	credit debt
        akywegyi	အကြွေးကြီး	shopping	S	C	big debt
        akywelay	အကြွေးလေး	shopping	S	C	small debt
        kat	ကတ်	shopping	S	C	card
        katpay	ကတ်ပေး	shopping	S	C	pay by card
        kyap	ကျပ်	shopping	S	C	kyat currency; kyat remains chicken
        kyapgyi	ကျပ်ကြီး	shopping	S	C	large kyat amount
        kyaplay	ကျပ်လေး	shopping	S	C	few kyats
        kyapmyar	ကျပ်များ	shopping	S	C	many kyats
        kyapnashae	ကျပ်နည်း	shopping	S	C	few kyats
        kyappay	ကျပ်ပေး	shopping	S	C	pay kyats
        kyappaypar	ကျပ်ပေးပါ	shopping	S	C	please pay kyats
        ngwe	ငွေ	shopping	S	C	money silver
        ngwegyi	ငွေကြီး	shopping	S	C	a lot of money
        ngwelay	ငွေလေး	shopping	S	C	a little money
        ngwemashi	ငွေမရှိ	shopping	S	C	have no money
        ngwepay	ငွေပေး	shopping	S	C	pay money
        ngwesar	ငွေသား	shopping	S	C	cash
        ngweshi	ငွေရှိ	shopping	S	C	have money
        ngweshit	ငွေရှာ	shopping	S	C	earn money
        paiksan	ပိုက်ဆံ	shopping	S	C	informal money
        paiksangyi	ပိုက်ဆံကြီး	shopping	S	C	a lot of money
        paiksanlay	ပိုက်ဆံလေး	shopping	S	C	a little money
        shwe	ရွှေ	shopping	S	C	gold
        sine	ဆိုင်	shopping	S	C	shop
        sinegyi	ဆိုင်ကြီး	shopping	S	C	big shop
        sinehtwat	ဆိုင်ထွက်	shopping	S	C	leave a shop
        sinelay	ဆိုင်လေး	shopping	S	C	small shop
        sinemashi	ဆိုင်မရှိ	shopping	S	C	no shop
        sineshi	ဆိုင်ရှိ	shopping	S	C	there is a shop
        sinewin	ဆိုင်ဝင်	shopping	S	C	enter a shop
        welchin	ဝယ်ချင်	shopping	S	C	want to buy
        welpay	ဝယ်ပေး	shopping	S	C	buy for someone
        welpi	ဝယ်ပြီ	shopping	S	C	already bought
        yaungchin	ရောင်းချင်	shopping	S	C	want to sell
        yaungpay	ရောင်းပေး	shopping	S	C	sell for someone
        yaungpi	ရောင်းပြီ	shopping	S	C	already sold
        zaygyi	ဈေးကြီး	shopping	S	C	expensive
        zaygyital	ဈေးကြီးတယ်	shopping	S	C	it is expensive
        zaylay	ဈေးလေး	shopping	S	C	small market
        zaymyar	ဈေးများ	shopping	S	C	expensive
        zaymyartal	ဈေးများတေလ်	shopping	S	C	it is expensive
        zaynashae	ဈေးနည်း	shopping	S	C	cheap
        zaynashaetal	ဈေးနည်းတေလ်	shopping	S	C	it is cheap
        zaynaw	ဈေးနော်	shopping	S	C	market okay
        zaynhoon	ဈေးနှုန်း	shopping	S	C	price
        zaypau	ဈေးပေါ	shopping	S	C	cheap
        zaypautal	ဈေးပေါတယ်	shopping	S	C	it is cheap
        zaysine	ဈေးဆိုင်	shopping	S	C	market shop
        zaythauksine	ဈေးသောက်ဆိုင်	shopping	S	C	market drink stall informal
        zaywin	ဈေးဝင်	shopping	S	C	go into the market
        aap	အက်ပ်	tech	S	C	app loanword
        akaung	အကောင့်	tech	S	C	account
        aplote	အပ်လုဒ်	tech	S	C	upload loanword
        batri	ဘက်ထရီ	tech	S	C	battery loanword
        chaja	ချာဂျာ	tech	S	C	charger loanword
        computer	ကွန်ပျူတာ	tech	S	C	intentional loanword computer
        computergyi	ကွန်ပျူတာကြီး	tech	S	C	big computer
        computor	ကွန်ပျူတာ	tech	S	V	or spelling of computer	computer
        datpone	ဓာတ်ပုံ	tech	S	C	photo
        datponehla	ဓာတ်ပုံလှ	tech	S	C	pretty photo
        datponekyi	ဓာတ်ပုံကြည့်	tech	S	C	look at a photo
        datponepazo	ဓာတ်ပုံပို့	tech	S	C	send a photo
        daunlote	ဒေါင်းလုဒ်	tech	S	C	download loanword
        emai	အီးမေးလ်	tech	S	V	dropped l of email	email
        email	အီးမေးလ်	tech	S	C	intentional loanword email
        emailmashi	အီးမေးလ်မရှိ	tech	S	C	no email
        emailsend	အီးမေးလ်ပို့	tech	S	C	send email
        emailshi	အီးမေးလ်ရှိ	tech	S	C	have email
        emile	အီးမေးလ်	tech	S	V	i spelling of email	email
        hatwea	ဟာ့ဒ်ဝဲ	tech	S	C	hardware loanword
        internat	အင်တာနက်	tech	S	V	a spelling of internet	internet
        internet	အင်တာနက်	tech	S	C	intentional loanword internet
        kanmara	ကင်မရာ	tech	S	C	camera loanword
        kiboad	ကီးဘုတ်	tech	S	C	keyboard loanword; keyboard omitted
        klik	နှိပ်	tech	S	C	click / press; click omitted
        laaptop	လက်တော့ပ်	tech	S	C	laptop loanword; laptop English omitted
        laaptopgyi	လက်တော့ပ်ကြီး	tech	S	C	big laptop
        laaptoplay	လက်တော့ပ်လေး	tech	S	C	small laptop
        laaptopp	လက်တော့ပ်	tech	S	V	doubled p of laaptop	laaptop
        myetnarpyin	မျက်နှာပြင်	tech	S	C	screen
        onlaine	အွန်လိုင်း	tech	S	V	ai spelling of online	online
        online	အွန်လိုင်း	tech	S	C	intentional loanword online
        onlinelote	အွန်လိုင်းလုပ်	tech	S	C	do it online
        phail	ဖိုင်	tech	S	C	file loanword; file English omitted
        phailpazo	ဖိုင်ပို့	tech	S	C	send a file
        phailphwint	ဖိုင်ဖွင့်	tech	S	C	open a file
        phailpite	ဖိုင်ပိတ်	tech	S	C	close a file
        pholda	ဖိုလ်ဒါ	tech	S	C	folder loanword; folder omitted
        phonegyi	ဖုန်းကြီး	tech	S	C	big phone
        phonekhaw	ဖုန်းခေါ်	tech	S	C	phone call
        phonekyi	ဖုန်းကြည့်	tech	S	C	look at the phone
        phonelay	ဖုန်းလေး	tech	S	C	little phone
        phonelote	ဖုန်းလုပ်	tech	S	C	use the phone
        phonenaw	ဖုန်းနော်	tech	S	C	phone okay
        phonephwint	ဖုန်းဖွင့်	tech	S	C	turn on the phone
        phonepite	ဖုန်းပိတ်	tech	S	C	turn off the phone
        phonesote	ဖုန်းဆိုး	tech	S	C	bad phone
        phonetaip	ဖုန်းရိုက်	tech	S	C	type on the phone
        printa	ပရင်တာ	tech	S	C	printer loanword; printer omitted
        sakawwet	စကားဝှက်	tech	S	C	password
        sapwea	ဆော့ဖ်ဝဲ	tech	S	C	software loanword
        skrinshot	စကရင်ရှော့	tech	S	C	screenshot loanword
        taapleat	တက်ဘလက်	tech	S	C	tablet loanword; tablet omitted
        taip	ရိုက်	tech	S	C	type / key in; type English omitted
        video	ဗီဒီယို	tech	S	C	intentional loanword video
        videokaung	ဗီဒီယိုကောင်း	tech	S	C	good video
        videokhaw	ဗီဒီယိုခေါ်	tech	S	C	video call
        videoskyi	ဗီဒီယိုကြည့်	tech	S	C	watch a video
        videosote	ဗီဒီယိုဆိုး	tech	S	C	bad video
        wabsite	ဝက်ဘ်ဆိုက်	tech	S	C	website loanword; website omitted
        wabsitee	ဝက်ဘ်ဆိုက်	tech	S	V	ee of wabsite	wabsite
        wabsitekyi	ဝက်ဘ်ဆိုက်ကြည့်	tech	S	C	look at a website
        wifi	ဝိုင်ဖိုင်	tech	S	C	intentional loanword wifi
        wifii	ဝိုင်ဖိုင်	tech	S	V	doubled i of wifi	wifi
        wifimashi	ဝိုင်ဖိုင်မရှိ	tech	S	C	no wifi
        wifiphwint	ဝိုင်ဖိုင်ဖွင့်	tech	S	C	turn on wifi
        wifipite	ဝိုင်ဖိုင်ပိတ်	tech	S	C	turn off wifi
        wifishi	ဝိုင်ဖိုင်ရှိ	tech	S	C	there is wifi
        alotechite	အလုပ်ချိန်	work	S	C	work hours
        alotegyi	အလုပ်ကြီး	work	S	C	big job
        alotelay	အလုပ်လေး	work	S	C	small job
        alotenaw	အလုပ်နော်	work	S	C	work okay
        alotenay	အလုပ်နေ	work	S	C	be at work
        alotepwe	အလုပ်ပွဲ	work	S	C	work event
        alotesha	အလုပ်ရှာ	work	S	C	job hunt
        alotethwa	အလုပ်သွား	work	S	C	go to work
        aloteyauk	အလုပ်ရောက်	work	S	C	arrive at work
        anaryuu	အနားယူ	work	S	C	retire
        asiway	အစည်းအဝေး	work	S	C	meeting
        asiwaygyi	အလုပ်အကိုင်ကြီး	work	S	C	big business
        khwintyuu	ခွင့်ယူ	work	S	C	take leave
        lasar	လစာ	work	S	C	salary
        lasarkaung	လစာကောင်း	work	S	C	good salary
        lasarnashae	လစာနည်း	work	S	C	low salary
        notehtwat	နုတ်ထွက်	work	S	C	resign
        painshin	ပိုင်ရှင်	work	S	C	owner
        painshinlote	ပိုင်ရှင်လုပ်	work	S	C	act as owner
        wunhtan	ဝန်ထမ်း	work	S	C	staff
        wunhtankaung	ဝန်ထမ်းကောင်း	work	S	C	good staff
        yone	ရုံး	work	S	C	office
        yonegyi	ရုံးကြီး	work	S	C	big office
        yonehtwat	ရုံးထွက်	work	S	C	leave the office
        yonelay	ရုံးလေး	work	S	C	small office
        yonewin	ရုံးဝင်	work	S	C	enter the office
        """
    )
}

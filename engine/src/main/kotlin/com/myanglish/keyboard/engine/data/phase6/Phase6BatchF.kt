package com.myanglish.keyboard.engine.data.phase6

import com.myanglish.keyboard.engine.data.Phase6Format
import com.myanglish.keyboard.engine.data.RomanMapping

/**
 * countries / fruit / vegetable / adverb / religion / emergency.
 * Hand-curated Phase 6 development rows. Not an imported dictionary.
 */
internal object Phase6BatchF {
    val rows: List<RomanMapping> = Phase6Format.parse(
        """
        ahgyi	အကြီး	adverb	S	C	largely
        ahhnay	အနှေး	adverb	S	C	slowly
        ahhnaylote	အနှေးလုပ်	adverb	S	C	do slowly
        ahkone	အကုန်	adverb	S	C	all
        ahkonee	အကုန်	adverb	S	V	doubled e of ahkone	ahkone
        ahkonesar	အကုန်စား	adverb	S	C	eat all
        ahmyan	အမြန်	adverb	S	C	quickly
        ahmyanlote	အမြန်လုပ်	adverb	S	C	do quickly
        ahnit	အနီး	adverb	S	C	nearby
        ahnitthwa	အနီးသွား	adverb	S	C	go nearby
        ahshay	အရှည်	adverb	S	C	lengthily
        ahthay	အသေး	adverb	S	C	in a small way
        ahtoh	အတို	adverb	S	C	briefly
        ahway	အဝေး	adverb	S	C	afar
        ahwaythwa	အဝေးသွား	adverb	S	C	go far
        akhupell	အခုပဲ	adverb	S	C	just now
        hnayhnay	နှေးနှေး	adverb	S	C	slowly redup
        lonewa	လုံးဝ	adverb	S	C	completely
        lonewasar	လုံးဝစား	adverb	S	C	eat completely
        myarmyar	များများ	adverb	S	C	a lot
        myarmyarlote	များများလုပ်	adverb	S	C	do a lot
        nashaelote	နည်းနည်းလုပ်	adverb	S	C	do a little
        nashaenashae	နည်းနည်း	adverb	S	C	a little
        tawtaw	တော်တော်	adverb	S	C	fairly
        tawtawkaung	တော်တော်ကောင်း	adverb	S	C	fairly good
        tawtawsote	တော်တော်ဆိုး	adverb	S	C	fairly bad
        titkhuching	တစ်ခုချင်း	adverb	S	C	one by one
        afrika	အာဖရိက	country	S	C	Africa; africa omitted
        afrikaa	အာဖရိက	country	S	V	doubled a of afrika	afrika
        ahsha	အာရှ	country	S	C	Asia; asia omitted
        amerika	အမေရိက	country	S	C	America
        barazii	ဘရာဇီး	country	S	C	Brazil; brazil omitted
        bingaladesh	ဘင်္ဂလားဒေ့ရှ်	country	S	C	Bangladesh
        butan	ဘူတန်	country	S	C	Bhutan
        byitain	ဗြိတိန်	country	S	C	Britain
        eindiya	အိန္ဒိယ	country	S	C	India
        eindiyapyi	အိန္ဒိယပြည်	country	S	C	India country
        gyapan	ဂျပန်	country	S	C	Japan; japan English omitted
        gyapann	ဂျပန်	country	S	V	doubled n of gyapan	gyapan
        gyapanpyi	ဂျပန်ပြည်	country	S	C	Japan country
        hpilain	ဖိလစ်ပိုင်	country	S	C	Philippines
        htaing	ထိုင်း	country	S	C	Thailand; thai omitted
        htaingpyi	ထိုင်းပြည်	country	S	C	Thai country
        ijik	အီဂျစ်	country	S	C	Egypt
        indonesha	အင်ဒိုနီးရှား	country	S	C	Indonesia
        ingalan	အင်္ဂလန်	country	S	C	England
        irat	အီရတ်	country	S	C	Iraq
        issaray	အစ္စရေး	country	S	C	Israel
        itali	အီတလီ	country	S	C	Italy; italy omitted
        italii	အီတလီ	country	S	V	doubled i of itali	itali
        jarmani	ဂျာမနီ	country	S	C	Germany
        kambodia	ကမ္ဘောဒီးယား	country	S	C	Cambodia
        kanada	ကနေဒါ	country	S	C	Canada; canada omitted
        koreya	ကိုရီးယား	country	S	C	Korea
        laao	လာအို	country	S	C	Laos
        malaysha	မလေးရှား	country	S	C	Malaysia
        meksiko	မက္ကဆီကို	country	S	C	Mexico; mexico omitted
        nawwe	နော်ဝေ	country	S	C	Norway
        nethalann	နယ်သာလန်	country	S	C	Netherlands
        nipau	နီပေါ	country	S	C	Nepal
        ostrelia	ဩစတြေးလျ	country	S	C	Australia
        pakisstan	ပါကစ္စတန်	country	S	C	Pakistan; pakistan omitted
        pawtugel	ပေါ်တူဂယ်	country	S	C	Portugal
        polann	ပိုလန်	country	S	C	Poland
        pyinthit	ပြင်သစ်	country	S	C	France
        rusha	ရုရှား	country	S	C	Russia
        sapain	စပိန်	country	S	C	Spain; spain omitted
        sawdi	ဆော်ဒီ	country	S	C	Saudi
        sinkapu	စင်္ကာပူ	country	S	C	Singapore; singapore English omitted
        sinkapumyo	စင်္ကာပူမြို့	country	S	C	Singapore city
        sinkapuu	စင်္ကာပူ	country	S	V	doubled u of sinkapu	sinkapu
        swidin	ဆွီဒင်	country	S	C	Sweden
        tayoke	တရုတ်	country	S	C	China; china English omitted
        tayokee	တရုတ်	country	S	V	ee of tayoke	tayoke
        tayokepyi	တရုတ်ပြည်	country	S	C	China country
        thirilanka	သီရိလင်္ကာ	country	S	C	Sri Lanka
        turaki	တူရကီ	country	S	C	Turkey; turkey omitted
        uropa	ဥရောပ	country	S	C	Europe; europe omitted
        viyetnam	ဗီယက်နမ်	country	S	C	Vietnam; vietnam English omitted
        yukarein	ယူကရိန်း	country	S	C	Ukraine
        antaray	အန္တရာယ်	emergency	S	C	danger
        antaraykyauk	အန္တရာယ်ကြောက်	emergency	S	C	fear danger
        aww	အော်	emergency	S	C	shout
        awwkhaw	အော်ခေါ်	emergency	S	C	call out
        ayaypau	အရေးပေါ်	emergency	S	C	emergency
        ayaypaukhaw	အရေးပေါ်ခေါ်	emergency	S	C	emergency call
        ayaypauu	အရေးပေါ်	emergency	S	V	doubled u of ayaypau	ayaypau
        chetchin	ချက်ချင်း	emergency	S	C	immediately
        hsayyonekhaw	ဆေးရုံခေါ်	emergency	S	C	call the hospital
        kuunyikhaw	ကူညီခေါ်	emergency	S	C	call for help
        matwtasa	မတော်တဆ	emergency	S	C	accident
        miilaung	မီးလောင်	emergency	S	C	on fire
        miilaungpar	မီးလောင်ပါ	emergency	S	C	there is a fire polite
        miithat	မီးသတ်	emergency	S	C	firefighting
        miithatkarr	မီးသတ်ကား	emergency	S	C	fire truck
        montinepyit	မုန်တိုင်းဖြစ်	emergency	S	C	a storm happened
        myangelinpyit	မြေငလျင်ဖြစ်	emergency	S	C	an earthquake happened
        thukhoe	သူခိုး	emergency	S	C	thief
        thukhoekyaw	သူခိုးကြောက်	emergency	S	C	fear thieves
        thukhoetway	သူခိုးတွေ့	emergency	S	C	meet a thief
        yayluh	ရေလွှမ်း	emergency	S	C	flood
        yayluhpar	ရေလွှမ်းပါ	emergency	S	C	there is a flood polite
        yeekhaw	ရဲခေါ်	emergency	S	C	call the police
        yeetway	ရဲတွေ့	emergency	S	C	meet the police
        athigyi	အသီးကြီး	fruit	S	C	big fruit
        athilay	အသီးလေး	fruit	S	C	little fruit
        danthi	ဒန်သီး	fruit	S	C	custard apple
        durin	ဒူးရင်း	fruit	S	C	durian
        durinn	ဒူးရင်း	fruit	S	V	doubled n of durin	durin
        hngetpyawthi	ငှက်ပျောသီး	fruit	S	C	banana fruit
        kyatmauk	ကြက်မောက်	fruit	S	C	rambutan
        kyatmaukk	ကြက်မောက်	fruit	S	V	doubled k of kyatmauk	kyatmauk
        kyweko	ကျွဲကော	fruit	S	C	guava
        leimawthi	လိမ္မော်သီး	fruit	S	C	orange fruit
        nanat	နာနတ်	fruit	S	C	pineapple
        nanatt	နာနတ်	fruit	S	V	doubled t of nanat	nanat
        peinne	ပိန္နဲ	fruit	S	C	jackfruit
        peinnee	ပိန္နဲ	fruit	S	V	ee of peinne	peinne
        peinnethi	ပိန္နဲသီး	fruit	S	C	jackfruit fruit
        sapit	စပျစ်	fruit	S	C	grape
        satawberi	စတော်ဘယ်ရီ	fruit	S	C	strawberry loanword
        shauk	ရှောက်	fruit	S	C	pomelo / citrus
        shaukthi	ရှောက်သီး	fruit	S	C	pomelo fruit
        thakhwamway	သခွားမွှေး	fruit	S	C	watermelon
        thale	သလဲ	fruit	S	C	pomegranate
        thanpara	သံပရာ	fruit	S	C	lime
        thayetgyi	သရက်ကြီး	fruit	S	C	big mango
        thayetthi	သရက်သီး	fruit	S	C	mango fruit
        thinbawthi	သင်္ဘောသီး	fruit	S	C	papaya
        ahlu	အလှူ	religion	S	C	donation
        ahlue	အလှူ	religion	S	V	e of ahlu; ahluh remains potato	ahlu
        ahlulote	အလှူလုပ်	religion	S	C	make a donation
        bawa	ဘဝ	religion	S	C	life existence
        bodda	ဗုဒ္ဓ	religion	S	C	Buddha
        kamm	ကံ	religion	S	C	karma; kan remains lake
        kammkaung	ကံကောင်း	religion	S	C	lucky
        kammsote	ကံဆိုး	religion	S	C	unlucky
        koyin	ကိုရင်	religion	S	C	novice monk; ko omitted as free token
        kuthol	ကုသိုလ်	religion	S	C	merit
        kuthollote	ကုသိုလ်လုပ်	religion	S	C	make merit
        neikban	နိဗ္ဗာန်	religion	S	C	nibbana
        neikbanchin	နိဗ္ဗာန်ချင်	religion	S	C	want nibbana
        phayathwa	ဘုရားသွား	religion	S	C	go to the pagoda
        phongyee	ဘုန်းကြီး	religion	S	V	ee of phongyi	phongyi
        phongyi	ဘုန်းကြီး	religion	S	C	monk
        phongyikyaung	ဘုန်းကြီးကျောင်း	religion	S	C	monastery
        phongyikyaungthwa	ဘုန်းကြီးကျောင်းသွား	religion	S	C	go to the monastery
        sadhu	သာဓု	religion	S	C	sadhu
        sadhuu	သာဓု	religion	S	V	doubled u of sadhu	sadhu
        shikho	ရှိခိုး	religion	S	C	pay respect
        shikhochit	ရှိခိုးချင်	religion	S	C	want to pay respect
        tankho	တန်ခိုး	religion	S	C	power glory
        taya	တရား	religion	S	C	dhamma / law
        tayahtain	တရားထိုင်	religion	S	C	sit in meditation
        tayahtainpar	တရားထိုင်ပါ	religion	S	C	please meditate
        tayapwe	တရားပွဲ	religion	S	C	sermon event
        thila	သီလ	religion	S	C	sila
        thilashin	သီလရှင်	religion	S	C	nun
        thinkann	သင်္ကန်း	religion	S	C	monk robe
        ahluuhin	အာလူးဟင်း	vegetable	S	C	potato curry
        buthi	ဘူးသီး	vegetable	S	C	gourd
        gawhpi	ဂေါ်ဖီ	vegetable	S	C	cabbage
        gawhpihtope	ဂေါ်ဖီထုပ်	vegetable	S	C	headed cabbage
        gawhpii	ဂေါ်ဖီ	vegetable	S	V	doubled i of gawhpi	gawhpi
        hinthi	ဟင်းသီး	vegetable	S	C	vegetable fruit
        hinywat	ဟင်းရွက်	vegetable	S	C	leafy greens
        hmo	မှို	vegetable	S	C	mushroom
        hmolay	မှိုလေး	vegetable	S	C	little mushroom
        khayanchin	ခရမ်းချဉ်	vegetable	S	C	tomato; tomato English omitted
        khayanhin	ခရမ်းဟင်း	vegetable	S	C	eggplant curry
        kyatthingkha	ကြက်ဟင်းခါး	vegetable	S	C	bitter gourd
        kyatthunni	ကြက်သွန်နီ	vegetable	S	C	red onion
        kyatthunsein	ကြက်သွန်စိမ်း	vegetable	S	C	green onion
        monlau	မုန်လာဥ	vegetable	S	C	radish
        monnyin	မုန်ညင်း	vegetable	S	C	mustard greens
        ngaroke	ငရုတ်	vegetable	S	C	chili
        ngarokesi	ငရုတ်သီး	vegetable	S	C	chili fruit
        pangawhpi	ပန်းဂေါ်ဖီ	vegetable	S	C	cauliflower
        pegyi	ပဲကြီး	vegetable	S	C	big beans
        pyawng	ပြောင်း	vegetable	S	C	corn
        pyawnggyi	ပြောင်းကြီး	vegetable	S	C	big corn
        ywat	ရွက်	vegetable	S	C	leaf
        """
    )
}

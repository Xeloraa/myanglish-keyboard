package com.myanglish.keyboard.engine.data.phase6

import com.myanglish.keyboard.engine.data.Phase6Format
import com.myanglish.keyboard.engine.data.RomanMapping

/**
 * colors / animals / plants / body / clothing / household extras.
 * Hand-curated Phase 6 development rows. Not an imported dictionary.
 */
internal object Phase6BatchD {
    val rows: List<RomanMapping> = Phase6Format.parse(
        """
        beelay	ဘဲလေး	animal	S	C	duckling; belay omitted (ဘယ် Ambiguous)
        hngetgyi	ငှက်ကြီး	animal	S	C	big bird
        hngetkaung	ငှက်ကောင်း	animal	S	C	nice bird
        hngetmee	ငှက်မ	animal	S	C	hen bird
        khwegyi	ခွေးကြီး	animal	S	C	big dog
        khwekaung	ခွေးကောင်း	animal	S	C	good dog
        khwekyauk	ခွေးကြောက်	animal	S	C	fear dogs
        kyaah	ကျား	animal	S	C	tiger
        kyaahh	ကျား	animal	S	V	doubled h of kyaah	kyaah
        kyaahkyauk	ကျားကြောက်	animal	S	C	fear tigers
        kyaahlay	ကျားလေး	animal	S	C	tiger cub
        kyathtii	ကြက်ထီး	animal	S	C	rooster
        kyatlay	ကြက်လေး	animal	S	C	chick
        kyatmee	ကြက်မ	animal	S	C	hen
        kyonggyi	ကြောင်ကြီး	animal	S	C	big cat
        kyongkaung	ကြောင်ကောင်း	animal	S	C	good cat
        mwayegyi	မြွေကြီး	animal	S	C	big snake
        mwayekyauk	မြွေကြောက်	animal	S	C	fear snakes
        myauk	မျောက်	animal	S	C	monkey
        myauklay	မျောက်လေး	animal	S	C	young monkey
        ngarrgyi	ငါးကြီး	animal	S	C	big fish
        ngarrlay	ငါးလေး	animal	S	C	little fish
        nwarhtii	နွားထီး	animal	S	C	bull
        nwarlaygyi	နွားလေးကြီး	animal	S	C	big calf informal
        nwarmee	နွားမ	animal	S	C	cow
        pazungyi	ပုစွန်ကြီး	animal	S	C	big shrimp
        pinlelngarr	ပင်လယ်ငါး	animal	S	C	sea fish
        sikelay	ဆိတ်လေး	animal	S	C	kid goat
        sikelaychin	ဆိတ်လေးချင်	animal	S	C	want a kid goat
        sone	ဆင်	animal	S	C	elephant; son omitted (English)
        sonechin	ဆင်ချင်	animal	S	C	want an elephant
        sonee	ဆင်	animal	S	V	doubled e of sone	sone
        sonelay	ဆင်လေး	animal	S	C	young elephant
        thaminn	သမင်	animal	S	C	deer; htamin remains rice
        weathtii	ဝက်ထီး	animal	S	C	boar
        weatlaygyi	ဝက်လေးကြီး	animal	S	C	big piglet informal
        weatwun	ဝက်ဝံ	animal	S	C	bear
        youn	ယုန်	animal	S	C	rabbit
        younchin	ယုန်ချင်	animal	S	C	want a rabbit
        younlay	ယုန်လေး	animal	S	C	young rabbit
        aathwe	အသည်း	body	S	C	liver
        aayay	အရေ	body	S	C	skin
        ayoe	အရိုး	body	S	C	bone
        chyegyi	ခြေကြီး	body	S	C	big foot
        chyepate	ခြေဖဝါး	body	S	C	sole
        chyetaung	ခြေထောက်	body	S	C	leg
        chyetaungna	ခြေထောက်နာ	body	S	C	leg pain
        hnalone	နှလုံး	body	S	C	heart
        hnaloneshi	နှလုံးရှိ	body	S	C	has a heart
        kharr	ခါး	body	S	C	waist; khana omitted (ambiguous)
        khounggyi	ခေါင်းကြီး	body	S	C	big head
        khoungnatal	ခေါင်းနာတေလ်	body	S	C	head hurts
        kyaukkap	ကျောက်ကပ်	body	S	C	kidney
        leikpine	လည်ပင်း	body	S	C	neck
        letnyo	လက်ညှိုး	body	S	C	index finger
        lettgyi	လက်ကြီး	body	S	C	big hand
        lettkhone	လက်ကောက်	body	S	C	wrist
        lettna	လက်နာ	body	S	C	hand pain
        myetkhone	မျက်ခုံး	body	S	C	eyebrow
        myetlone	မျက်လုံး	body	S	C	eyeball
        myetloneshi	မျက်လုံးရှိ	body	S	C	has eyes
        pah	ပါး	body	S	C	cheek
        sonpin	ဆံပင်	body	S	C	hair
        sonpingyi	ဆံပင်ကြီး	body	S	C	long hair
        sonpinhnatpar	ဆံပင်ညှပ်ပါ	body	S	C	please cut hair
        sonpinshay	ဆံပင်ရှည်	body	S	C	long hair alt
        sonpintoh	ဆံပင်တို	body	S	C	short hair
        ainkjigyi	အင်္ကျီကြီး	clothing	S	C	big shirt
        ainkjikaung	အင်္ကျီကောင်း	clothing	S	C	nice shirt
        ainkjiwut	အင်္ကျီဝတ်	clothing	S	C	wear a shirt
        baungbee	ဘောင်းဘီ	clothing	S	C	pants
        baungbeegyi	ဘောင်းဘီကြီး	clothing	S	C	big pants
        baungbeekaung	ဘောင်းဘီကောင်း	clothing	S	C	nice pants
        baungbeewut	ဘောင်းဘီဝတ်	clothing	S	C	wear pants
        jakin	ဂျာကင်	clothing	S	C	jacket loanword
        jakinn	ဂျာကင်	clothing	S	V	doubled n of jakin	jakin
        jakinwut	ဂျာကင်ဝတ်	clothing	S	C	wear a jacket
        lettkhonewut	လက်ကောက်ဝတ်	clothing	S	C	wear a bracelet
        longyigyi	လုံချည်ကြီး	clothing	S	C	big longyi
        longyikaung	လုံချည်ကောင်း	clothing	S	C	nice longyi
        longyiwut	လုံချည်ဝတ်	clothing	S	C	wear a longyi
        moeka	မိုးကာ	clothing	S	C	raincoat
        moekawut	မိုးကာဝတ်	clothing	S	C	wear a raincoat
        phanatgyi	ဖိနပ်ကြီး	clothing	S	C	big shoe
        phanatkaung	ဖိနပ်ကောင်း	clothing	S	C	nice shoes
        phanatlay	ဖိနပ်လေး	clothing	S	C	small shoe
        phanatwut	ဖိနပ်ဝတ်	clothing	S	C	wear shoes
        puwah	ပုဝါ	clothing	S	C	shawl
        puwahwut	ပုဝါဝတ်	clothing	S	C	wear a shawl
        tishut	တီရှပ်	clothing	S	C	t-shirt loanword
        tishutt	တီရှပ်	clothing	S	V	doubled t of tishut	tishut
        tishutwut	တီရှပ်ဝတ်	clothing	S	C	wear a t-shirt
        uhotekaung	ဦးထုပ်ကောင်း	clothing	S	C	nice hat
        uhotelay	ဦးထုပ်လေး	clothing	S	C	small hat
        wutson	ဝတ်စုံ	clothing	S	C	outfit; standalone wut omitted (English slang)
        wutsonkaung	ဝတ်စုံကောင်း	clothing	S	C	nice outfit
        wutsonwut	ဝတ်စုံဝတ်	clothing	S	C	wear an outfit
        ahleimaw	အလိမ္မော်	color	S	C	orange color
        ahnee	အနီ	color	S	V	ae of ahni	ahni
        ahnet	အနက်	color	S	C	black
        ahnetkarr	အနက်ကား	color	S	C	black car
        ahnetyaung	အနက်ရောင်	color	S	C	black color
        ahnetyaungwut	အနက်ရောင်ဝတ်	color	S	C	wear black
        ahni	အနီ	color	S	C	red
        ahnikarr	အနီကား	color	S	C	red car
        ahniyaung	အနီရောင်	color	S	C	red color
        ahniyaungwut	အနီရောင်ဝတ်	color	S	C	wear red
        ahpya	အပြာ	color	S	C	blue
        ahpyayaung	အပြာရောင်	color	S	C	blue color
        ahpyu	အဖြူ	color	S	C	white
        ahpyuain	အဖြူအင်္ကျီ	color	S	C	white shirt
        ahpyukarr	အဖြူကား	color	S	C	white car
        ahpyuu	အဖြူ	color	S	V	doubled u of ahpyu	ahpyu
        ahpyuyaung	အဖြူရောင်	color	S	C	white color
        ahpyuyaungwut	အဖြူရောင်ဝတ်	color	S	C	wear white
        ahsein	အစိမ်း	color	S	C	green
        ahseinain	အစိမ်းအင်္ကျီ	color	S	C	green shirt
        ahseinyaung	အစိမ်းရောင်	color	S	C	green color
        ahwah	အဝါ	color	S	C	yellow
        ahwahyaung	အဝါရောင်	color	S	C	yellow color
        khayanyaung	ခရမ်းရောင်	color	S	C	purple
        miikhoy	မီးခိုး	color	S	C	gray
        miikhoyyaung	မီးခိုးရောင်	color	S	C	gray color
        ngweyaung	ငွေရောင်	color	S	C	silver color
        shweyaung	ရွှေရောင်	color	S	C	gold color
        shweyaunghla	ရွှေရောင်လှ	color	S	C	pretty gold color
        almari	အယ်လ်မာရီ	household	S	C	cupboard loanword
        awutshawsat	အဝတ်လျှော်စက်	household	S	C	washing machine
        eakon	အဲယားကွန်း	household	S	C	air-con loanword; aircon English omitted
        eakonn	အဲယားကွန်း	household	S	V	doubled n of eakon	eakon
        eakonphwint	အဲယားကွန်းဖွင့်	household	S	C	turn on the air-con
        eakonpite	အဲယားကွန်းပိတ်	household	S	C	turn off the air-con
        eayakhann	ဧည့်ခန်း	household	S	C	living / guest room
        eikkhann	အိပ်ခန်း	household	S	C	bedroom
        eiksaung	အိပ်စောင်	household	S	C	blanket; saung remains wait
        eikyagyi	အိပ်ရာကြီး	household	S	C	big bed
        eikyalay	အိပ်ရာလေး	household	S	C	small bed
        hinkhwe	ဟင်းခွက်	household	S	C	curry bowl
        hmanpyin	မှန်ပြင်	household	S	C	mirror
        hsuunlay	ဇွန်းလေး	household	S	C	small spoon
        khoungaone	ခေါင်းအုံး	household	S	C	pillow
        kyanpyin	ကြမ်းပြင်	household	S	C	floor
        maikrowae	မိုက်ခရိုဝေ့	household	S	C	microwave loanword
        miiphokhann	မီးဖိုခန်း	household	S	C	kitchen
        miipholay	မီးဖိုလေး	household	S	C	small stove
        myethnarkyet	မျက်နှာကျက်	household	S	C	ceiling
        narbann	နံရံ	household	S	C	wall
        pankangyi	ပန်ကာကြီး	household	S	C	big fan
        pankanphwint	ပန်ကာဖွင့်	household	S	C	turn on the fan
        pankanpite	ပန်ကာပိတ်	household	S	C	turn off the fan
        pwegyi	ပွဲကြီး	household	S	C	big platter
        pyatinpaukphwint	ပြတင်းပေါက်ဖွင့်	household	S	C	open the window
        pyatinpaukpite	ပြတင်းပေါက်ပိတ်	household	S	C	close the window
        saatkhwe	ဆန်ခွက်	household	S	C	rice bowl
        sakhwe	စားခွက်	household	S	C	bowl
        sapya	ဆပ်ပြာ	household	S	C	soap
        sapyingyi	စားပွဲကြီး	household	S	C	big dining table
        tadarr	တံခါး	household	S	C	door; tandar remains bridge
        tadarrphwint	တံခါးဖွင့်	household	S	C	open the door
        tadarrpite	တံခါးပိတ်	household	S	C	close the door
        thantshinyaylote	သန့်ရှင်းရေးလုပ်	household	S	C	do the cleaning
        thotepuwa	သုတ်ပဝါ	household	S	C	towel
        thwatitehsay	သွားတိုက်ဆေး	household	S	C	toothpaste
        thwatitehtan	သွားတိုက်တံ	household	S	C	toothbrush
        yaychokhann	ရေချိုးခန်း	household	S	C	bathroom
        yaykhethada	ရေခဲသေတ္တာ	household	S	C	refrigerator
        yaykhethadaa	ရေခဲသေတ္တာ	household	S	V	doubled a of yaykhethada	yaykhethada
        yaykwegyi	ရေခွက်ကြီး	household	S	C	big water cup
        yayohgyi	ရေအိုးကြီး	household	S	C	big water pot
        ahpin	အပင်	plant	S	C	plant
        ahpinlay	အပင်လေး	plant	S	C	little plant
        ahpinwel	အပင်ဝယ်	plant	S	C	buy a plant
        hngetpyawpin	ငှက်ပျောပင်	plant	S	C	banana plant
        myak	မြက်	plant	S	C	grass
        myaklay	မြက်လေး	plant	S	C	little grass
        myakpin	မြက်ပင်	plant	S	C	grass plant
        ohnpin	အုန်းပင်	plant	S	C	coconut tree
        ohnthigyi	အုန်းသီးကြီး	plant	S	C	big coconut
        panhlakaung	ပန်းလှကောင်း	plant	S	C	a nice pretty flower
        panpin	ပန်းပင်	plant	S	C	flower plant
        panpinlay	ပန်းပင်လေး	plant	S	C	little flower plant
        panpinwel	ပန်းပင်ဝယ်	plant	S	C	buy a flower plant
        panyi	ပန်းကြီး	plant	S	C	big flower
        thayetpin	သရက်ပင်	plant	S	C	mango tree
        thitgyi	သစ်ကြီး	plant	S	C	big tree
        thitpinlay	သစ်ပင်လေး	plant	S	C	little tree
        thitywat	သစ်ရွက်	plant	S	C	leaf
        thitywatlay	သစ်ရွက်လေး	plant	S	C	little leaf
        wah	ဝါး	plant	S	C	bamboo
        wahgyi	ဝါးကြီး	plant	S	C	big bamboo
        wahpin	ဝါးပင်	plant	S	C	bamboo plant
        """
    )
}

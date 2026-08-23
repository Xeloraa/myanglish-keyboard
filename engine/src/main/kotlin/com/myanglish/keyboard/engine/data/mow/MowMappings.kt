package com.myanglish.keyboard.engine.data.mow

import com.myanglish.keyboard.engine.data.MappingConfidence
import com.myanglish.keyboard.engine.data.MappingSource
import com.myanglish.keyboard.engine.data.Phase6Format
import com.myanglish.keyboard.engine.data.RomanMapping

/**
 * Derived from Myanmar Open Wordnet 0.1.3 (CC BY 4.0).
 * Romanization is project-authored user-style Myanglish, not MLCTS.
 * Hand-curated project rows are not stored here.
 */
internal object MowMappings {
    val rows: List<RomanMapping> = Phase6Format.parse(
        """
        lettlwe	လက်လွယ်	adjective	S	C	MOW 0.1.3 01111418-a; composed from project Myanglish pieces
        sonpinmashibu	ဆံပင်မရှိဘူး	adjective	S	C	MOW 0.1.3 00210848-a; composed from project Myanglish pieces
        hmanpyaung	မှန်ပြောင်း	noun	S	C	MOW 0.1.3 02841315-n; composed from project Myanglish pieces
        hnakhoung	နှာခေါင်း	noun	S	C	MOW 0.1.3 05598147-n; composed from project Myanglish pieces
        hninthsahsi	နှင်းဆီ	noun	S	C	MOW 0.1.3 12620196-n; composed from project Myanglish pieces
        lainchaung	လည်ချောင်း	noun	S	C	MOW 0.1.3 05547508-n; composed from project Myanglish pieces
        lettchaung	လက်ချောင်း	noun	S	C	MOW 0.1.3 05566504-n; composed from project Myanglish pieces
        lettyayetoh	လက်ရေးတို	noun	S	C	MOW 0.1.3 06350127-n; composed from project Myanglish pieces
        myaypelay	မြေပဲ	noun	S	C	MOW 0.1.3 07737745-n; composed from project Myanglish pieces
        narywat	နားရွက်	noun	S	C	MOW 0.1.3 05323889-n; composed from project Myanglish pieces
        ngwehtein	ငွေထိန်း	noun	S	C	MOW 0.1.3 10727256-n; composed from project Myanglish pieces
        nwarsaa	နွားစာ	noun	S	C	MOW 0.1.3 07800740-n; composed from project Myanglish pieces
        nyachan	ညချမ်း	noun	S	C	MOW 0.1.3 15167906-n; composed from project Myanglish pieces
        pinlelkyanpyin	ပင်လယ်ကြမ်းပြင်	noun	S	C	MOW 0.1.3 09376526-n; composed from project Myanglish pieces
        saaateik	စာအိတ်	noun	S	C	MOW 0.1.3 03291819-n; composed from project Myanglish pieces
        taunsike	တောင်ဆိတ်	noun	S	C	MOW 0.1.3 02418465-n; composed from project Myanglish pieces
        tauntann	တောင်တန်း	noun	S	C	MOW 0.1.3 09403734-n; composed from project Myanglish pieces
        tawwkyong	တောကြောင်	noun	S	C	MOW 0.1.3 02124623-n; composed from project Myanglish pieces
        tawwweat	တောဝက်	noun	S	C	MOW 0.1.3 02396427-n; composed from project Myanglish pieces
        yaykaukmyit	ရေခဲမြစ်	noun	S	C	MOW 0.1.3 09289331-n; composed from project Myanglish pieces
        yaykauktaun	ရေခဲတောင်	noun	S	C	MOW 0.1.3 09308572-n; composed from project Myanglish pieces
        yaynwayohh	ရေနွေးအိုး	noun	S	C	MOW 0.1.3 04397768-n; composed from project Myanglish pieces
        yeemaye	ရဲမေ	noun	S	C	MOW 0.1.3 10449412-n; composed from project Myanglish pieces
        ywatthinbaw	ရွက်သင်္ဘော	noun	S	C	MOW 0.1.3 04128837-n; composed from project Myanglish pieces
        kywattet	ကြွက်တက်	verb	S	C	MOW 0.1.3 00031068-v; composed from project Myanglish pieces
        twetchet	တွက်ချက်	verb	S	C	MOW 0.1.3 00637259-v; composed from project Myanglish pieces
        """
    ).map { row ->
        row.copy(
            source = MappingSource.MOW,
            confidence = MappingConfidence.NORMAL,
        )
    }
}

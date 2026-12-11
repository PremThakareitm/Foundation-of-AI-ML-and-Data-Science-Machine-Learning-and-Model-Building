# Error Taxonomy – Deployed model (Ensemble NB + LR @ threshold 0.33), validation set

Total errors: **363** (92 false negatives, 271 false positives). Full list in `results/error_taxonomy_all.csv`; 44 hand-reviewed examples in `results/error_taxonomy_sample40.csv`.

> Categories were assigned by keyword rules and then spot-checked. Treat the counts as a first pass; reassign individual rows by hand where the rule picked the wrong cause.


## False negatives – real disasters missed (costliest)

| Category | Count | Meaning |
|---|---|---|
| News report with uncommon vocabulary | 39 | Real-labelled tweet with a link but few known disaster words – the model does not recognise the vocabulary. |
| Rare disaster vocabulary / possible label noise | 29 | Very low probability; on inspection many are mislabelled in the Kaggle set (known ~1–2% noise). |
| Real event described casually/figuratively | 11 | Genuine event told in casual tone ('looks like a war zone but power back in 4 hours'). |
| Too short / little context | 7 | ≤6 cleaned words – not enough evidence. |
| First-hand report, informal wording | 5 | Eyewitness language (we/our/my street) with slang instead of disaster terms. |
| Historical disaster reference | 1 | Past disaster references labelled as real. |

**News report with uncommon vocabulary** – examples
- (p=0.12) Chernobyl disaster - Wikipedia the free encyclopedia don't you just love the nuclear technology it's so glorious  https://t.co/GHucazjSxB
- (p=0.15) Chick masturbates a guy until she gets exploded on her face &gt; http://t.co/5QhoeHE9hf
- (p=0.21) Chiasson Sens can't come to deal #ColoradoAvalanche #Avalanche http://t.co/2bk7laGMa9 http://t.co/bkDGCfsuiQ
- (p=0.33) I accidentally killed an 87 day snap streak and now I wanna accidentally fall off a cliff ????????????????????

**Rare disaster vocabulary / possible label noise** – examples
- (p=0.25) 5/6 will destroy Reg C competitiveness.   The entire region will B over-saturated.   Yes Brockton gets $12M and RegC Commonwealth PPC and
- (p=0.23) @freddiedeboer @Thucydiplease then you have rise of Coates Charleston massacre Walter Scott and black twitter more broadly as well.
- (p=0.21) But if you build an army of 100 dogs and their leader is a lion all dogs will fight like a lion.
- (p=0.06) You can never escape me. Bullets don't harm me. Nothing harms me. But I know pain. I know pain. Sometimes I share it. With someone like you.

**Real event described casually/figuratively** – examples
- (p=0.26) @TradCatKnight (1) Russia may have played into reason but that link is BS.  Okanowa was bloody and mainline invasion looked like a bloody
- (p=0.19) @Bill_Roose That looks so desolate and just...depressing
- (p=0.25) @Raishimi33 :) well I think that sounds like a fine plan where little derailment is possible so I applaud you :)
- (p=0.18) I call it a little bit of your blizzard?

**Too short / little context** – examples
- (p=0.31) #Battlefield 1942 forgotten hope secret weapons
- (p=0.31) My hand is burning
- (p=0.22) @Stretcher @witter @Rexyy @Towel show me a picture of it
- (p=0.23) Ina Buted Girl Crush??

**First-hand report, informal wording** – examples
- (p=0.15) @UnrealTouch fuck sake john Jesus my heart just sunk.
- (p=0.17) I agree with certain cultural appropriation things but honestly if u looked at my house it screams appropriation bc Buddhas and stuff-
- (p=0.24) @Eazzy_P we will never know what would have happened but the govt seemed to think that their beliefs warranted the deaths of innocent japs
- (p=0.23) @Glenstannard @EssexWeather do you know where abouts as I heard emergency services near by

**Historical disaster reference** – examples
- (p=0.29) #hot  Funtenna: hijacking computers to send data as sound waves [Black Hat 2015] http://t.co/J2aQs5loxu #prebreak #best

## False positives – false alarms

| Category | Count | Meaning |
|---|---|---|
| News about non-emergency / ambiguous headline | 129 | Headline-style text with disaster words about something that is not an active emergency (product news, crime reports, 'disaster' used loosely). |
| Disaster keyword out of context | 104 | Words like storm, fire, crash, lightning used in everyday or neutral sense. |
| Metaphor / figurative use | 21 | 'this song is fire', 'my heart is a war zone', 'tracks … TEARS' – figurative language. |
| Historical / anniversary mention | 10 | Past events, dated art titles, anniversaries – real word, not a current emergency. |
| Sarcasm / joke | 4 | lol/lmao/omg, music titles ('Fire Squad', 'Meltdown'). |
| Fiction / entertainment | 3 | Movies, zombie apocalypse, trailers, games. |

**News about non-emergency / ambiguous headline** – examples
- (p=0.38) Do you have a plan? Emergency Preparedness for #Families of Children with Special Needs  http://t.co/RdOVqaUAx5  #autism #specialneeds
- (p=0.39) Suggs &amp; Vivian to the rescue!  #psychrewatch
- (p=0.47) http://t.co/iNkuv5DNTX #auction #shoes Retro 5 fire red http://t.co/1cvEGTIZOG
- (p=0.65) Rightways: Building structural integrity &amp; failure: problems inspections  repair http://t.co/vz1irH0Nmm via @rightwaystan

**Disaster keyword out of context** – examples
- (p=0.56) Some crazy lightning outside
- (p=0.58) (  the abomination that maketh desolate: The antichrist desecrates the Jerusalem temple - Dan 9:27 Matt 24:1  )
- (p=0.80) if firefighters acted like cops they'd drive around shooting a flamethrower at burning buildings
- (p=0.47) Stream HYPE HURRICANE

**Metaphor / figurative use** – examples
- (p=0.34) Im Dead!!! My two Loves in 1 photo! My Heart exploded into a Million Pieces!!!  ?????????????? @BrandonSkeie @samsmithworld http://t.co/yEtagC2d8A
- (p=0.33) Looks like it may have been microsofts anti virus trying to update causing the meltdown
- (p=0.49) .@runjewels recently met with the @BBC to discuss race relations in America &amp; the benefits of rioting. #LoveIsLove  https://t.co/6Ce1vwOVHs
- (p=0.52) Look: #I have collapsed #after attempting to munch an endangered species.

**Historical / anniversary mention** – examples
- (p=0.44) Floods Fishing Finally Sunshine &amp; Fab Deals from Albertsons Anniversary Sale /Lauren Paints / a beautiful life http://t.co/CwHSLMB8x9
- (p=0.44) Save the Date! Saturday August 15 2015 is the Salisbury Fire Department Open House at 325 Cypress St 10am to... http://t.co/Oa6B0Z2H6Y
- (p=0.36) Mr. T stopped wearing gold chains in 2005 because he thought it would be an insult to the people who lost everything after Hurricane Katrina
- (p=0.51) 'Snowstorm' 36'x36' oil on canvas (2009) http://t.co/RCZAlRU05o #art #painting

**Sarcasm / joke** – examples
- (p=0.59) I liked a @YouTube video http://t.co/jK7nPdpWRo J. Cole - Fire Squad (2014 Forest Hills Drive)
- (p=0.45) @local_arsonist LMFAO
- (p=0.49) namjoon's FANTASTIC IS BOMB BYE OMG
- (p=0.77) DFR EP016 Monthly Meltdown - On Dnbheaven 2015.08.06 http://t.co/EjKRf8N8A8 #Drum and Bass #heavy #nasty http://t.co/SPHWE6wFI5

**Fiction / entertainment** – examples
- (p=0.40) 'Crash Test' Trailer: Paul Scheer &amp; Rob Huebel's Comedy Special Recorded on a ... http://t.co/flSa8mlDSn
- (p=0.79) Trafford Centre film fans angry after Odeon cinema evacuated following false fire alarm   http://t.co/6GLDwx71DA
- (p=0.46) candylit: Imagine sarumi in a zombie apocalypse Fighting back to back Heart to heart conversations over the... http://t.co/xIZkjffF29

## Takeaways
1. **Most FPs are news / neutral use of disaster words** – bag-of-words cannot tell *about* a fire from *in* a fire. Fix: features for first-person + present tense + location; a contextual model (e.g. DistilBERT).
2. **Metaphor & sarcasm FPs** are mostly cheap to dismiss; emoji features (🔥 😂) that cleaning removed would help.
3. **News vs first-hand:** the model is better at news-style reports (link + formal vocabulary) than at eyewitness slang – yet eyewitness posts are the most valuable to the cell. Add a first-person feature and verified-agency accounts.
4. **Negation and rare words (fixed in v2):** "ocean safe not danger" used to raise an alert because "ocean" (11 training tweets, 73% real) and "safe" (7, 71% real) lean towards disaster and "not" was ignored. v2 marks negated words and needs a well-attested disaster word for a high-priority alert. Checked by `tests/sanity_test.py`.
5. **A chunk of FNs is label noise** – these are not real misses and inflate the FN count.

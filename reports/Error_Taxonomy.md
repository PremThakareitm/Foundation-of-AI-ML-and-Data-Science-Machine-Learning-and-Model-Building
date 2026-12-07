# Error Taxonomy – Deployed model (Naive Bayes @ threshold 0.24), validation set

Total errors: **347** (95 false negatives, 252 false positives). Full list in `error_taxonomy_all.csv`; 45 hand-reviewed examples in `error_taxonomy_sample40.csv`.

> Categories were assigned by keyword rules and then spot-checked. Treat the counts as a first pass; reassign individual rows by hand where the rule picked the wrong cause.


## False negatives – real disasters missed (costliest)

| Category | Count | Meaning |
|---|---|---|
| News report with uncommon vocabulary | 41 | Real-labelled tweet with a link but few known disaster words – the model does not recognise the vocabulary. |
| Rare disaster vocabulary / possible label noise | 30 | Very low probability; on inspection many are mislabelled in the Kaggle set (known ~1–2% noise). |
| Real event described casually/figuratively | 10 | Genuine event told in casual tone ('looks like a war zone but power back in 4 hours'). |
| Too short / little context | 7 | ≤6 cleaned words – not enough evidence. |
| First-hand report, informal wording | 6 | Eyewitness language (we/our/my street) with slang instead of disaster terms. |
| Historical disaster reference | 1 | Past disaster references labelled as real. |

**News report with uncommon vocabulary** – examples
- (p=0.09) Thank you to @scegnews! Our neighborhood looks like a war zone but we had power back in 4 hours!
- (p=0.23) How long O Lord (Study 3)  The sixth seal opens the events of Revelation 12. The political upheaval in the Roman... http://t.co/GW0CXoOJyV
- (p=0.14) Chiasson Sens can't come to deal #ColoradoAvalanche #Avalanche http://t.co/2bk7laGMa9 http://t.co/bkDGCfsuiQ
- (p=0.03) Chernobyl disaster - Wikipedia the free encyclopedia don't you just love the nuclear technology it's so glorious  https://t.co/GHucazjSxB

**Rare disaster vocabulary / possible label noise** – examples
- (p=0.15) 5/6 will destroy Reg C competitiveness.   The entire region will B over-saturated.   Yes Brockton gets $12M and RegC Commonwealth PPC and
- (p=0.07) @PyramidHead76 one good thing came out of watching the film.  Was too traumatised to watch show so started Halt &amp; Catch Fire on Amazon. :D
- (p=0.01) You can never escape me. Bullets don't harm me. Nothing harms me. But I know pain. I know pain. Sometimes I share it. With someone like you.
- (p=0.23) @rvfriedmann Hell is just a fraction of his belief of total annihilation destruction of USA @LodiSilverado @ritzy_jewels

**Real event described casually/figuratively** – examples
- (p=0.13) @Lolly_Knickers It's a mudslide.  It's like chewing on a rubber tyre. And with those I'm DONE. #vaginaorcake #GBBO
- (p=0.09) @Bill_Roose That looks so desolate and just...depressing
- (p=0.08) @SatanaOfHell ever seen by far. A dreamy look came over his face and his ears flattened as he started to walk slowly toward her.* You'd-
- (p=0.06) I call it a little bit of your blizzard?

**Too short / little context** – examples
- (p=0.20) #Battlefield 1942 forgotten hope secret weapons
- (p=0.23) Avalanche City - Sunset http://t.co/48h3tLvLXr #nowplay #listen #radio
- (p=0.15) @Stretcher @witter @Rexyy @Towel show me a picture of it
- (p=0.13) Ina Buted Girl Crush??

**First-hand report, informal wording** – examples
- (p=0.16) #WorldWatchesFerguson #Florida @GovJayNixon @clairecmc How dare you turn our streets into a war zone -a war against CITIZENS?
- (p=0.13) @Eazzy_P we will never know what would have happened but the govt seemed to think that their beliefs warranted the deaths of innocent japs
- (p=0.08) I agree with certain cultural appropriation things but honestly if u looked at my house it screams appropriation bc Buddhas and stuff-
- (p=0.08) @UnrealTouch fuck sake john Jesus my heart just sunk.

**Historical disaster reference** – examples
- (p=0.16) #hot  Funtenna: hijacking computers to send data as sound waves [Black Hat 2015] http://t.co/J2aQs5loxu #prebreak #best

## False positives – false alarms

| Category | Count | Meaning |
|---|---|---|
| News about non-emergency / ambiguous headline | 123 | Headline-style text with disaster words about something that is not an active emergency (product news, crime reports, 'disaster' used loosely). |
| Disaster keyword out of context | 96 | Words like storm, fire, crash, lightning used in everyday or neutral sense. |
| Metaphor / figurative use | 15 | 'this song is fire', 'my heart is a war zone', 'tracks … TEARS' – figurative language. |
| Historical / anniversary mention | 10 | Past events, dated art titles, anniversaries – real word, not a current emergency. |
| Fiction / entertainment | 4 | Movies, zombie apocalypse, trailers, games. |
| Sarcasm / joke | 4 | lol/lmao/omg, music titles ('Fire Squad', 'Meltdown'). |

**News about non-emergency / ambiguous headline** – examples
- (p=0.38) My first staining attempt was a disaster https://t.co/buDmKE3nNf
- (p=0.45) @kaputt21 Hamburg Police Chief Gregory Wickett has told 7 Eyewitness News he 'can't confirm or deny' an investigation is underway.
- (p=0.42) 3 Bedrooms 1 Baths for sale in 29 Palms CA. (http://t.co/QMS8RRESsd) (YouTube Video:... http://t.co/zLa30jCsSQ
- (p=0.43) Dr. Jim &amp; the tsunami: The latest New Yorker warned us in no uncertain terms. Haven't you heard? The tsunami's... http://t.co/1RrEO2jG9u

**Disaster keyword out of context** – examples
- (p=0.53) Some crazy lightning outside
- (p=0.32) @Casper_rmg @BestComedyVine whats cracking cuz
- (p=0.83) if firefighters acted like cops they'd drive around shooting a flamethrower at burning buildings
- (p=0.60) @johngreen storm and silence by @RobThier_EN

**Metaphor / figurative use** – examples
- (p=0.59) A little filming inside a Nuclear Reactor at #Chernobyl @SonyProUSA @LumixUSA @DJIGlobal @ProfBrianCox @RT_America https://t.co/2GLjhvEAD9
- (p=0.34) Seriously these two tracks (one new one old) are amazing. Fond memories with TEARS. https://t.co/sZ2RvwpWhj https://t.co/laJx578DRu
- (p=0.28) .@LibertyGeek83 Something about kissing the ass of mass murderer doesn't sit right with me. @POTUS feels this is ok. http://t.co/LeJ5OnUs9Q
- (p=0.32) AmazonDeals: Skylanders Trap Team: Flip Wreck Character Pack - down 4.53% ($0.45) to $9.49 from $9.94 #Sale http://t.co/pMbuzfGIn3

**Historical / anniversary mention** – examples
- (p=0.33) Floods Fishing Finally Sunshine &amp; Fab Deals from Albertsons Anniversary Sale /Lauren Paints / a beautiful life http://t.co/CwHSLMB8x9
- (p=0.32) Save the Date! Saturday August 15 2015 is the Salisbury Fire Department Open House at 325 Cypress St 10am to... http://t.co/Oa6B0Z2H6Y
- (p=0.33) investigate why Robert mueller didn't respond to my complaints since Nov 2011 &amp; just left me/son out her in danger http://t.co/pe2D3HCsNI
- (p=0.48) 'Snowstorm' 36'x36' oil on canvas (2009) http://t.co/RCZAlRU05o #art #painting

**Fiction / entertainment** – examples
- (p=0.37) 16 Stylishly Unique Houses That Might Help You Survive the Zombie Apocalypse / http://t.co/AU3DBCI7nf http://t.co/BOvJRF62T7
- (p=0.29) 'Crash Test' Trailer: Paul Scheer &amp; Rob Huebel's Comedy Special Recorded on a ... http://t.co/flSa8mlDSn
- (p=0.90) Trafford Centre film fans angry after Odeon cinema evacuated following false fire alarm   http://t.co/6GLDwx71DA
- (p=0.34) candylit: Imagine sarumi in a zombie apocalypse Fighting back to back Heart to heart conversations over the... http://t.co/xIZkjffF29

**Sarcasm / joke** – examples
- (p=0.60) I liked a @YouTube video http://t.co/jK7nPdpWRo J. Cole - Fire Squad (2014 Forest Hills Drive)
- (p=0.43) @local_arsonist LMFAO
- (p=0.46) namjoon's FANTASTIC IS BOMB BYE OMG
- (p=0.89) DFR EP016 Monthly Meltdown - On Dnbheaven 2015.08.06 http://t.co/EjKRf8N8A8 #Drum and Bass #heavy #nasty http://t.co/SPHWE6wFI5

## Takeaways
1. **Most FPs are news / neutral use of disaster words** – bag-of-words cannot tell *about* a fire from *in* a fire. Fix: features for first-person + present tense + location; a contextual model (e.g. DistilBERT).
2. **Metaphor & sarcasm FPs** are mostly cheap to dismiss; emoji features (🔥 😂) that cleaning removed would help.
3. **News vs first-hand:** the model is better at news-style reports (link + formal vocabulary) than at eyewitness slang – yet eyewitness posts are the most valuable to the cell. Add a first-person feature and verified-agency accounts.
4. **A chunk of FNs is label noise** – these are not real misses and inflate the FN count.

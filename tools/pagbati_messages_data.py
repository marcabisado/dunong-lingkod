# Pagbati message library source. Run tools/pagbati_messages.py to build pagbati/messages.js.
# Taglish rule: no "mga" before an English plural word.
# Each entry is (Taglish, English). "formal" = Taos-puso, "fun" = Masaya, "short" = Maikli.

NEW_OCC = [
 # id, icon, en name, tl name, label en, label tl, stickers, template order
 ("xmas","🎄","Christmas","Pasko","Merry Christmas","Maligayang Pasko","🎄⭐🎁","pop story elegant scrap retro kawaii clean y2k mag dump bold neon verse"),
 ("newyr","🎆","New Year","Bagong Taon","Happy New Year","Manigong Bagong Taon","🎆🎉✨","neon bold pop story y2k mag dump retro elegant clean scrap kawaii verse"),
 ("easter","✝️","Easter","Pasko ng Pagkabuhay","He Is Risen","Siya’y Muling Nabuhay","✝️🌅🕊️","clean verse elegant story pop scrap kawaii y2k retro dump bold mag neon"),
 ("valentine","💗","Valentine’s Day","Araw ng mga Puso","Happy Valentine’s","Happy Hearts Day","💗🌹","kawaii scrap pop story clean elegant y2k dump retro neon bold mag verse"),
 ("mom","🌷","Mother’s Day","Araw ng mga Ina","Happy Mother’s Day","Happy Mother’s Day","🌷💐","clean elegant scrap kawaii pop story verse y2k dump retro mag bold neon"),
 ("dad","👔","Father’s Day","Araw ng mga Ama","Happy Father’s Day","Happy Father’s Day","👔💙","mag bold clean story pop elegant retro dump y2k scrap verse kawaii neon"),
 ("wedding","💒","Wedding","Kasal","Best Wishes","Best Wishes sa Bagong Kasal","💒💍💕","elegant clean scrap story pop mag verse retro dump y2k kawaii neon bold"),
 ("debut","👑","Debut (18th birthday)","Debut (18th birthday)","Happy 18th Birthday","Happy 18th Birthday","👑🌹✨","elegant mag story y2k pop dump neon kawaii scrap clean retro bold verse"),
 ("pastor","📖","For the pastor","Para sa pastor","Thank You, Pastor","Salamat, Pastor","📖🙏","clean elegant verse story pop scrap mag bold retro y2k dump kawaii neon"),
 ("churchan","⛪","Church anniversary","Anibersaryo ng church","Happy Church Anniversary","Maligayang Anibersaryo","⛪🎉","elegant clean pop story bold mag retro verse scrap y2k dump kawaii neon"),
 ("teacher","🍎","For a teacher","Para sa guro","Thank You, Teacher","Salamat, Teacher","🍎📚","pop kawaii scrap clean story elegant verse y2k dump retro bold mag neon"),
 ("encour","💪","Encouragement","Pampalakas-loob","Keep the Faith","Kapit Lang","💪🙏","verse clean story pop elegant scrap bold kawaii y2k retro dump mag neon"),
 ("farewell","✈️","Farewell / leaving","Paalam / aalis","Safe Travels","Ingat sa Biyahe","✈️💛","story pop clean scrap dump elegant verse y2k retro bold mag kawaii neon"),
]

GROUPS = [
 ("life","Life and family","Buhay at pamilya",["bday","debut","anniv","wedding","baby","mom","dad","valentine"]),
 ("win","Achievements","Tagumpay",["grad","board","promo","congrats"]),
 ("church","Church","Simbahan",["bapt","welcome","thanks","pastor","teacher","churchan"]),
 ("hol","Holidays","Holiday",["xmas","newyr","easter"]),
 ("care","Support and comfort","Pag-alalay",["well","encour","symp","farewell"]),
]

# Extra verses per occasion (the occasion's own verse stays first). Text is read from the
# KJV and Ang Biblia 1905 files in sermon-slides/bibles. (book, chapter, first verse, last verse)
VERSES = {
 "bday":[("Numbers",6,24,26),("Psalms",90,12,12)],
 "anniv":[("1 Corinthians",13,7,7),("Colossians",3,14,14)],
 "board":[("Psalms",126,3,3),("Proverbs",16,3,3)],
 "grad":[("Proverbs",3,5,6),("Psalms",32,8,8)],
 "baby":[("Psalms",139,14,14),("Luke",2,52,52)],
 "bapt":[("Romans",6,4,4),("2 Corinthians",5,17,17)],
 "promo":[("Proverbs",16,3,3),("Psalms",90,17,17)],
 "welcome":[("Psalms",133,1,1),("Ephesians",2,19,19)],
 "well":[("Jeremiah",17,14,14),("3 John",1,2,2)],
 "symp":[("Psalms",34,18,18),("Revelation",21,4,4)],
 "thanks":[("Hebrews",6,10,10),("Galatians",6,9,9)],
 "congrats":[("Psalms",118,23,23),("Philippians",1,6,6)],
 "xmas":[("Luke",2,11,11),("Isaiah",9,6,6),("Matthew",1,23,23),("John",3,16,16)],
 "newyr":[("Lamentations",3,22,23),("Isaiah",43,19,19),("2 Corinthians",5,17,17)],
 "easter":[("Matthew",28,6,6),("John",11,25,25),("1 Corinthians",15,57,57)],
 "valentine":[("1 John",4,19,19),("1 John",4,7,7),("Jeremiah",31,3,3)],
 "mom":[("Proverbs",31,28,28),("Proverbs",31,25,25),("Proverbs",31,30,30)],
 "dad":[("Proverbs",20,7,7),("Psalms",103,13,13),("Proverbs",23,24,24)],
 "wedding":[("Mark",10,9,9),("Genesis",2,24,24),("Ecclesiastes",4,9,9)],
 "debut":[("1 Timothy",4,12,12),("Proverbs",3,5,6),("Psalms",37,4,4)],
 "pastor":[("Jeremiah",3,15,15),("Hebrews",6,10,10),("1 Peter",5,4,4)],
 "churchan":[("Psalms",100,5,5),("Psalms",126,3,3),("Philippians",1,6,6)],
 "teacher":[("Daniel",12,3,3),("Proverbs",22,6,6),("Galatians",6,9,9)],
 "encour":[("Joshua",1,9,9),("Isaiah",40,31,31),("Isaiah",41,10,10)],
 "farewell":[("Psalms",121,8,8),("Numbers",6,24,26),("Psalms",139,9,10)],
}

# Messages. For the 12 first occasions these are added after the ones already in data.js.
# For the new occasions, formal[0] becomes the occasion's main greeting.
MSG = {
"bday":{
 "formal":[
  ("Maligayang kaarawan, {name}! Salamat sa Diyos sa buhay mo at sa lahat ng ginagawa Niya sa pamamagitan mo. Nawa’y lalo pang lumalim ang pag-ibig mo sa Kaniya ngayong taon.","Happy birthday, {name}! We thank God for your life and for all He does through you. May your love for Him grow even deeper this year."),
  ("Happy birthday, {name}! Ipinagdarasal namin na punuin ng Panginoon ang bagong taon mo ng kalusugan, kapayapaan at saganang biyaya.","Happy birthday, {name}! We pray the Lord fills your new year with good health, peace and abundant grace."),
  ("Happy birthday, {name}! Isa kang regalo sa pamilya at sa church. Salamat sa pagmamahal at paglilingkod mo. God bless you always!","Happy birthday, {name}! You are a gift to your family and to the church. Thank you for your love and service. God bless you always!"),
 ],
 "fun":[],
 "short":[
  ("HBD, {name}! Pagpalain ka pa lalo! 🎈","HBD, {name}! More blessings to you! 🎈"),
  ("Maligayang kaarawan, {name}! 🎂","Have a blessed birthday, {name}! 🎂"),
 ]},
"anniv":{
 "formal":[
  ("Happy {years}anniversary, {name}! Salamat sa magandang halimbawa ng pagsasamang tapat at puno ng pag-ibig. Patuloy kayong gamitin ng Panginoon.","Happy {years}anniversary, {name}! Thank you for showing us a marriage that is faithful and full of love. May the Lord keep using you both."),
  ("Happy anniversary, {name}! Nawa’y si Cristo pa rin ang sentro ng tahanan ninyo, sa saya man o sa pagsubok.","Happy anniversary, {name}! May Christ stay at the center of your home, in joy and in trials."),
  ("Happy {years}anniversary, {name}! Ipinagpapasalamat namin sa Diyos ang bawat taon na pinagsama Niya kayo. Marami pang taon ng pag-ibig at biyaya!","Happy {years}anniversary, {name}! We thank God for every year He has kept you together. Here’s to many more years of love and grace!"),
 ],
 "fun":[
  ("Happy anniversary, {name}! Kayo ang patunay na totoo ang forever, basta kasama si Lord. 😄","Happy anniversary, {name}! You are proof that forever is real, as long as the Lord is in it. 😄"),
 ],
 "short":[
  ("Happy anniversary, {name}! God bless your marriage! 💕","Happy anniversary, {name}! God bless your marriage! 💕"),
  ("Maligayang anibersaryo, {name}! 💍","Happy anniversary to you both, {name}! 💍"),
 ]},
"board":{
 "formal":[
  ("Congratulations, {name}! Hindi madali ang pinagdaanan mo, pero tapat ang Panginoon. Gamitin mo nawa ang propesyon mo para sa Kaniyang kaluwalhatian.","Congratulations, {name}! The road was not easy, but the Lord is faithful. May you use your profession for His glory."),
  ("Congratulations, {name}! Isang bagong yugto ang nagbukas. Nawa’y maging tapat at mapagpakumbaba ka sa bawat taong paglilingkuran mo.","Congratulations, {name}! A new chapter has opened. May you be faithful and humble toward everyone you will serve."),
 ],
 "fun":[
  ("Congrats, {name}! May lisensya ka na, pero ang lisensya mong manlibre, matagal nang aprubado. 😄🎓","Congrats, {name}! You have your license now, but your license to treat us was approved long ago. 😄🎓"),
 ],
 "short":[
  ("Board passer na si {name}! Praise God! ⭐","{name} is a board passer! Praise God! ⭐"),
  ("Licensed na, {name}! Congrats! 🎉","Officially licensed, {name}! Congrats! 🎉"),
 ]},
"grad":{
 "formal":[
  ("Congratulations, {name}! Sa bawat exam, project at puyat, kasama mo ang Panginoon. Siya rin ang gagabay sa susunod mong hakbang.","Congratulations, {name}! Through every exam, project and late night, the Lord was with you. He will guide your next steps too."),
  ("Congratulations, Graduate {name}! Proud kami sa sipag at tiyaga mo. Nawa’y gamitin mo ang natutunan mo para maglingkod sa Diyos at sa kapwa.","Congratulations, Graduate {name}! We are proud of your hard work and patience. May you use what you have learned to serve God and others."),
  ("Congratulations, {name}! Ang tunay na tagumpay ay ang lumakad kasama ng Diyos. Patuloy mo Siyang unahin sa lahat ng pangarap mo.","Congratulations, {name}! True success is walking with God. Keep putting Him first in all your dreams."),
 ],
 "fun":[
  ("Graduate na si {name}! Diploma: ✅ Toga: ✅ Next level: kasama si Lord. 🎓","{name} has graduated! Diploma: ✅ Toga: ✅ Next level: with the Lord. 🎓"),
 ],
 "short":[
  ("Congrats, Grad! Proud kami sa ’yo, {name}! 🎓","Congrats, Grad! We are proud of you, {name}! 🎓"),
  ("Graduate na si {name}! Praise God! 🎉","{name} is a graduate! Praise God! 🎉"),
 ]},
"baby":{
 "formal":[
  ("Congratulations, {name}! Nakikigalak kami sa pagdating ng inyong anak. Nawa’y lumaki siya sa pag-ibig at sa takot sa Panginoon.","Congratulations, {name}! We rejoice with you at the arrival of your little one. May the child grow up in love and in the fear of the Lord."),
  ("Congratulations, {name}! Ipinagdarasal namin ang kalusugan ng baby at ang lakas at karunungan ninyo bilang magulang.","Congratulations, {name}! We are praying for the baby’s health and for your strength and wisdom as parents."),
  ("Welcome, Baby {name}! Mahal ka ng Diyos bago ka pa isilang, at mahal ka na rin ng buong church family.","Welcome, Baby {name}! God loved you even before you were born, and the whole church family loves you already."),
 ],
 "fun":[
  ("Congrats, {name}! Goodbye tulog, hello puyat, pero sulit sa ganito ka-cute na blessing. 👶💕","Congrats, {name}! Goodbye sleep, hello late nights, but so worth it for a blessing this cute. 👶💕"),
  ("Welcome, Baby {name}! Pinakabagong member ng Sunday School, kailangan na lang munang matutong maglakad. 😄","Welcome, Baby {name}! The newest Sunday School member, who just needs to learn to walk first. 😄"),
 ],
 "short":[
  ("Congratulations sa new baby, {name}! 🍼","Congratulations on the new baby, {name}! 🍼"),
  ("Praise God sa bagong blessing, {name}! 💕","Praise God for the new blessing, {name}! 💕"),
 ]},
"bapt":{
 "formal":[
  ("Congratulations sa iyong binyag, {name}! Isang patotoo sa harap ng lahat na kay Cristo ka na. Nawa’y lumakad ka sa bagong buhay araw-araw.","Congratulations on your baptism, {name}! A testimony before everyone that you belong to Christ. May you walk in newness of life every day."),
  ("Pagpalain ka ng Diyos, {name}! Sa araw ng dedication mo, kasama ng iyong magulang, nangangako rin ang church na tutulong sa paglaki mo sa pananampalataya.","God bless you, {name}! On your dedication day, together with your parents, the church also promises to help you grow in faith."),
  ("Congratulations, {name}! Nagagalak ang langit at nagagalak din kami. Patuloy kang lumago sa Salita at sa panalangin.","Congratulations, {name}! Heaven rejoices and so do we. Keep growing in the Word and in prayer."),
 ],
 "fun":[
  ("Congrats, {name}! Lumubog ang dating ikaw, umahon ang bagong ikaw. Welcome sa pamilya! 💧🕊️","Congrats, {name}! The old you went under, the new you came up. Welcome to the family! 💧🕊️"),
  ("Dedicated na si {name}! Officially part na ng church nursery crew. 👶🕊️","{name} is dedicated! Officially part of the church nursery crew. 👶🕊️"),
 ],
 "short":[
  ("Welcome sa bagong buhay kay Cristo, {name}! 🕊️","Welcome to new life in Christ, {name}! 🕊️"),
  ("Pagpalain ka ng Diyos, {name}! ✨","God bless you, {name}! ✨"),
 ]},
"promo":{
 "formal":[
  ("Congratulations sa promotion, {name}! Nakita ng Panginoon ang tapat mong paggawa. Nawa’y gamitin ka Niya para pagpalain ang iyong katrabaho.","Congratulations on your promotion, {name}! The Lord saw your faithful work. May He use you to bless your co-workers."),
  ("Congratulations, {name}! Ipinagdarasal namin ang karunungan, lakas at integridad mo sa bagong responsibilidad.","Congratulations, {name}! We are praying for wisdom, strength and integrity as you take on new responsibilities."),
  ("Congratulations sa bagong trabaho, {name}! Sagot ito sa panalangin. Ibigay mo sa Diyos ang buong puso mo sa bawat araw ng trabaho.","Congratulations on the new job, {name}! It is an answer to prayer. Give God your whole heart every working day."),
 ],
 "fun":[
  ("Bagong ID, bagong desk, parehong puso para kay Lord. Congrats, {name}! 💼✨","New ID, new desk, same heart for the Lord. Congrats, {name}! 💼✨"),
  ("Congrats, {name}! Sana may libreng kape sa office, at sana mabilis ang WiFi. 😄 God bless!","Congrats, {name}! Hope the office has free coffee and fast WiFi. 😄 God bless!"),
 ],
 "short":[
  ("Congrats sa promotion, {name}! 🎉","Congrats on the promotion, {name}! 🎉"),
  ("God bless sa bagong trabaho, {name}! 💼","God bless your new job, {name}! 💼"),
 ]},
"welcome":{
 "formal":[
  ("Welcome, {name}! Salamat at pinili mong sumamba kasama namin. Nawa’y maramdaman mo agad na pamilya ka rito.","Welcome, {name}! Thank you for choosing to worship with us. We hope you feel at home here right away."),
  ("Welcome sa church family, {name}! May lugar ka rito para lumago, maglingkod at magmahal. Excited kaming makilala ka pa.","Welcome to the church family, {name}! There is a place here for you to grow, serve and love. We are excited to get to know you."),
  ("Welcome, {name}! Ipinagpapasalamat namin sa Diyos na dinala ka Niya rito. Kasama mo kami sa paglalakbay ng pananampalataya.","Welcome, {name}! We thank God for bringing you here. We walk with you on this journey of faith."),
 ],
 "fun":[
  ("Welcome, {name}! Ang mga tao rito, mahilig kumain at magdasal, hindi laging sa ganoong pagkakasunod. 😄🤝","Welcome, {name}! People here love to eat and pray, not always in that order. 😄🤝"),
  ("Welcome, {name}! Paalala lang: pag dalawang Linggo kang sunod-sunod na umattend, isasali ka na namin sa choir. 🎶","Welcome, {name}! Fair warning: come two Sundays in a row and we’ll sign you up for the choir. 🎶"),
 ],
 "short":[
  ("Welcome, {name}! Masaya kaming kasama ka! 🤝","Welcome, {name}! So glad you’re here! 🤝"),
  ("Welcome home, {name}! ✨","Welcome home, {name}! ✨"),
 ]},
"well":{
 "formal":[
  ("{name}, ipinagdarasal ka ng buong church family. Nawa’y maramdaman mo ang kapayapaan at presensya ng Panginoon habang nagpapagaling ka.","{name}, the whole church family is praying for you. May you feel the Lord’s peace and presence as you recover."),
  ("Get well soon, {name}! Kasama mo ang Diyos na nagpapagaling. Magpahinga ka at magtiwala sa Kaniya.","Get well soon, {name}! The God who heals is with you. Rest and trust in Him."),
  ("Pagaling ka agad, {name}! Hindi ka nag-iisa. Nandito kami para sa ’yo, sa panalangin at sa anumang kailangan mo.","Get well soon, {name}! You are not alone. We are here for you, in prayer and in whatever you need."),
 ],
 "fun":[
  ("Pagaling ka, {name}! Nami-miss ka na ng upuan mo sa church, pati ng potluck. 🍲🌿","Get well, {name}! Your seat at church misses you, and so does the potluck. 🍲🌿"),
  ("Get well soon, {name}! Doctor’s orders: pahinga, tubig, at maraming dasal mula sa amin. 💐","Get well soon, {name}! Doctor’s orders: rest, water, and lots of prayers from us. 💐"),
 ],
 "short":[
  ("Ipinagdarasal ka namin, {name}! 🙏","We are praying for you, {name}! 🙏"),
  ("Get well soon, {name}! 💐","Get well soon, {name}! 💐"),
 ]},
"symp":{
 "formal":[
  ("Taos-puso kaming nakikiramay, {name}. Nawa’y ang Diyos ng lahat ng kaaliwan ang yumakap sa inyo sa panahong ito.","Our heartfelt condolences, {name}. May the God of all comfort hold you close in this time."),
  ("{name}, kasama ninyo kami sa pagdadalamhati. Salamat sa Diyos sa buhay na ipinahiram Niya sa amin. Ipinagdarasal namin ang buong pamilya.","{name}, we grieve with you. We thank God for the life He lent to us. We are praying for your whole family."),
  ("Nakikiramay kami, {name}. Hindi namin kayang alisin ang sakit, pero nandito kami. Nawa’y bigyan kayo ng Panginoon ng kapayapaang higit sa pang-unawa.","We are so sorry for your loss, {name}. We cannot take away the pain, but we are here. May the Lord give you the peace that passes understanding."),
  ("Nakikiramay kami, {name}. Nawa’y aliwin kayo ng pag-asang muli tayong magkikita sa piling ng Panginoon.","Our sympathy, {name}. May you be comforted by the hope that we will see each other again in the presence of the Lord."),
 ],
 "fun":[],
 "short":[
  ("Ipinagdarasal namin kayo, {name}. 🕊️","We are praying for you, {name}. 🕊️"),
  ("Taos-pusong pakikiramay, {name}.","With deepest sympathy, {name}."),
 ]},
"thanks":{
 "formal":[
  ("Salamat, {name}! Malaking pagpapala sa amin ang tahimik mong paglilingkod. Ang Panginoon ang gaganti sa ’yo.","Thank you, {name}! Your quiet service is a big blessing to us. The Lord will reward you."),
  ("Maraming salamat, {name}, sa oras, lakas at pusong ibinibigay mo. Hindi ito nasasayang sa Panginoon.","Thank you so much, {name}, for the time, strength and heart you give. None of it is wasted in the Lord."),
  ("Salamat, {name}! Dahil sa ’yo, mas magaan ang gawain at mas masaya ang church. Pagpalain ka nang lubos ng Diyos.","Thank you, {name}! Because of you, the work is lighter and the church is happier. May God bless you richly."),
 ],
 "fun":[
  ("Salamat, {name}! Ikaw ang church superhero na walang kapa pero laging handa. 💪🙏","Thank you, {name}! Our church superhero, no cape but always ready. 💪🙏"),
  ("Thank you, {name}! Kulang ang ‘salamat,’ kaya dinagdagan namin ng dasal at merienda. 😄","Thank you, {name}! ‘Thanks’ isn’t enough, so we’re adding prayers and snacks. 😄"),
 ],
 "short":[
  ("Salamat sa lahat, {name}! 💛","Thanks for everything, {name}! 💛"),
  ("God bless you, {name}! Salamat! 🙏","God bless you, {name}! Thank you! 🙏"),
 ]},
"congrats":{
 "formal":[
  ("Congratulations, {name}! Ang Diyos na nagsimula ng mabuting gawa sa ’yo ang magpapatuloy nito. Sa Kaniya ang lahat ng papuri.","Congratulations, {name}! The God who began a good work in you will carry it on. All praise to Him."),
  ("Congratulations, {name}! Nakikigalak kami sa pagpapalang ito. Patuloy kang maging mapagpakumbaba at mapagpasalamat.","Congratulations, {name}! We rejoice with you in this blessing. Keep a humble and grateful heart."),
  ("Congratulations, {name}! Bunga ito ng sipag, tiyaga at biyaya ng Panginoon. Proud kami sa ’yo!","Congratulations, {name}! This is the fruit of hard work, patience and the grace of the Lord. We are proud of you!"),
 ],
 "fun":[
  ("Congrats, {name}! Ang galing mo, pero mas magaling si Lord. Team effort! ⭐😄","Congrats, {name}! You’re amazing, but the Lord is more amazing. Team effort! ⭐😄"),
  ("Congrats, {name}! Pa-shawarma ka naman diyan. Joke lang (pero sana hindi). 🎉","Congrats, {name}! Shawarma on you? Just kidding (but hopefully not). 🎉"),
 ],
 "short":[
  ("Congrats, {name}! Praise God! 🎉","Congrats, {name}! Praise God! 🎉"),
  ("Proud kami sa ’yo, {name}! ⭐","So proud of you, {name}! ⭐"),
 ]},

# ---------- new occasions ----------
"xmas":{
 "formal":[
  ("Maligayang Pasko, {name}! Nawa’y punuin ni Jesus, ang pinakadakilang Regalo, ang inyong tahanan ng kapayapaan, saya at pag-ibig.","Merry Christmas, {name}! May Jesus, the greatest Gift, fill your home with peace, joy and love."),
  ("Merry Christmas, {name}! Higit sa handaan at regalo, si Cristo ang dahilan ng ating pagdiriwang. Nawa’y mas makilala mo pa Siya ngayong Pasko.","Merry Christmas, {name}! More than the feast and the gifts, Christ is the reason we celebrate. May you know Him more this Christmas."),
  ("Maligayang Pasko, {name}! Salamat sa Diyos na dumating Siya para sa atin. Pagpalain ka at ang buong pamilya mo.","Merry Christmas, {name}! Thank God that He came for us. God bless you and your whole family."),
  ("Merry Christmas, {name}! Nawa’y ang liwanag mula sa sabsaban ang pumawi sa anumang dilim ngayong taon. Si Emmanuel, ang Diyos na kasama natin.","Merry Christmas, {name}! May the light from the manger drive away any darkness this year. Emmanuel, God with us."),
 ],
 "fun":[
  ("Merry Christmas, {name}! Tandaan: si Jesus ang birthday celebrant, ang hamon at keso de bola ay bonus lang. 🎄😄","Merry Christmas, {name}! Remember: Jesus is the birthday celebrant; the ham and the queso de bola are just a bonus. 🎄😄"),
  ("Maligayang Pasko, {name}! Sana kasing-dami ng gabi ng Simbang Gabi ang blessings mo, at kasing-tamis ng bibingka. 🎁","Merry Christmas, {name}! May your blessings be as many as the nights of Simbang Gabi, and as sweet as bibingka. 🎁"),
  ("Merry Christmas, {name}! Wala kaming 13th month pay na maibibigay, pero may dasal at pagmamahal kami para sa ’yo. 💝","Merry Christmas, {name}! We have no 13th month pay to give, but we have prayers and love for you. 💝"),
 ],
 "short":[
  ("Maligayang Pasko, {name}! 🎄","Merry Christmas, {name}! 🎄"),
  ("Merry Christmas, {name}! Si Jesus ang dahilan! ✨","Merry Christmas, {name}! Jesus is the reason! ✨"),
  ("Isang pinagpalang Pasko, {name}! 🎁","Have a blessed Christmas, {name}! 🎁"),
 ]},
"newyr":{
 "formal":[
  ("Manigong Bagong Taon, {name}! Nawa’y maging taon ito ng mas malalim na pananampalataya, mas matibay na pamilya at sariwang biyaya mula sa Panginoon.","Happy New Year, {name}! May this be a year of deeper faith, a stronger family and fresh grace from the Lord."),
  ("Happy New Year, {name}! Anuman ang dala ng bagong taon, kasama natin ang Diyos na hindi nagbabago.","Happy New Year, {name}! Whatever the new year brings, the unchanging God is with us."),
  ("Manigong Bagong Taon, {name}! Salamat sa Panginoon sa katapatan Niya noong nakaraang taon. Sa Kaniya natin ipagkatiwala ang bawat araw na darating.","Happy New Year, {name}! We thank the Lord for His faithfulness last year. Let us trust Him with every day to come."),
  ("Happy New Year, {name}! Bagong taon, bagong pagkakataon na mahalin ang Diyos at ang kapwa. God bless your year!","Happy New Year, {name}! A new year, a new chance to love God and others. God bless your year!"),
 ],
 "fun":[
  ("Happy New Year, {name}! New Year’s resolution: mas maraming Bible reading, mas kaunting lechon. Subukan natin. 😄🎆","Happy New Year, {name}! New Year’s resolution: more Bible reading, less lechon. Let’s try. 😄🎆"),
  ("Happy New Year, {name}! Hindi mo kailangang tumalon sa hatinggabi para tumangkad, si Lord ang nagpapalago sa ’yo. 🙌","Happy New Year, {name}! No need to jump at midnight to grow taller; the Lord is the one who makes you grow. 🙌"),
  ("Manigong Bagong Taon, {name}! Labindalawang bilog na prutas? Sige. Pero mas maganda: labindalawang buwan kasama si Jesus. 🍇","Happy New Year, {name}! Twelve round fruits? Sure. But even better: twelve months with Jesus. 🍇"),
 ],
 "short":[
  ("Manigong Bagong Taon, {name}! 🎆","Happy New Year, {name}! 🎆"),
  ("Happy New Year, {name}! God bless your year! ✨","Happy New Year, {name}! God bless your year! ✨"),
  ("Isang pinagpalang bagong taon, {name}! 🙏","Have a blessed new year, {name}! 🙏"),
 ]},
"easter":{
 "formal":[
  ("Blessed Easter, {name}! Buhay si Jesus! Dahil nabuhay Siya, may pag-asa tayo ngayon at magpakailanman.","Blessed Easter, {name}! Jesus is alive! Because He lives, we have hope today and forever."),
  ("Happy Resurrection Sunday, {name}! Walang laman ang libingan, at puno ng pag-asa ang ating puso.","Happy Resurrection Sunday, {name}! The tomb is empty, and our hearts are full of hope."),
  ("Blessed Easter, {name}! Nawa’y ang kapangyarihang bumuhay kay Cristo ang magbigay sa ’yo ng bagong lakas araw-araw.","Blessed Easter, {name}! May the power that raised Christ give you new strength every day."),
  ("Siya’y muling nabuhay, {name}! Salamat sa krus at sa libingang walang laman. Patuloy tayong mamuhay para sa Kaniya.","He is risen, {name}! Thank God for the cross and the empty tomb. Let us keep living for Him."),
 ],
 "fun":[
  ("Happy Easter, {name}! Hanapin ang eggs, pero mas mahalaga: alam natin kung nasaan si Jesus. Buhay Siya! 🥚✝️","Happy Easter, {name}! Go find the eggs, but more importantly, we know where Jesus is. He is alive! 🥚✝️"),
  ("Blessed Easter, {name}! Ang pinakamagandang plot twist sa kasaysayan: walang laman ang libingan! 🙌","Blessed Easter, {name}! The best plot twist in history: the tomb is empty! 🙌"),
  ("Happy Easter, {name}! Lunes na bukas, pero buhay pa rin si Jesus, kaya kaya natin ’to. 💪","Happy Easter, {name}! It’s Monday tomorrow, but Jesus is still alive, so we can do this. 💪"),
 ],
 "short":[
  ("Siya’y muling nabuhay! Blessed Easter, {name}! ✝️","He is risen! Blessed Easter, {name}! ✝️"),
  ("Happy Easter, {name}! 🌅","Happy Easter, {name}! 🌅"),
  ("Buhay si Jesus! God bless, {name}! 🙌","Jesus is alive! God bless, {name}! 🙌"),
 ]},
"valentine":{
 "formal":[
  ("Happy Valentine’s Day, {name}! Mahal ka ng Diyos nang higit sa kaya mong isipin, at mahal ka rin namin.","Happy Valentine’s Day, {name}! God loves you more than you can imagine, and we love you too."),
  ("Happy Hearts Day, {name}! Nawa’y ang pag-ibig ni Cristo ang maging sukatan ng pagmamahal natin sa isa’t isa.","Happy Hearts Day, {name}! May the love of Christ be the measure of how we love one another."),
  ("Happy Valentine’s, {name}! Salamat sa pag-ibig mong matiyaga, mabait at tapat. Isa kang regalo mula sa Panginoon.","Happy Valentine’s, {name}! Thank you for a love that is patient, kind and faithful. You are a gift from the Lord."),
  ("Happy Valentine’s Day, {name}! Single man o taken, buo ka kay Jesus. Mahal ka at pinili ka Niya.","Happy Valentine’s Day, {name}! Single or taken, you are complete in Jesus. You are loved and chosen by Him."),
 ],
 "fun":[
  ("Happy Valentine’s, {name}! Roses are red, violets are blue, God is love, at mahal ka namin, totoo. 🌹","Happy Valentine’s, {name}! Roses are red, violets are blue, God is love, and we love you too. 🌹"),
  ("Happy Hearts Day, {name}! Walang ka-date? Okay lang, may Bible study tayo, may pansit pa. 😄💗","Happy Hearts Day, {name}! No date? That’s okay, we have Bible study, and pancit too. 😄💗"),
  ("Happy Valentine’s, {name}! Ang love language ng church: pagkain, dasal, at walang sawang group chat. 💬💗","Happy Valentine’s, {name}! The church love language: food, prayer and a never-ending group chat. 💬💗"),
 ],
 "short":[
  ("Happy Hearts Day, {name}! 💗","Happy Hearts Day, {name}! 💗"),
  ("Mahal ka ng Diyos, {name}! 💕","God loves you, {name}! 💕"),
  ("Happy Valentine’s, {name}! 🌹","Happy Valentine’s, {name}! 🌹"),
 ]},
"mom":{
 "formal":[
  ("Happy Mother’s Day, {name}! Salamat sa walang sawang pagmamahal, pag-aalaga at panalangin mo. Isa kang malaking biyaya mula sa Panginoon.","Happy Mother’s Day, {name}! Thank you for your endless love, care and prayers. You are a great blessing from the Lord."),
  ("Happy Mother’s Day, {name}! Sa bawat luto, bawat payo at bawat dasal sa gabi, nakikita namin ang pag-ibig ng Diyos sa ’yo.","Happy Mother’s Day, {name}! In every meal, every piece of advice and every night prayer, we see God’s love in you."),
  ("Happy Mother’s Day, {name}! Nawa’y bigyan ka ng Panginoon ng lakas, pahinga at saya na kasing-laki ng ibinibigay mo sa amin.","Happy Mother’s Day, {name}! May the Lord give you strength, rest and joy as big as what you give us."),
  ("Happy Mother’s Day, {name}! Salamat sa pagiging ina sa marami, sa bahay man o sa church. Pagpalain ka nang lubos.","Happy Mother’s Day, {name}! Thank you for mothering so many, at home and in the church. May you be richly blessed."),
 ],
 "fun":[
  ("Happy Mother’s Day, {name}! Ikaw ang original na GPS: alam mo kung nasaan ang lahat ng gamit sa bahay. 😄🌷","Happy Mother’s Day, {name}! You are the original GPS: you know where everything in the house is. 😄🌷"),
  ("Happy Mother’s Day, {name}! Salamat sa bawat ‘Kumain ka na ba?’ na laging may kasamang pagmamahal. 🍚💕","Happy Mother’s Day, {name}! Thank you for every ‘Have you eaten?’ that always comes with love. 🍚💕"),
  ("Happy Mother’s Day, {name}! Prayer warrior, chef, nurse, at taga-hanap ng nawawalang tsinelas. Ikaw ’yan! 💐","Happy Mother’s Day, {name}! Prayer warrior, chef, nurse and finder of lost slippers. That’s you! 💐"),
 ],
 "short":[
  ("Happy Mother’s Day, {name}! 🌷","Happy Mother’s Day, {name}! 🌷"),
  ("Mahal ka namin, {name}! Happy Mother’s Day! 💕","We love you, {name}! Happy Mother’s Day! 💕"),
  ("God bless you, {name}! 💐","God bless you, {name}! 💐"),
 ]},
"dad":{
 "formal":[
  ("Happy Father’s Day, {name}! Salamat sa sipag, sakripisyo at tahimik na pagmamahal mo. Ang Panginoon ang gaganti sa lahat ng ibinigay mo.","Happy Father’s Day, {name}! Thank you for your hard work, sacrifice and quiet love. The Lord will reward all that you have given."),
  ("Happy Father’s Day, {name}! Salamat sa pagiging halimbawa ng pananampalataya at katapatan sa aming pamilya.","Happy Father’s Day, {name}! Thank you for being an example of faith and faithfulness to our family."),
  ("Happy Father’s Day, {name}! Nawa’y patuloy kang gabayan ng Ama sa langit habang pinangungunahan mo ang iyong tahanan.","Happy Father’s Day, {name}! May the Father in heaven keep guiding you as you lead your home."),
  ("Happy Father’s Day, {name}! Pagpalain ka ng Diyos ng kalusugan, karunungan at pahinga. Mahal ka namin!","Happy Father’s Day, {name}! May God bless you with health, wisdom and rest. We love you!"),
 ],
 "fun":[
  ("Happy Father’s Day, {name}! Salamat sa dad jokes na hindi nakakatawa pero tinatawanan pa rin namin. 😄👔","Happy Father’s Day, {name}! Thank you for the dad jokes that aren’t funny but we laugh at anyway. 😄👔"),
  ("Happy Father’s Day, {name}! Ikaw ang aming repairman, driver, bodyguard at pinakamagaling na taga-ihaw. 🔧🍖","Happy Father’s Day, {name}! Our repairman, driver, bodyguard and best grill master. 🔧🍖"),
  ("Happy Father’s Day, {name}! Pahinga ka muna, kami na ang hahawak ng remote ngayon. Joke lang, sa ’yo na. 📺😄","Happy Father’s Day, {name}! Rest for now, we’ll take the remote today. Just kidding, it’s yours. 📺😄"),
 ],
 "short":[
  ("Happy Father’s Day, {name}! 👔","Happy Father’s Day, {name}! 👔"),
  ("Salamat sa lahat, {name}! Mahal ka namin! 💙","Thanks for everything, {name}! We love you! 💙"),
  ("God bless you, {name}! Happy Father’s Day! 🙏","God bless you, {name}! Happy Father’s Day! 🙏"),
 ]},
"wedding":{
 "formal":[
  ("Congratulations sa inyong kasal, {name}! Nawa’y si Cristo ang maging sentro ng inyong tahanan, at lumago ang pag-ibig ninyo araw-araw.","Congratulations on your wedding, {name}! May Christ be the center of your home, and may your love grow every day."),
  ("Best wishes, {name}! Ang pinagbuklod ng Diyos ay hindi dapat paghiwalayin ng tao. Ipinagdarasal namin ang isang tahanang puno ng pananampalataya at saya.","Best wishes, {name}! What God has joined together, let no one separate. We are praying for a home full of faith and joy."),
  ("Mabuhay ang bagong kasal, {name}! Salamat sa Diyos sa pag-ibig na pinagtagpo Niya. Nawa’y maging pagpapala kayo sa marami.","Long live the newlyweds, {name}! We thank God for the love He brought together. May you be a blessing to many."),
  ("Congratulations, {name}! Sa hirap at ginhawa, nawa’y laging magkahawak ang kamay ninyo at kumapit kayo sa Panginoon.","Congratulations, {name}! For better or for worse, may you always hold hands and hold on to the Lord."),
 ],
 "fun":[
  ("Congratulations, {name}! Tapos na ang ‘Kami na ba?’ Ngayon, ‘Tayo na habambuhay.’ 💒😄","Congratulations, {name}! No more ‘Are we a thing?’ Now it’s ‘Us, for life.’ 💒😄"),
  ("Best wishes, {name}! Tips mula sa church: sabay magdasal, sabay kumain, at mabilis mag-sorry. 💕","Best wishes, {name}! Tips from the church: pray together, eat together, and say sorry fast. 💕"),
  ("Mabuhay ang bagong kasal, {name}! Unang challenge: kaninong pamilya kayo sa Pasko? 😄🎄","Long live the newlyweds, {name}! First challenge: whose family do you spend Christmas with? 😄🎄"),
 ],
 "short":[
  ("Best wishes, {name}! 💒","Best wishes, {name}! 💒"),
  ("Mabuhay ang bagong kasal, {name}! 💍","Long live the newlyweds, {name}! 💍"),
  ("God bless your marriage, {name}! 💕","God bless your marriage, {name}! 💕"),
 ]},
"debut":{
 "formal":[
  ("Happy 18th birthday, {name}! Isang bagong yugto ng buhay ang nagsisimula. Nawa’y si Cristo ang unahin mo sa lahat ng pangarap at desisyon mo.","Happy 18th birthday, {name}! A new chapter of life begins. May you put Christ first in all your dreams and decisions."),
  ("Happy debut, {name}! Ang tunay na ganda ay ang pusong may takot sa Diyos. Proud kami sa taong ikaw ngayon.","Happy debut, {name}! True beauty is a heart that fears God. We are proud of the person you have become."),
  ("Happy 18th, {name}! Ipinagdarasal namin na gabayan ka ng Panginoon sa pag-aaral, sa pakikipagkaibigan at sa bawat hakbang patungo sa plano Niya.","Happy 18th, {name}! We pray the Lord guides you in your studies, your friendships and every step toward His plan."),
  ("Happy debut, {name}! Labingwalong taon ng katapatan ng Diyos. Marami pang darating, at kasama mo Siya sa lahat.","Happy debut, {name}! Eighteen years of God’s faithfulness. Many more are coming, and He is with you in all of them."),
 ],
 "fun":[
  ("Happy 18th, {name}! Legal age ka na, pero sa church, bunso ka pa rin namin. 😄👑","Happy 18th, {name}! You’re of legal age now, but at church you’re still our baby. 😄👑"),
  ("Happy debut, {name}! 18 roses, 18 candles, at walang katapusang blessings mula kay Lord. 🌹✨","Happy debut, {name}! 18 roses, 18 candles and endless blessings from the Lord. 🌹✨"),
  ("Happy 18th, {name}! Adulting starter pack: Bible, alarm clock, at maraming dasal namin. 📖⏰","Happy 18th, {name}! Adulting starter pack: a Bible, an alarm clock and lots of our prayers. 📖⏰"),
 ],
 "short":[
  ("Happy 18th birthday, {name}! 👑","Happy 18th birthday, {name}! 👑"),
  ("Happy debut, {name}! God bless you! 🌹","Happy debut, {name}! God bless you! 🌹"),
  ("Cheers to 18, {name}! ✨","Cheers to 18, {name}! ✨"),
 ]},
"pastor":{
 "formal":[
  ("Maraming salamat, {name}, sa tapat na pagtuturo ng Salita, sa panalangin at sa pagpapastol sa amin. Pagpalain ka at ang iyong pamilya.","Thank you, {name}, for faithfully teaching the Word, for your prayers and for shepherding us. God bless you and your family."),
  ("Salamat, {name}! Nakikita namin ang puyat, sakripisyo at luha sa likod ng bawat sermon. Ang Panginoon ang gaganti sa ’yo.","Thank you, {name}! We see the late nights, sacrifices and tears behind every sermon. The Lord will reward you."),
  ("Happy Pastor Appreciation, {name}! Ipinagdarasal namin ang lakas, karunungan at pahinga mo habang inaalagaan mo ang kawan ng Diyos.","Happy Pastor Appreciation, {name}! We pray for your strength, wisdom and rest as you care for God’s flock."),
  ("Salamat, {name}, sa pagiging pastol na may puso ni Cristo. Masaya kaming kasama ka sa ministeryo.","Thank you, {name}, for being a shepherd with the heart of Christ. We are glad to serve alongside you."),
 ],
 "fun":[
  ("Salamat, {name}! Pangako namin: mas kaunting antok sa sermon, mas maraming ‘Amen!’ 😄🙌","Thank you, {name}! We promise: less dozing during the sermon, more ‘Amen!’ 😄🙌"),
  ("Salamat, {name}! Pastor, counselor, IT support, at minsan janitor pa. Magpahinga ka rin, ha. 💛","Thank you, {name}! Pastor, counselor, IT support, and sometimes janitor too. Please rest as well. 💛"),
  ("Salamat, {name}! Kapag sinabi mong 30 minutes lang ang sermon, alam naming 45 ’yan, pero sulit lahat. 📖😄","Thank you, {name}! When you say the sermon is just 30 minutes, we know it’s 45, but it’s all worth it. 📖😄"),
 ],
 "short":[
  ("Salamat sa pagpapastol, {name}! 📖","Thank you for shepherding us, {name}! 📖"),
  ("God bless you, {name}! Mahal ka namin! 💛","God bless you, {name}! We love you! 💛"),
  ("Salamat sa Salita at sa puso mo, {name}! 🙏","Thank you for the Word and your heart, {name}! 🙏"),
 ]},
"churchan":{
 "formal":[
  ("Happy church anniversary, {name}! Bawat taon, nakikita natin ang katapatan ng Diyos. Sa Kaniya ang lahat ng papuri!","Happy church anniversary, {name}! Every year we see the faithfulness of God. All praise to Him!"),
  ("Maligayang anibersaryo, {name}! Salamat sa Panginoon sa mga taon ng pagsamba, paglilingkod at pagmamahalan. Patuloy tayong maging ilaw sa ating komunidad.","Happy anniversary, {name}! We thank the Lord for years of worship, service and love. Let us keep being a light in our community."),
  ("Happy anniversary, {name}! Hanggang dito ay tinulungan tayo ng Panginoon, at Siya rin ang magdadala sa atin sa susunod pang mga taon.","Happy anniversary, {name}! Thus far the Lord has helped us, and He will carry us through the years to come."),
  ("Maligayang anibersaryo, {name}! Salamat sa bawat pastor, leader at miyembrong naging bahagi ng kuwentong ito. To God be the glory!","Happy anniversary, {name}! Thank you to every pastor, leader and member who has been part of this story. To God be the glory!"),
 ],
 "fun":[
  ("Happy church anniversary, {name}! Ilang taon na, ilang potluck na, at hindi pa rin nauubos ang biyaya. 🍲🎉","Happy church anniversary, {name}! So many years, so many potlucks, and the grace still hasn’t run out. 🍲🎉"),
  ("Happy anniversary, {name}! Luma man o bago ang building, tayo ang tunay na church, at ang saya natin! ⛪💛","Happy anniversary, {name}! Old building or new, we are the real church, and we’re a happy bunch! ⛪💛"),
  ("Happy church anniversary, {name}! Cake, kantahan, at testimony na lumalampas sa oras. Perfect na anniversary ’yan! 🎂🙌","Happy church anniversary, {name}! Cake, singing and testimonies that go overtime. That’s a perfect anniversary! 🎂🙌"),
 ],
 "short":[
  ("Happy church anniversary, {name}! ⛪","Happy church anniversary, {name}! ⛪"),
  ("To God be the glory, {name}! 🙌","To God be the glory, {name}! 🙌"),
  ("Maligayang anibersaryo, {name}! 🎉","Happy anniversary, {name}! 🎉"),
 ]},
"teacher":{
 "formal":[
  ("Salamat, {name}, sa tiyaga at pagmamahal mo sa pagtuturo. Patuloy na lalago sa puso ng mga bata ang binhing itinanim mo.","Thank you, {name}, for your patience and love in teaching. The seeds you plant will keep growing in the hearts of the children."),
  ("Happy Teachers’ Day, {name}! Salamat sa paghubog hindi lang ng isip kundi pati ng puso. Pagpalain ka ng Panginoon.","Happy Teachers’ Day, {name}! Thank you for shaping not just minds but hearts. May the Lord bless you."),
  ("Salamat, {name}! Bawat Sunday School lesson, bawat kuwento at bawat dasal kasama ang mga bata, hindi nasasayang sa Panginoon.","Thank you, {name}! Every Sunday School lesson, every story and every prayer with the kids is never wasted in the Lord."),
  ("Salamat, {name}, sa pagiging liwanag sa iyong estudyante. Mula sa Diyos ang gantimpala mo.","Thank you, {name}, for being a light to your students. Your reward comes from God."),
 ],
 "fun":[
  ("Happy Teachers’ Day, {name}! Salamat sa pasensyang mas mahaba pa sa listahan ng assignments. 📚😄","Happy Teachers’ Day, {name}! Thank you for patience longer than the list of assignments. 📚😄"),
  ("Salamat, {name}! Ikaw lang ang kayang magpatahimik sa 20 bata sa isang tingin lang. Superpower! 🍎","Thank you, {name}! Only you can quiet 20 kids with a single look. Superpower! 🍎"),
  ("Salamat, {name}! A+ ka sa amin, walang curve. ✏️💛","Thank you, {name}! You get an A+ from us, no curve. ✏️💛"),
 ],
 "short":[
  ("Salamat sa pagtuturo, {name}! 🍎","Thank you for teaching, {name}! 🍎"),
  ("Happy Teachers’ Day, {name}! 📚","Happy Teachers’ Day, {name}! 📚"),
  ("God bless you, {name}! ✏️","God bless you, {name}! ✏️"),
 ]},
"encour":{
 "formal":[
  ("{name}, hindi ka nag-iisa. Kasama mo ang Panginoon sa bawat laban, at kasama mo rin kami sa panalangin.","{name}, you are not alone. The Lord is with you in every battle, and we are with you in prayer."),
  ("Kapit lang, {name}! Ang Diyos na nagsimula ng mabuting gawa sa ’yo ang tatapos nito. Hindi ka Niya pababayaan.","Hold on, {name}! The God who began a good work in you will finish it. He will never leave you."),
  ("Lakasan mo ang loob mo, {name}. Hindi ang pagsubok na ito ang katapusan ng kuwento mo. Hawak ka ng Diyos.","Take heart, {name}. This trial is not the end of your story. God is holding you."),
  ("Ipinagdarasal ka namin, {name}. Nawa’y bigyan ka ng Panginoon ng bagong lakas, gaya ng agilang lumilipad nang mataas.","We are praying for you, {name}. May the Lord renew your strength, like an eagle soaring high."),
 ],
 "fun":[
  ("Kaya mo ’yan, {name}! At kung hindi mo kaya, kaya ni Lord. May kape pa tayo. ☕💪","You can do it, {name}! And if you can’t, the Lord can. Plus, there’s coffee. ☕💪"),
  ("Laban lang, {name}! Kahit low batt ka na, si Lord ang power bank mo. 🔋🙏","Keep going, {name}! Even when your battery is low, the Lord is your power bank. 🔋🙏"),
  ("Uy {name}, proud kami sa ’yo, kahit hindi mo pa nakikita kung gaano ka kalakas. Tuloy lang! 💛","Hey {name}, we’re proud of you, even if you can’t see yet how strong you are. Keep going! 💛"),
 ],
 "short":[
  ("Kapit lang, {name}! 🙏","Hold on, {name}! 🙏"),
  ("Kaya mo ’yan, {name}! 💪","You can do it, {name}! 💪"),
  ("Ipinagdarasal ka namin, {name}! 💛","We are praying for you, {name}! 💛"),
 ]},
"farewell":{
 "formal":[
  ("Ingat sa biyahe, {name}! Saan ka man dalhin ng Panginoon, kasama mo Siya, at kasama mo kami sa panalangin.","Safe travels, {name}! Wherever the Lord takes you, He is with you, and we are with you in prayer."),
  ("Paalam muna, {name}! Mami-miss ka namin. Nawa’y pagpalain ng Diyos ang bago mong trabaho at bantayan ka Niya habang malayo ka.","Goodbye for now, {name}! We will miss you. May God bless your new work and watch over you while you are far away."),
  ("Salamat sa lahat, {name}. Bahagi ka ng pamilyang ito saan ka man naroroon. Hihintayin namin ang pagbabalik mo.","Thank you for everything, {name}. You are part of this family wherever you are. We’ll be waiting for your return."),
  ("God bless sa bagong yugto, {name}! Ipinagdarasal namin ang kaligtasan mo, ang pamilyang maiiwan mo, at isang church na sasalubong sa ’yo roon.","God bless your new chapter, {name}! We are praying for your safety, for the family you leave behind, and for a church to welcome you there."),
 ],
 "fun":[
  ("Ingat, {name}! Huwag kalimutan ang Bible, ang charger, at kami sa video call tuwing Linggo. 📱✈️","Take care, {name}! Don’t forget your Bible, your charger, and us on video call every Sunday. 📱✈️"),
  ("Babay muna, {name}! Optional ang pasalubong, pero required ang pagbalik. 😄🧳","Bye for now, {name}! Pasalubong is optional, but coming back is required. 😄🧳"),
  ("Ingat sa biyahe, {name}! Malayo man tayo, iisa pa rin ang group chat natin. 💬💛","Safe travels, {name}! Distance can’t break our group chat. 💬💛"),
 ],
 "short":[
  ("Ingat sa biyahe, {name}! ✈️","Safe travels, {name}! ✈️"),
  ("Mami-miss ka namin, {name}! 💛","We’ll miss you, {name}! 💛"),
  ("God bless your journey, {name}! 🙏","God bless your journey, {name}! 🙏"),
 ]},
}

#!/usr/bin/env python3
"""Builds the Free Bible Illustrations for Kids pages.

To add a picture: save it as bible-illustrations/<book>/img/<book>-NN-<slug>.jpg
(the file name is listed next to each scene below), then run
    python3 tools/illustrations.py && python3 tools/build.py
Scenes whose picture is not there yet are listed as "Paparating pa".
This script makes the small .webp preview, the zip of all pictures and both pages.
"""
import json, os, zipfile, html
from PIL import Image

B = 'https://agapay.dunong.org'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# (no., slug, title, reference, caption (Taglish), gospel hint or '', alt text (English))
GENESIS = [
 (1, 'let-there-be-light', 'Let There Be Light', 'Genesis 1:3–5',
  'Sa simula, madilim ang lahat. Pero sinabi ng Diyos, “Magkaroon ng liwanag!” at nagkaroon nga.',
  'Si Jesus ang Liwanag ng sanlibutan (Juan 8:12).',
  'Bright golden light breaking through dark swirling clouds over a deep, dark sea'),
 (2, 'sky-sea-land', 'Sky, Sea and Land', 'Genesis 1:6–13',
  'Ginawa ng Diyos ang langit, ang dagat at ang lupa. Pinatubo Niya ang mga halaman at puno na may bulaklak at bunga.', '',
  'New land with red mountains, a winding river, the sea and blooming fruit trees under golden light'),
 (3, 'sun-moon-stars', 'Sun, Moon and Stars', 'Genesis 1:14–19',
  'Inilagay ng Diyos ang araw para sa umaga, at ang buwan at mga bituin para sa gabi. Siya ang gumawa ng lahat ng ilaw sa langit!', '',
  'A bright sun on one side of the sky and a crescent moon with many stars on the other, over hills and a river'),
 (4, 'fish-and-birds', 'Fish and Birds', 'Genesis 1:20–23',
  'Pinuno ng Diyos ang dagat ng mga isda, dolphin at balyena, at ang langit ng iba’t ibang ibon.', '',
  'Smiling whales, dolphins, turtles and colorful fish in the sea, with flocks of birds in the sky'),
 (5, 'animals-and-people', 'Animals and People', 'Genesis 1:24–31',
  'Nilikha ng Diyos ang mga hayop, at pagkatapos ay ang unang lalaki at babae.',
  'Ginawa tayo ayon sa wangis ng Diyos, kaya mahalaga ang bawat tao sa Kanya.',
  'Adam and Eve in a garden full of animals, looking up at golden light from heaven'),
 (6, 'adam-names-the-animals', 'Adam Names the Animals', 'Genesis 2:19–20',
  'Dinala ng Diyos ang mga hayop kay Adan, at si Adan ang nagbigay ng pangalan sa bawat isa.', '',
  'Adam pointing and smiling among a lion, giraffe, sheep, peacock, monkey and parrot'),
 (7, 'eden-first-marriage', 'Eden and the First Marriage', 'Genesis 2:8–25',
  'Inilagay ng Diyos sina Adan at Eba sa magandang hardin ng Eden. Sila ang unang mag-asawa na pinagsama ng Diyos.', '',
  'Adam and Eve smiling together in the Garden of Eden by a river, with a glowing tree and animals'),
 (8, 'the-temptation', 'The Temptation', 'Genesis 3:1–6',
  'Nilinlang ng ahas si Eba. Kinain niya ang bunga na ipinagbawal ng Diyos, at binigyan din niya si Adan.', '',
  'A serpent in the forbidden tree offering fruit to a worried Eve, with Adam in the distance'),
 (9, 'hiding-from-god', 'Hiding from God', 'Genesis 3:8–10',
  'Nagtago sina Adan at Eba nang marinig nila ang Diyos sa hardin. Pero hinanap pa rin sila ng Diyos, dahil mahal Niya sila.',
  'Hinahanap ng Diyos ang mga naliligaw (Lucas 19:10).',
  'Adam and Eve in leaf clothes hiding behind bushes while golden light shines through the trees'),
 (10, 'gods-promise-and-covering', 'God’s Promise and Covering', 'Genesis 3:15, 21',
  'Binigyan ng Diyos sina Adan at Eba ng damit na gawa sa balat ng hayop. Nangako rin Siya na may darating na Tagapagligtas.',
  'Ito ang unang pangako tungkol sa Tagapagligtas, si Jesus.',
  'Adam and Eve kneeling in garments of skin under heavenly light, the serpent nearby'),
 (11, 'leaving-eden', 'Leaving Eden', 'Genesis 3:23–24',
  'Kinailangang umalis nina Adan at Eba sa Eden. Isang anghel na may nagliliyab na espada ang nagbantay sa daan pabalik.',
  'Binuksan ni Jesus ang daan pabalik sa Diyos (Juan 14:6).',
  'Adam and Eve walking out of the garden while an angel with a flaming sword guards the gate'),
 (12, 'cain-and-abel-offerings', 'Cain and Abel’s Offerings', 'Genesis 4:3–5',
  'Nag-alay si Abel ng pinakamagandang tupa niya nang may pananampalataya, at tinanggap ito ng Diyos. Hindi tinanggap ang handog ni Cain.',
  'Itinuturo nito si Jesus, ang Kordero ng Diyos (Juan 1:29).',
  'Abel kneeling by his glowing lamb with smoke rising to heaven, Cain frowning beside his grain offering'),
 (13, 'where-is-your-brother', '“Where Is Your Brother?”', 'Genesis 4:8–10',
  'Sa galit, sinaktan at pinatay ni Cain ang kapatid niyang si Abel. Tinanong siya ng Diyos, “Nasaan ang kapatid mo?”', '',
  'Cain alone and sorrowful in an empty field, a beam of light from heaven shining on him'),
 (14, 'enoch-walked-with-god', 'Enoch Walked with God', 'Genesis 5:21–24',
  'Lumakad si Enoc kasama ng Diyos araw-araw. Isang araw, kinuha siya ng Diyos at hindi na siya nakita.',
  'May langit para sa mga lumalakad kasama ng Diyos.',
  'An old man walking up a hill path into glowing light'),
 (15, 'noah-builds-the-ark', 'Noah Builds the Ark', 'Genesis 6:14–22',
  'Inutusan ng Diyos si Noe na gumawa ng malaking arko. Kahit pinagtatawanan siya, sinunod ni Noe ang lahat ng utos ng Diyos.', '',
  'Noah and his family building a huge wooden ark while neighbors laugh'),
 (16, 'animals-enter-the-ark', 'Animals Enter the Ark', 'Genesis 7:1–16',
  'Pumasok sa arko ang mga hayop, dalawa-dalawa. Pagkatapos, ang Diyos mismo ang nagsara ng pinto.',
  'Si Jesus ang pinto ng kaligtasan (Juan 10:9).',
  'Pairs of animals walking up the ramp into the ark'),
 (17, 'safe-in-the-flood', 'Safe in the Flood', 'Genesis 7:17–24',
  'Bumuhos ang ulan at binaha ang buong mundo. Pero ligtas si Noe at ang pamilya niya sa loob ng arko.',
  'Ligtas tayo kay Jesus.',
  'The ark floating on calm water in the rain, a warm lamp glowing in the window'),
 (18, 'the-dove-returns', 'The Dove Returns', 'Genesis 8:6–12',
  'Nagpalipad si Noe ng kalapati. Bumalik ito na may dalang dahon ng olibo. Humuhupa na ang baha!', '',
  'Noah smiling at the ark window as a dove flies back with an olive leaf'),
 (19, 'rainbow-promise', 'The Rainbow Promise', 'Genesis 8:20–9:17',
  'Sumamba si Noe at ang pamilya niya sa Diyos. Inilagay ng Diyos ang bahaghari bilang tanda ng Kanyang pangako.',
  'Tinutupad ng Diyos ang Kanyang mga pangako.',
  'Noah’s family worshiping at an altar under a big rainbow, the ark on a mountain'),
 (20, 'tower-of-babel', 'The Tower of Babel', 'Genesis 11:1–9',
  'Nagtayo ang mga tao ng mataas na tore para maging tanyag. Ginulo ng Diyos ang wika nila kaya hindi na sila nagkaintindihan.',
  'Sa Pentecostes, narinig ng mga tao ang Magandang Balita sa sarili nilang wika (Gawa 2).',
  'An unfinished tower and confused people who cannot understand each other'),
 (21, 'abrams-call', 'Abram’s Call', 'Genesis 12:1–5',
  'Tinawag ng Diyos si Abram na iwan ang bayan niya. Sumunod si Abram kahit hindi niya alam kung saan siya pupunta.',
  'Ang tunay na pananampalataya ay sumusunod (Hebreo 11:8).',
  'Abram and Sarai leaving the city gate with their family, sheep and camels, light shining on the road ahead'),
 (22, 'abram-and-lot-part', 'Abram and Lot Part Ways', 'Genesis 13:8–12',
  'Para walang away, pinapili ni Abram si Lot ng lupang titirhan. Pinili ni Lot ang luntiang lambak.', '',
  'Abram on a hill letting Lot choose the green valley'),
 (23, 'melchizedek-blessing', 'Melchizedek’s Blessing', 'Genesis 14:18–20',
  'Sinalubong ni Melquisedec, hari at pari, si Abram na may dalang tinapay at alak, at binasbasan siya.',
  'Si Jesus ang ating Punong Pari (Hebreo 7).',
  'A priest-king offering bread and wine to Abram'),
 (24, 'count-the-stars', 'Count the Stars', 'Genesis 15:5–6',
  'Sinabi ng Diyos kay Abram na bilangin ang mga bituin: ganoon karami ang magiging lahi niya. Naniwala si Abram sa Diyos.',
  'Itinuring siyang matuwid dahil sa pananampalataya (Roma 4:3).',
  'Abram outside his tent at night, arms open, looking up at countless stars'),
 (25, 'the-god-who-sees', 'The God Who Sees', 'Genesis 16:7–13',
  'Umiiyak si Hagar sa disyerto. Dumating ang anghel ng Panginoon at inaliw siya. Nakikita tayo ng Diyos!', '',
  'Hagar weeping by a desert spring as gentle light comforts her'),
 (26, 'three-visitors', 'Three Visitors', 'Genesis 18:1–15',
  'Pinagsilbihan ni Abraham ang tatlong bisita. Sinabi nila na magkakaanak si Sara, at natawa si Sara sa loob ng tolda.', '',
  'Abraham serving three travelers under trees while Sarah peeks from the tent'),
 (27, 'abraham-prays-for-sodom', 'Abraham Prays for Sodom', 'Genesis 18:22–33',
  'Nakiusap si Abraham sa Diyos para sa lungsod ng Sodoma, para hindi mapahamak ang mga matuwid doon.',
  'Ipinapanalangin tayo ni Jesus (Hebreo 7:25).',
  'Abraham on a hill praying toward heaven, a city far below'),
 (28, 'lot-rescued', 'Lot Is Rescued', 'Genesis 19:15–17',
  'Hinawakan ng mga anghel ang kamay ni Lot at ng pamilya niya at inilabas sila sa lungsod bago ito wasakin.',
  'Inililigtas ng Diyos ang mga matuwid (2 Pedro 2:7–9).',
  'Angels leading Lot’s family out by the hand at dawn'),
 (29, 'isaac-is-born', 'Isaac Is Born', 'Genesis 21:1–7',
  'Tinupad ng Diyos ang pangako Niya. Kahit matanda na, nagkaanak si Sara: si Isaac, na ang ibig sabihin ay “tawa.”',
  'Si Isaac ang ipinangakong anak.',
  'Elderly Sarah laughing with joy while holding baby Isaac'),
 (30, 'hagar-and-ishmael-saved', 'Hagar and Ishmael Are Saved', 'Genesis 21:14–19',
  'Naubusan ng tubig sina Hagar at Ismael sa disyerto. Ipinakita ng Diyos kay Hagar ang isang balon.', '',
  'An angel pointing Hagar to a spring of water in the desert while young Ishmael rests nearby'),
 (31, 'god-will-provide-a-lamb', 'God Will Provide a Lamb', 'Genesis 22:1–14',
  'Sinubok ng Diyos ang pananampalataya ni Abraham. Sa bundok, nagbigay ang Diyos ng tupang ihahandog kapalit ni Isaac.',
  'Si Jesus ang Korderong namatay kapalit natin.',
  'Abraham and Isaac joyful beside a stone altar with firewood, a ram in the bushes, light from above'),
 (32, 'rebekah-at-the-well', 'Rebekah at the Well', 'Genesis 24:15–20',
  'Pinainom ni Rebeka ang lingkod ni Abraham at pati ang mga kamelyo niya. Siya ang pinili ng Diyos para maging asawa ni Isaac.', '',
  'A young woman giving water to a servant and his camels at a well'),
 (33, 'esau-sells-his-birthright', 'Esau Sells His Birthright', 'Genesis 25:29–34',
  'Gutom na gutom si Esau mula sa pangangaso. Ipinagpalit niya ang karapatan niya bilang panganay sa isang mangkok ng nilaga ni Jacob.', '',
  'Tired hunter Esau trading for Jacob’s bowl of red stew'),
 (34, 'jacob-tricks-isaac', 'Jacob Tricks Isaac', 'Genesis 27:18–29',
  'Nagpanggap si Jacob na siya si Esau, may balat ng kambing sa braso, para makuha ang basbas ng bulag niyang ama na si Isaac.', '',
  'Blind Isaac touching Jacob’s arm covered in goat skins while Rebekah watches from the tent door'),
 (35, 'jacobs-ladder', 'Jacob’s Ladder', 'Genesis 28:10–17',
  'Nanaginip si Jacob ng hagdang abot hanggang langit, at umaakyat-baba rito ang mga anghel. Nangako ang Diyos na sasamahan siya.',
  'Si Jesus ang daan papunta sa langit (Juan 1:51).',
  'Jacob asleep on a stone pillow, a shining stairway with angels reaching to heaven'),
 (36, 'jacob-meets-rachel', 'Jacob Meets Rachel', 'Genesis 29:9–11',
  'Iginulong ni Jacob ang malaking bato sa balon para mapainom ang mga tupa ni Raquel.', '',
  'Jacob rolling the stone from a well for Rachel and her sheep'),
 (37, 'jacob-wrestles-with-god', 'Jacob Wrestles with God', 'Genesis 32:22–30',
  'Buong gabing nakipagbuno si Jacob at hindi bumitaw hangga’t hindi siya binabasbasan. Pinalitan ng Diyos ang pangalan niya: Israel.', '',
  'Jacob weeping and holding on tightly to a glowing figure of light by a river at daybreak'),
 (38, 'jacob-and-esau-make-peace', 'Jacob and Esau Make Peace', 'Genesis 33:1–4',
  'Tumakbo si Esau para salubungin si Jacob. Nagyakapan at nag-iyakan ang magkapatid.',
  'Gusto ng Diyos na magkasundo tayo.',
  'Esau and Jacob hugging and crying while their families and servants watch'),
 (39, 'josephs-colorful-coat', 'Joseph’s Colorful Coat', 'Genesis 37:3–4',
  'Binigyan ni Jacob si Jose ng makulay na damit. Nainggit ang mga kapatid ni Jose.', '',
  'Jacob with his arm around teen Joseph in a bright colorful coat while jealous brothers watch with arms crossed'),
 (40, 'josephs-dreams', 'Joseph’s Dreams', 'Genesis 37:5–11',
  'Nanaginip si Jose na yumuyuko sa kanya ang mga bigkis ng trigo, pati ang araw, buwan at labing-isang bituin.', '',
  'Teen Joseph asleep in his colorful coat, dreaming of sheaves of grain bowing and of the sun, moon and eleven stars'),
 (41, 'joseph-sold', 'Joseph Is Sold', 'Genesis 37:23–28',
  'Ipinagbili si Jose ng mga kapatid niya sa mga mangangalakal na papuntang Ehipto, sa halagang dalawampung pirasong pilak.',
  'Ipinagbili rin si Jesus sa halagang pilak.',
  'Joseph with his hands tied, led away by a trader while his brothers count silver coins and hold his colorful coat beside a well'),
 (42, 'faithful-in-potiphars-house', 'Faithful in Potiphar’s House', 'Genesis 39:2–6',
  'Naging alipin si Jose sa bahay ni Potifar. Naging tapat siya, at pinagpala ng Diyos ang lahat ng ginawa niya.', '',
  'Joseph managing a busy Egyptian household'),
 (43, 'dreams-in-prison', 'Dreams in Prison', 'Genesis 40:1–23',
  'Kahit nakakulong, tinulungan ni Jose ang tagapagdala ng inumin ng hari at ang panadero na maintindihan ang mga panaginip nila.', '',
  'Joseph explaining dreams to the cupbearer and the baker in a dim prison cell'),
 (44, 'pharaohs-dreams', 'Pharaoh’s Dreams', 'Genesis 41:14–32',
  'Ipinaliwanag ni Jose ang panaginip ni Faraon: pitong taon ng kasaganaan, at pitong taon ng taggutom.', '',
  'Joseph explaining Pharaoh’s dream of fat and thin cows and heads of grain before Pharaoh’s throne'),
 (45, 'ruler-of-egypt', 'Ruler of Egypt', 'Genesis 41:41–49',
  'Ginawa ni Faraon si Jose na tagapamahala ng buong Ehipto. Nag-ipon si Jose ng maraming butil para sa darating na taggutom.',
  'Itinaas siya pagkatapos ng paghihirap, gaya ni Jesus.',
  'Joseph in Egyptian robes overseeing huge grain storehouses by the Nile, pyramids in the distance'),
 (46, 'the-brothers-bow', 'The Brothers Bow', 'Genesis 42:6–8',
  'Dumating ang mga kapatid ni Jose para bumili ng pagkain at yumuko sila sa kanya. Hindi nila siya nakilala.', '',
  'Joseph’s brothers bowing before him without recognizing him'),
 (47, 'joseph-forgives', 'Joseph Forgives', 'Genesis 45:1–15',
  'Nagpakilala si Jose sa mga kapatid niya, umiyak at niyakap sila. Pinatawad niya sila.',
  'Pinapatawad din tayo ng Diyos dahil kay Jesus.',
  'Joseph weeping and hugging his youngest brother Benjamin while his amazed brothers cry'),
 (48, 'jacob-sees-joseph-again', 'Jacob Sees Joseph Again', 'Genesis 46:29–30',
  'Nagkita ulit sina Jacob at Jose pagkatapos ng maraming taon. Nagyakap sila nang matagal at umiyak sa tuwa.', '',
  'Old Jacob and Joseph’s tearful reunion beside chariots'),
 (49, 'god-meant-it-for-good', 'God Meant It for Good', 'Genesis 50:15–21',
  'Sinabi ni Jose sa mga kapatid niya: masama ang balak ninyo, pero ginawa itong mabuti ng Diyos.',
  'May mabuting plano ang Diyos sa lahat ng bagay (Roma 8:28).',
  'Joseph taking his kneeling brothers by the hands, their families gathered around in golden light'),
]

# English caption and gospel hint for each scene, by number (the Taglish ones are in GENESIS above)
GENESIS_EN = {
 1: ('In the beginning everything was dark. Then God said, “Let there be light,” and there was light.', 'Jesus is the Light of the world (John 8:12).'),
 2: ('God made the sky, the sea and the dry land. He made plants and trees grow, full of flowers and fruit.', ''),
 3: ('God put the sun in the sky for the day, and the moon and stars for the night. He made every light in the sky!', ''),
 4: ('God filled the sea with fish, dolphins and whales, and the sky with all kinds of birds.', ''),
 5: ('God made the animals, and then the first man and woman.', 'We are made in God’s image, so every person matters to Him.'),
 6: ('God brought the animals to Adam, and Adam gave each one its name.', ''),
 7: ('God placed Adam and Eve in the beautiful Garden of Eden. They were the first husband and wife, joined together by God.', ''),
 8: ('The serpent tricked Eve. She ate the fruit God had forbidden, and she gave some to Adam too.', ''),
 9: ('Adam and Eve hid when they heard God in the garden. But God still came looking for them, because He loved them.', 'God seeks the lost (Luke 19:10).'),
 10: ('God made clothes from animal skins for Adam and Eve. He also promised that a Savior would come.', 'This is the first promise of the Savior, Jesus.'),
 11: ('Adam and Eve had to leave Eden. An angel with a flaming sword guarded the way back.', 'Jesus opened the way back to God (John 14:6).'),
 12: ('Abel offered the best of his lambs in faith, and God accepted it. Cain’s offering was not accepted.', 'It points to Jesus, the Lamb of God (John 1:29).'),
 13: ('In anger, Cain attacked and killed his brother Abel. God asked him, “Where is your brother?”', ''),
 14: ('Enoch walked with God every day. One day God took him, and he was seen no more.', 'Heaven waits for those who walk with God.'),
 15: ('God told Noah to build a huge ark. Even when people laughed at him, Noah did everything God commanded.', ''),
 16: ('The animals went into the ark two by two. Then God Himself shut the door.', 'Jesus is the door to safety (John 10:9).'),
 17: ('The rain poured down and the whole world flooded. But Noah and his family were safe inside the ark.', 'We are safe in Jesus.'),
 18: ('Noah sent out a dove. It came back with an olive leaf. The flood was going down!', ''),
 19: ('Noah and his family worshiped God. God set a rainbow in the sky as the sign of His promise.', 'God keeps His promises.'),
 20: ('People built a tall tower to make a name for themselves. God mixed up their language so they could no longer understand each other.', 'At Pentecost, people heard the Good News in their own languages (Acts 2).'),
 21: ('God called Abram to leave his homeland. Abram obeyed, even though he did not know where he was going.', 'True faith obeys (Hebrews 11:8).'),
 22: ('To keep the peace, Abram let Lot choose where to live. Lot chose the green valley.', ''),
 23: ('Melchizedek, a king and priest, met Abram with bread and wine and blessed him.', 'Jesus is our High Priest (Hebrews 7).'),
 24: ('God told Abram to count the stars: that is how many his descendants would be. Abram believed God.', 'He was counted righteous because of his faith (Romans 4:3).'),
 25: ('Hagar was crying in the desert. The angel of the Lord came and comforted her. God sees us!', ''),
 26: ('Abraham served three visitors. They said Sarah would have a son, and Sarah laughed inside the tent.', ''),
 27: ('Abraham pleaded with God for the city of Sodom, so that the righteous people there would not be destroyed.', 'Jesus prays for us (Hebrews 7:25).'),
 28: ('The angels took Lot and his family by the hand and led them out of the city before it was destroyed.', 'God rescues the righteous (2 Peter 2:7–9).'),
 29: ('God kept His promise. Even in her old age, Sarah had a son: Isaac, whose name means “laughter.”', 'Isaac is the promised child.'),
 30: ('Hagar and Ishmael ran out of water in the desert. God showed Hagar a well.', ''),
 31: ('God tested Abraham’s faith. On the mountain, God provided a ram to offer in Isaac’s place.', 'Jesus is the Lamb who died in our place.'),
 32: ('Rebekah gave water to Abraham’s servant and to all his camels too. God chose her to be Isaac’s wife.', ''),
 33: ('Esau came home from hunting very hungry. He traded his rights as the firstborn son for a bowl of Jacob’s stew.', ''),
 34: ('Jacob pretended to be Esau, with goat skins on his arms, to get the blessing of his blind father Isaac.', ''),
 35: ('Jacob dreamed of a stairway reaching up to heaven, with angels going up and down. God promised to be with him.', 'Jesus is the way to heaven (John 1:51).'),
 36: ('Jacob rolled the heavy stone off the well so Rachel’s sheep could drink.', ''),
 37: ('Jacob wrestled all night and would not let go until he was blessed. God gave him a new name: Israel.', ''),
 38: ('Esau ran to meet Jacob. The two brothers hugged and cried.', 'God wants us to make peace with each other.'),
 39: ('Jacob gave Joseph a colorful coat. Joseph’s brothers became jealous.', ''),
 40: ('Joseph dreamed that sheaves of grain bowed down to him, and also the sun, the moon and eleven stars.', ''),
 41: ('Joseph’s brothers sold him to traders going to Egypt for twenty pieces of silver.', 'Jesus was also sold for silver.'),
 42: ('Joseph became a servant in Potiphar’s house. He was faithful, and God blessed everything he did.', ''),
 43: ('Even in prison, Joseph helped the king’s cupbearer and baker understand their dreams.', ''),
 44: ('Joseph explained Pharaoh’s dream: seven years of plenty, then seven years of famine.', ''),
 45: ('Pharaoh made Joseph ruler over all Egypt. Joseph stored up grain for the famine to come.', 'He was lifted up after suffering, like Jesus.'),
 46: ('Joseph’s brothers came to buy food and bowed down to him. They did not recognize him.', ''),
 47: ('Joseph told his brothers who he was, wept and hugged them. He forgave them.', 'God forgives us too, because of Jesus.'),
 48: ('Jacob and Joseph saw each other again after many years. They hugged for a long time and cried for joy.', ''),
 49: ('Joseph told his brothers: you meant it for evil, but God meant it for good.', 'God has a good plan in everything (Romans 8:28).'),
}
assert set(GENESIS_EN) == {s[0] for s in GENESIS}

BOOKS = [dict(slug='genesis', name='Genesis', scenes=GENESIS, en=GENESIS_EN,
              blurb=('From Creation to Joseph: 49 stories.', 'Mula sa paglikha hanggang kay Jose: 49 na kuwento.'))]


E = lambda s: html.escape(s, quote=True)
FAM = open('templates/index.html', encoding='utf-8').read()
FAM = FAM[FAM.index('<!-- dunong-family -->'):FAM.index('<!-- /dunong-family -->') + len('<!-- /dunong-family -->')]

CSS = """:root{color-scheme:light dark;--bg:light-dark(#ffffff,#15120b);--ink:light-dark(#2b2414,#f4eee0);--soft:light-dark(#6f6450,#bfb39a);--line:light-dark(#ece2c9,#3d3422);--card:light-dark(#fffcf4,#1f1a10);--mat:light-dark(#e3c786,#4a3b17);--acd:light-dark(#8a6516,#ecd59f)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Outfit,system-ui,sans-serif;overflow-x:clip}
a{color:var(--acd)}
.hero{background:var(--mat);padding:20px max(5vw,16px) clamp(36px,5vw,64px)}
.hero .nav{display:flex;justify-content:space-between;gap:12px;font-size:15px;margin-bottom:clamp(20px,4vw,40px)}
.hero .nav a{color:#2b2414;font-weight:600;text-decoration:none}.hero .nav a.made{font-weight:400;font-size:13px;opacity:.75}
.hero small{font-weight:600;font-size:15px;color:#2b2414;opacity:.8}
.hin{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(20px,4vw,48px);align-items:center;max-width:1240px}
@media(max-width:760px){.hin{grid-template-columns:1fr}}
.hin img{width:100%;height:auto;border-radius:18px;box-shadow:0 18px 40px -20px rgba(58,46,18,.6);display:block}
h1{font-size:clamp(32px,5.2vw,52px);line-height:1.06;margin:6px 0 12px;font-weight:700;color:#2b2414;text-wrap:balance}
.hero p{margin:0 0 10px;max-width:38em;color:#2b2414;font-size:18px}
@media(prefers-color-scheme:dark){.hero .nav a,.hero small,.hero h1,.hero p{color:#f4eee0}}
.btn{display:inline-flex;align-items:center;gap:8px;min-height:46px;padding:0 20px;border-radius:999px;background:#2b2414;color:#fbf3dc;font-weight:600;text-decoration:none}
.btn.lt{background:transparent;color:var(--acd);border:2px solid var(--acd);min-height:40px;padding:0 16px;font-size:15px}
.acts{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;margin-top:16px}
.acts .note{font-size:14px;color:#2b2414;opacity:.8}
@media(prefers-color-scheme:dark){.acts .note{color:#f4eee0}}
main{padding:clamp(28px,4vw,48px) max(5vw,16px) 56px}
.wrap{max-width:1240px;margin:0 auto}
h2{font-size:clamp(24px,3vw,30px);line-height:1.15;margin:44px 0 12px;text-wrap:balance}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:22px}
.sc{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;scroll-margin-top:16px}
.sc>a{display:block;background:var(--line)}
.sc img{width:100%;height:auto;aspect-ratio:1376/768;object-fit:cover;display:block}
.sc .tx{padding:16px 18px 18px;display:flex;flex-direction:column;flex:1}
.sc h3{margin:0;font-size:20px;line-height:1.25}
.sc .rf{font-size:14px;font-weight:600;color:var(--acd);margin:2px 0 8px}
.sc p{margin:0 0 8px}
.sc .gh{font-size:15px;color:var(--soft);border-left:3px solid var(--mat);padding-left:10px}
.sc .acts{margin-top:auto;padding-top:8px}
.soon{columns:2 260px;gap:28px;padding-left:1.4em;color:var(--soft)}
.soon li{margin:3px 0;break-inside:avoid}
.ex{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:16px 20px;max-width:760px}
.ex ul{margin:6px 0;padding-left:1.3em}
.books{display:grid;align-items:start;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:22px}
.bk{display:block;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 14px 30px -18px rgba(58,46,18,.45)}
.bk img{width:100%;height:auto;display:block}.bk div{padding:16px 18px}.bk h3{margin:0 0 4px;font-size:22px}.bk p{margin:0;color:var(--soft)}.bk span{display:inline-block;margin-top:10px;font-weight:600;color:var(--acd)}
.bk.ns{box-shadow:none;border-style:dashed;background:transparent}
.note{color:var(--soft);font-size:15px}
footer.lfoot a{color:var(--acd)}
html:not(.tl) .tl,html.tl .en{display:none!important}
.lsw{display:inline-flex;border:1px solid rgba(43,36,20,.35);border-radius:999px;overflow:hidden;margin:4px 0 14px}.lsw button{font:inherit;font-size:15px;border:0;background:transparent;color:#2b2414;min-height:40px;padding:4px 16px;cursor:pointer}.lsw button[aria-pressed=true]{background:#2b2414;color:#fbf3dc}html:not(.js) .lsw{display:none}
@media(prefers-color-scheme:dark){.lsw{border-color:rgba(244,238,224,.4)}.lsw button{color:#f4eee0}.lsw button[aria-pressed=true]{background:#f4eee0;color:#2b2414}}
@media print{.hero .nav,.acts,.dfam,.lfoot{display:none!important}}"""

HEAD = """<!DOCTYPE html>
<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->
<!-- Built by tools/illustrations.py: edit the scenes there, not this file. -->
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#e3c786">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Dunong Agapay">
<meta property="og:title" content="{ogt}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&display=swap" rel="stylesheet">
<style>{css}</style>
<script>(function(){{var L='en';try{{L=localStorage.getItem('agapay-lang')||localStorage.getItem('register-lang')||('tl')}}catch(e){{}}if(L==='tl')document.documentElement.classList.add('tl');document.documentElement.classList.add('js')}})();</script>
<!--lan--><!--/lan-->
</head>
<body>
"""
TAIL = '\n<!--lfoot--><!--/lfoot-->\n' + FAM + '\n</body>\n</html>\n'
# Tagalog titles, by scene number
TITLE_TL = {1: 'Magkaroon ng Liwanag', 2: 'Langit, Dagat at Lupa', 3: 'Araw, Buwan at mga Bituin', 4: 'Mga Isda at Ibon', 5: 'Mga Hayop at Tao', 6: 'Pinangalanan ni Adan ang mga Hayop', 7: 'Ang Eden at ang Unang Kasal', 8: 'Ang Tukso', 9: 'Nagtago sa Diyos', 10: 'Ang Pangako at Pantakip ng Diyos', 11: 'Paglabas sa Eden', 12: 'Ang mga Handog nina Cain at Abel', 13: '“Nasaan ang Kapatid Mo?”', 14: 'Lumakad si Enoc Kasama ng Diyos', 15: 'Ginawa ni Noe ang Arka', 16: 'Pumasok sa Arka ang mga Hayop', 17: 'Ligtas sa Baha', 18: 'Bumalik ang Kalapati', 19: 'Ang Pangako ng Bahaghari', 20: 'Ang Tore ng Babel', 21: 'Ang Pagtawag kay Abram', 22: 'Naghiwalay sina Abram at Lot', 23: 'Ang Pagpapala ni Melquisedec', 24: 'Bilangin ang mga Bituin', 25: 'Ang Diyos na Nakakakita', 26: 'Tatlong Bisita', 27: 'Ipinanalangin ni Abraham ang Sodoma', 28: 'Iniligtas si Lot', 29: 'Ipinanganak si Isaac', 30: 'Iniligtas sina Hagar at Ismael', 31: 'Ang Diyos ang Maglalaan ng Kordero', 32: 'Si Rebeca sa Balon', 33: 'Ipinagbili ni Esau ang Kanyang Pagkapanganay', 34: 'Nilinlang ni Jacob si Isaac', 35: 'Ang Hagdan ni Jacob', 36: 'Nakilala ni Jacob si Raquel', 37: 'Nakipagbuno si Jacob sa Diyos', 38: 'Nagkasundo sina Jacob at Esau', 39: 'Ang Makulay na Damit ni Jose', 40: 'Ang mga Panaginip ni Jose', 41: 'Ipinagbili si Jose', 42: 'Tapat sa Bahay ni Potifar', 43: 'Mga Panaginip sa Bilangguan', 44: 'Ang mga Panaginip ng Faraon', 45: 'Tagapamahala ng Ehipto', 46: 'Yumukod ang Magkakapatid', 47: 'Nagpatawad si Jose', 48: 'Muling Nakita ni Jacob si Jose', 49: 'Ginawa Itong Mabuti ng Diyos'}

LICENSE_URL = B + '/bible-illustrations/#use'
DL_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0l-5-5m5 5l5-5M4 19h16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'



def T(en, tl, tag='span'):
    """English and Tagalog side by side; the page shows one of them."""
    return f'<{tag} class="en">{en}</{tag}><{tag} class="tl" lang="fil">{tl}</{tag}>'


LSW = ('<div class="lsw" role="group" aria-label="Language"><button type="button" data-l="tl" aria-pressed="true">Tagalog</button>'
       '<button type="button" data-l="en" aria-pressed="false">English</button></div>')
LSW_JS = ("<script>(function(){var h=document.documentElement;function set(l){h.classList.toggle('tl',l==='tl');"
          "document.querySelectorAll('.lsw button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});"
          "try{localStorage.setItem('register-lang',l);localStorage.setItem('agapay-lang',l)}catch(e){}}document.querySelectorAll('.lsw button').forEach(function(b){"
          "b.onclick=function(){set(b.dataset.l)}});set(h.classList.contains('tl')?'tl':'en')})();</script>")
COVER_ALT = 'Bible illustration cover: a family in an ancient village looking up at light from heaven'


def fname(book, s): return f"{book}-{s[0]:02d}-{s[1]}"


def thumb(src, dst, w):
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    im = Image.open(src).convert('RGB')
    im.thumbnail((w, w * 2))
    im.save(dst, 'WEBP', quality=80, method=6)


def book_page(bk):
    slug = bk['slug']; d = f'bible-illustrations/{slug}'; img = f'{d}/img'; en = bk['en']
    have, soon = [], []
    for s in bk['scenes']:
        (have if os.path.exists(f'{img}/{fname(slug, s)}.jpg') else soon).append(s)
    for s in have:
        thumb(f'{img}/{fname(slug, s)}.jpg', f'{img}/{fname(slug, s)}.webp', 720)
    cover = f'{img}/{slug}-00-cover.jpg'
    if os.path.exists(cover):
        thumb(cover, f'{img}/{slug}-00-cover.webp', 1000)
    zname = f'{slug}-bible-illustrations-dunong.zip'
    with zipfile.ZipFile(f'{d}/{zname}', 'w', zipfile.ZIP_STORED) as z:
        for f in ([cover] if os.path.exists(cover) else []) + [f'{img}/{fname(slug, s)}.jpg' for s in have]:
            z.write(f, os.path.basename(f))
    zmb = os.path.getsize(f'{d}/{zname}') / 1e6

    url = f'{B}/{d}/'
    n, total = len(have), len(bk['scenes'])
    title = f'Free Bible Illustrations for Kids: {bk["name"]}'
    desc = (f'Free {bk["name"]} Bible illustrations for Sunday School, VBS and Bible class: {n} colorful cartoon pictures, '
            'each with its Bible verse and a short story in English and Tagalog. Download, print or show on TV. No sign-up.')
    imgs = [{"@type": "ImageObject", "contentUrl": f'{B}/{img}/{fname(slug, s)}.jpg', "thumbnailUrl": f'{B}/{img}/{fname(slug, s)}.webp',
             "name": f'{s[2]} ({s[3]})', "caption": en[s[0]][0], "description": s[6], "license": LICENSE_URL,
             "acquireLicensePage": LICENSE_URL, "creditText": "Dunong Agapay", "creator": {"@type": "Organization", "name": "Dunong"},
             "copyrightNotice": "Dunong Agapay. Free to use, not for sale."} for s in have]
    ld = json.dumps([
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": f'Free Bible Illustrations for Kids: {bk["name"]}',
         "description": desc, "url": url, "inLanguage": ["en", "fil"], "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"},
         "mainEntity": {"@type": "ImageGallery", "name": f'{bk["name"]} Bible illustrations', "image": imgs}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Dunong Agapay", "item": B + '/'},
            {"@type": "ListItem", "position": 2, "name": "Free Bible Illustrations for Kids", "item": B + '/bible-illustrations/'},
            {"@type": "ListItem", "position": 3, "name": bk['name'], "item": url}]}], ensure_ascii=False)
    o = HEAD.format(title=E(title), desc=E(desc), url=url, ogt=E(f'Free Bible Illustrations for Kids: {bk["name"]}'),
                    img=f'{B}/{cover}', ld=ld.replace('</', '<\\/'), css=CSS)
    o += f'''<header class="hero">
 <div class="nav"><a href="/bible-illustrations/">‹ Free Bible Illustrations</a><a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></div>
 <div class="hin"><div>
 <small>Dunong Agapay · Free Bible Illustrations for Kids</small>
 <h1>{E(bk["name"])} Bible illustrations for Sunday School</h1>
 {LSW}
 {T(f"Colorful pictures of the stories in {E(bk['name'])}, each with its Bible verse and a short story to read to the children. Download them free for Sunday School, VBS, Bible class or family devotions.",
    f"Mga makukulay na larawan ng mga kuwento sa {E(bk['name'])}, may Bible verse at maikling kuwento sa ilalim ng bawat isa. I-download nang libre at gamitin sa Sunday School, VBS, Bible class o family devotion.", 'p')}
 <div class="acts"><a class="btn" href="{zname}" download>{DL_ICON} {T(f"Download all ({n} pictures, ZIP)", f"I-download lahat ({n} larawan, ZIP)")}</a><span class="note">{zmb:.0f} MB · {T("No sign-up", "Walang sign-up")}</span></div>
 </div><img src="img/{slug}-00-cover.webp" width="1000" height="558" alt="{COVER_ALT}"></div>
</header>
<main><div class="wrap">
<h2 id="pictures">{T(f"{n} of {total} pictures", f"{n} sa {total} na larawan")}</h2>
<div class="gal">
'''
    for i, s in enumerate(have):
        f = fname(slug, s)
        lazy = '' if i < 2 else ' loading="lazy"'
        ce, he = en[s[0]]
        gh = f'<p class="gh">{T(E(he), E(s[5]))}</p>' if he else ''
        o += (f'<article class="sc" id="{s[0]}-{s[1]}"><a href="img/{f}.jpg" target="_blank" rel="noopener">'
              f'<img src="img/{f}.webp" width="720" height="402"{lazy} alt="{E(s[6])}"></a>'
              f'<div class="tx"><h3>{s[0]}. {T(E(s[2]), E(TITLE_TL.get(s[0], s[2])))}</h3><p class="rf">{E(s[3])}</p><p>{T(E(ce), E(s[4]))}</p>{gh}'
              f'<div class="acts"><a class="btn lt" href="img/{f}.jpg" download>{DL_ICON} {T("Download", "I-download")}</a></div></div></article>\n')
    o += '</div>\n'
    if soon:
        o += (f'<h2 id="coming">{T("Coming soon", "Paparating pa")}</h2><p class="note">{T("We are adding these one by one. Check back soon.", "Idinadagdag namin ang mga ito isa-isa. Balikan ang page na ito.")}</p><ol class="soon">'
              + ''.join(f'<li value="{s[0]}">{T(E(s[2]), E(TITLE_TL.get(s[0], s[2])))} <span>({E(s[3])})</span></li>' for s in soon) + '</ol>\n')
    o += f'''<h2>{T("How to use them in Sunday School", "Paano gamitin sa Sunday School")}</h2>
<div class="ex"><ul class="en">
<li><b>On a TV or projector:</b> open the picture on a phone or laptop and show it while you tell the Bible story.</li>
<li><b>Print it:</b> the pictures stay sharp on A4 or short bond. Glue them on cardboard to use as flash cards.</li>
<li><b>In worksheets or slides:</b> add them to activity sheets, lesson slides or memory verse cards.</li>
<li><b>Ask the children first:</b> “What do you see?” before reading the story, so they listen closely.</li>
</ul><ul class="tl" lang="fil">
<li><b>Sa TV o projector:</b> buksan ang larawan sa phone o laptop at ipakita habang ikinukuwento ang Bible story.</li>
<li><b>I-print:</b> malinaw ang larawan kahit sa A4 o short bond. Puwedeng idikit sa cartolina bilang flash card.</li>
<li><b>Sa worksheet o slides:</b> ilagay sa activity sheet, lesson slides o memory verse card.</li>
<li><b>Itanong muna sa mga bata:</b> “Ano ang nakikita ninyo?” bago basahin ang kuwento, para makinig sila nang mabuti.</li>
</ul></div>
<p class="note">{T('Need certificates or name IDs for Sunday School or VBS? Use the free <a href="/certificate/sunday-school-certificate/">Certificate Maker</a> and <a href="/id/">ID Maker</a>.',
 'Kailangan ng certificate o ID para sa Sunday School o VBS? Gamitin ang libreng <a href="/certificate/sunday-school-certificate/">Certificate Maker</a> at <a href="/id/">ID Maker</a>.')}</p>
<p><a href="/bible-illustrations/#use">{T("Can I use these? Read the terms of use ›", "Puwede bang gamitin? Basahin ang paalala sa paggamit ›")}</a></p>
</div></main>
{LSW_JS}'''
    o += TAIL
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(o)
    return dict(slug=slug, name=bk['name'], blurb=bk['blurb'], n=n, total=total)


def hub(info):
    url = B + '/bible-illustrations/'
    title = 'Free Bible Illustrations for Kids | Sunday School Pictures'
    desc = ('Free Bible illustrations for Sunday School, VBS and Bible class: colorful cartoon pictures of Bible stories, '
            'each with its Bible verse and a short story in English and Tagalog. Download, print or show on TV. No sign-up.')
    ld = json.dumps([{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Free Bible Illustrations for Kids", "description": desc,
                      "url": url, "inLanguage": ["en", "fil"], "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}},
                     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                         {"@type": "Question", "name": "Are the Bible illustrations really free?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. No payment, no sign-up and no watermark."}},
                         {"@type": "Question", "name": "Can I print them or use them in slides and worksheets?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. You can use them in Sunday School, VBS, Bible class, church, school and at home. Just do not sell the pictures."}}]}],
                    ensure_ascii=False)
    first = info[0]
    o = HEAD.format(title=E(title), desc=E(desc), url=url, ogt='Free Bible Illustrations for Kids', img=f'{B}/bible-illustrations/{first["slug"]}/img/{first["slug"]}-00-cover.jpg',
                    ld=ld.replace('</', '<\\/'), css=CSS)
    o += f'''<header class="hero">
 <div class="nav"><a href="/">‹ Dunong Agapay</a><a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></div>
 <div class="hin"><div>
 <small>Dunong Agapay</small>
 <h1>Free Bible Illustrations for Kids</h1>
 {LSW}
 {T("Colorful pictures of Bible stories for Sunday School teachers, VBS workers and parents. Each picture comes with its Bible verse and a short story. Download them free, with no sign-up.",
    "Makukulay na larawan ng mga Bible story para sa Sunday School teachers, VBS workers at magulang. Bawat larawan ay may Bible verse at maikling kuwento. I-download nang libre, walang sign-up.", 'p')}
 <div class="acts"><a class="btn" href="/bible-illustrations/{first["slug"]}/">{T(f"See {E(first['name'])} ›", f"Tingnan ang {E(first['name'])} ›")}</a></div>
 </div><img src="/bible-illustrations/{first["slug"]}/img/{first["slug"]}-00-cover.webp" width="1000" height="558" alt="{COVER_ALT}"></div>
</header>
<main><div class="wrap">
<h2>{T("Books of the Bible", "Mga aklat ng Biblia")}</h2>
<div class="books">
'''
    for b in info:
        o += (f'<a class="bk" href="/bible-illustrations/{b["slug"]}/"><img src="/bible-illustrations/{b["slug"]}/img/{b["slug"]}-00-cover.webp" width="1000" height="558" loading="lazy" alt="">'
              f'<div><h3>{E(b["name"])}</h3><p>{T(E(b["blurb"][0]) + f" {b["n"]} ready to download.", E(b["blurb"][1]) + f" {b["n"]} na ang puwedeng i-download.")}</p>'
              f'<span>{T("See the pictures ›", "Tingnan ang mga larawan ›")}</span></div></a>\n')
    o += f'''<div class="bk ns"><div><h3>{T("Exodus and more", "Exodus at iba pa")}</h3><p>{T("More books of the Bible are coming.", "Susunod ang iba pang aklat ng Biblia.")}</p></div></div>
</div>
<h2 id="use">{T("Terms of use", "Paalala sa paggamit")}</h2>
<div class="ex"><ul class="en">
<li><b>Free:</b> no payment, no sign-up and no watermark.</li>
<li><b>You may:</b> print them, put them in slides, worksheets, lesson guides and your church’s social media, and use them in Sunday School, VBS, Bible class, school or at home.</li>
<li><b>Please do not:</b> sell the pictures, or print them and sell them as a product.</li>
<li><b>Posting online?</b> We’d be grateful if you add “Picture from Dunong Agapay (agapay.dunong.org)”.</li>
</ul><ul class="tl" lang="fil">
<li><b>Libre:</b> walang bayad, walang sign-up at walang watermark.</li>
<li><b>Puwede:</b> i-print, ilagay sa slides, worksheets, lesson guides at social media ng church, at gamitin sa Sunday School, VBS, Bible class, school o bahay.</li>
<li><b>Huwag:</b> ibenta ang mga larawan, o i-print at ibenta bilang produkto.</li>
<li><b>Kung ipo-post online:</b> salamat kung ilalagay ninyo ang “Larawan mula sa Dunong Agapay (agapay.dunong.org)”.</li>
</ul></div>
<p class="note">{T("The pictures were made with the help of AI image tools, and each one was checked against the Bible story.",
 "Ginawa ang mga larawan sa tulong ng AI image tools, at sinuri ang bawat isa para tumugma sa kuwento sa Biblia.")}</p>
</div></main>
{LSW_JS}'''
    o += TAIL
    open('bible-illustrations/index.html', 'w', encoding='utf-8').write(o)


info = [book_page(b) for b in BOOKS]
hub(info)
print('illustrations:', ', '.join(f"{b['name']} {b['n']}/{b['total']}" for b in info))

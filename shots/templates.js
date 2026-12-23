/* Shot List Maker · starter templates (Taglish). Made by Dunong (https://dunong.org).
   Data only: no page code here, so the Phase 3 guide pages can be built from this same file
   (Node: require('./shots/templates.js')).
   A shot is s(title, tip, format, priority, tags):
     format   p = photo, h = video (pahalang), v = video (patayo)
     priority 1 = must-have, 0 = nice-to-have
     tags     fb, recap, reels, tarp, slide, web, report
   Wording rule: when an English word is plural, no "mga" before it ("speakers", not "mga speakers"). */
(function (root) {
  'use strict';
  const FORMATS = { p: { icon: '📷', name: 'Photo' }, h: { icon: '🎥', name: 'Video (pahalang)' }, v: { icon: '📱', name: 'Video (patayo)' } };
  const TAGS = { fb: 'Facebook post', recap: 'Recap video', reels: 'Reels o TikTok', tarp: 'Tarpaulin o poster', slide: 'Slideshow', web: 'Website', report: 'Report' };
  const s = (title, tip, format, must, tags) => ({ title, tip, format, priority: must ? 'must' : 'nice', tags: tags.split(' ') });

  const PRE = 'Bago magsimula', PROG = 'Program', POST = 'Pagkatapos';

  /* Base shots: nasa bawat template */
  const B = {
    venue: s('Labas ng venue at signage, bago dumating ang mga tao', 'Dumating nang 30 minuto na mas maaga habang wala pang nakaharang sa pinto.', 'p', 0, 'fb web report'),
    stage: s('Stage at decorations', 'Tumayo sa gitna ng aisle para pantay ang kaliwa at kanan.', 'p', 1, 'fb tarp slide'),
    details: s('Details: printed program, giveaways at food table', 'Lumapit hanggang mapuno ang frame, at gamitin ang ilaw mula sa bintana.', 'p', 0, 'fb recap slide'),
    crew: s('Volunteers na nagtatrabaho sa likod ng event', 'Kunan sila habang abala: sound booth, kusina, ushers. Huwag nang pa-posing-in.', 'p', 0, 'fb recap report'),
    clip1: s('Vertical clip 1: dumarating ang mga tao', '10 hanggang 15 segundo. Tumayo sa may pinto at hayaang dumaan ang mga tao sa frame.', 'v', 1, 'reels recap'),
    wide: s('Wide shot ng buong crowd mula sa likod', 'Itaas ang phone o tumuntong sa matibay na upuan para makita hanggang harap.', 'p', 1, 'fb tarp web report'),
    speaker: s('Close shot ng bawat speaker o leader', 'Lumapit sa halip na mag-zoom. Hintaying nakatingin siya sa mga tao.', 'p', 1, 'fb tarp report'),
    candid: s('Candid reactions: tumatawa, nananalangin, kumakanta', 'Pumuwesto sa gilid ng harap at humarap sa mga tao, hindi sa stage.', 'p', 1, 'fb recap slide web'),
    clip2: s('Vertical clip 2: pinakamasayang bahagi ng program', '10 hanggang 15 segundo. Hawakan ang phone sa dalawang kamay at huwag igalaw.', 'v', 1, 'reels recap'),
    group: s('Group photo ng lahat sa dulo', 'Ipa-announce ito bago ang closing prayer para walang umuwi agad. Kumuha ng tatlo o higit pa.', 'p', 1, 'fb tarp web report'),
    clip3: s('Vertical clip 3: batian at kuwentuhan pagkatapos', '10 hanggang 15 segundo. Lumakad nang dahan-dahan sa gitna ng nagkukuwentuhan.', 'v', 1, 'reels recap')
  };

  const T = [
    { id: 'sunday', icon: '⛪', name: 'Sunday service', ex: 'Sunday Service', list: [
      [PRE, [B.venue, B.stage, B.details,
        s('Greeters sa pinto', 'Kunan ang mismong pagkamay o pagngiti sa dumarating, hindi ang nakapila lang.', 'p', 1, 'fb web'),
        s('Worship team na nananalangin bago magsimula', 'Isang tahimik na kuha mula sa malayo. Patayin ang flash.', 'p', 0, 'fb slide'),
        B.crew, B.clip1]],
      ['Worship', [
        s('Worship team habang kumakanta', 'Hintayin ang chorus, kung kailan pinakabuhay ang mukha nila.', 'p', 1, 'fb tarp slide web'),
        s('Close-up ng kamay sa gitara, keyboard o drums', 'Itutok ang focus sa kamay. Magandang pang-cut ito sa recap video.', 'h', 0, 'recap reels'),
        s('Congregation na nakatayo at umaawit', 'Kunan mula sa gilid ng stage para makita ang mga mukha.', 'p', 1, 'fb slide web'),
        B.wide]],
      ['Mensahe at offering', [
        s('Preacher na may bukas na Bible', 'Kunan kapag binabasa niya ang verse o nakataas ang kamay.', 'p', 1, 'fb tarp web'),
        B.speaker,
        s('30 segundong video ng preaching', 'Lumapit sa speaker ng sound system para malinaw ang boses.', 'h', 0, 'recap reels fb'),
        s('Mga taong nakikinig at nagsusulat ng notes', 'Pumili ng dalawa o tatlong tao lang at i-blur ang likod.', 'p', 0, 'fb slide'),
        s('Offering', 'Kunan ang basket o ang usher, at iwasang makita kung magkano ang ibinibigay.', 'p', 1, 'report slide'),
        B.candid, B.clip2]],
      ["Children's class", [
        s("Children's class habang nag-aaral", 'Kunan mula sa likod ng mga bata kung wala pang permiso ang mga magulang.', 'p', 1, 'fb report web'),
        s('Teacher na nagkukuwento o nagtuturo', 'Umupo sa sahig para kapantay ng mga bata ang phone.', 'p', 0, 'fb report')]],
      [POST, [
        s('Mga nagdarasal nang magkakasama', 'Kumuha mula sa malayo at magpaalam muna bago i-post.', 'p', 0, 'slide'),
        s('First-time visitors kasama ang pastor', 'Itanong muna kung OK sa kanila na makunan at ma-post.', 'p', 0, 'fb report'),
        B.group, B.clip3]]] },

    { id: 'wedding', icon: '💍', name: 'Wedding', ex: 'Kasal nina Ana at Ben', list: [
      ['Paghahanda', [B.venue, B.stage, B.details,
        s('Singsing, bouquet at invitation', 'Ilagay sa puting tela malapit sa bintana. Patayin ang flash.', 'p', 0, 'fb slide recap'),
        s('Wedding gown na nakasabit', 'Alisin muna ang kalat sa likod ng gown.', 'p', 0, 'slide recap'),
        s('Bride habang inaayusan', 'Kunan sa salamin para makita ang mukha at ang nag-aayos.', 'p', 0, 'slide recap'),
        s('Groom kasama ang groomsmen', 'Isang pormal na kuha, isang tumatawa.', 'p', 0, 'slide fb'),
        B.crew, B.clip1]],
      ['Processional', [
        s('Groom at ang mga magulang niya', 'Pumuwesto sa dulo ng aisle, sa gilid, para hindi makaharang.', 'p', 1, 'slide recap'),
        s('Principal sponsors, bawat pares', 'I-focus na ang phone sa isang puwesto at hintayin silang dumating doon.', 'p', 1, 'slide'),
        s('Bridesmaids at groomsmen', 'Isang kuha sa bawat pares, buong katawan.', 'p', 1, 'slide'),
        s('Bearers at flower girls', 'Lumuhod para kapantay mo ang mga bata.', 'p', 1, 'slide fb'),
        s('Pagpasok ng bride', 'Mag-video ang isa habang nagpo-photo ang isa. Hindi na ito mauulit.', 'h', 1, 'recap reels slide'),
        s('Reaksiyon ng groom pagkakita sa bride', 'May isang nakatutok lang sa groom, hindi sa bride.', 'p', 1, 'fb slide recap')]],
      ['Seremonya', [
        B.wide,
        s('Vows ng bride at ng groom', 'I-video nang buo. Lumapit nang kaunti para marinig ang boses.', 'h', 1, 'recap slide'),
        s('Pagsusuot ng singsing', 'Close-up ng mga kamay, at isa pang kuha na kita ang mga mukha.', 'p', 1, 'fb slide recap'),
        s('Paglalagay ng belo (veil)', 'Pumuwesto sa gilid para kita ang sponsors at ang couple.', 'p', 1, 'slide'),
        s('Paglalagay ng cord', 'Hintaying maayos na ang cord sa balikat ng dalawa bago kunan.', 'p', 1, 'slide'),
        s('Pagsisindi ng kandila', 'Patayin ang flash para lumabas ang liwanag ng apoy.', 'p', 1, 'slide recap'),
        B.speaker,
        s('Pagpirma ng marriage contract', 'Kunan ang couple, ang pastor at ang sponsors. Huwag isama ang nakasulat sa papel.', 'p', 1, 'slide report'),
        s('First kiss', 'Tumayo sa gitna ng aisle at gumamit ng burst: diinan nang matagal ang shutter.', 'p', 1, 'fb slide recap'),
        B.candid,
        s('Paglabas ng bagong kasal', 'Mauna sa pinto at kunan sila habang palapit sa iyo.', 'p', 1, 'fb slide recap'), B.clip2]],
      ['Group photos', [
        s('Couple kasama ang pamilya ng bride', 'Gumamit ng listahan ng pangalan para mabilis ang pagtawag.', 'p', 1, 'slide'),
        s('Couple kasama ang pamilya ng groom', 'Bilangin nang malakas hanggang tatlo para sabay-sabay ang tingin.', 'p', 1, 'slide'),
        s('Couple kasama ang principal sponsors', 'Couple sa gitna, sponsors sa magkabilang gilid.', 'p', 1, 'slide'),
        s('Couple kasama ang buong entourage', 'Isang pormal, isang masaya.', 'p', 1, 'fb slide'),
        s('Couple na silang dalawa lang', 'Dalhin sila sa may lilim o malapit sa bintana kahit limang minuto lang.', 'p', 1, 'fb tarp slide'), B.group]],
      ['Reception', [
        s('Pagpasok ng couple sa reception', 'Alamin sa emcee kung saang pinto sila papasok.', 'h', 0, 'recap reels'),
        s('Cake at toast', 'Kunan ang kamay sa kutsilyo, tapos ang tawanan nila.', 'p', 0, 'slide recap'),
        s('Messages ng mga magulang at kaibigan', 'I-video kahit isang minuto bawat isa.', 'h', 0, 'recap'), B.clip3]]] },

    { id: 'baptism', icon: '💧', name: 'Baptism', ex: 'Water Baptism', list: [
      [PRE, [B.venue, B.stage, B.details,
        s('Tubig o baptistry bago magsimula', 'Kunan habang payapa pa ang tubig.', 'p', 0, 'fb tarp slide'),
        s('Portrait ng bawat candidate bago ang baptism', 'Iisang puwesto at iisang background para sa lahat.', 'p', 1, 'slide fb report'),
        s('Candidates bilang isang grupo', 'Kunan habang tuyo pa at kumpleto ang lahat.', 'p', 1, 'fb tarp report'),
        B.crew, B.clip1]],
      ['Testimony at panalangin', [
        B.speaker,
        s('Testimony ng candidate', 'I-video nang buo at lumapit para malinaw ang boses.', 'h', 0, 'recap reels fb'),
        s('Panalangin ng pastor para sa candidates', 'Pumuwesto sa gilid para kita ang pastor at ang candidates.', 'p', 1, 'fb slide web'), B.wide]],
      ['Sa tubig', [
        s('Bawat candidate habang nasa tubig kasama ang pastor', 'Ilista ang pagkakasunod ng mga pangalan para tugma sa photos.', 'p', 1, 'slide report'),
        s('Bawat candidate habang umaahon', 'Gumamit ng burst: diinan ang shutter bago pa siya umahon.', 'p', 1, 'fb slide tarp'),
        s('Video ng paglubog at pag-ahon', 'Simulan bago magsalita ang pastor at huwag ihinto hanggang palakpakan.', 'h', 1, 'recap reels'),
        B.candid,
        s('Yakap at tuwalya pagkaahon', 'May isang nakabantay sa gilid kung saan sila umaahon.', 'p', 0, 'fb recap slide'), B.clip2]],
      [POST, [
        s('Bawat candidate kasama ang pamilya', 'Kunan agad bago sila magpalit ng damit o umuwi.', 'p', 1, 'slide fb'),
        s('Pag-abot ng baptismal certificate', 'Ipaharap ang certificate sa camera at iwasan ang silaw.', 'p', 0, 'report slide'),
        s('Candidates kasama ang pastor pagkatapos', 'Magandang ipares sa group photo nila bago ang baptism.', 'p', 0, 'fb report'), B.group, B.clip3]]] },

    { id: 'dedication', icon: '👶', name: 'Child dedication', ex: 'Child Dedication ni Baby Joy', kids: 1, list: [
      [PRE, [B.venue, B.stage, B.details,
        s('Pamilya bago magsimula', 'Unahin ito habang gising at hindi pa umiiyak ang bata.', 'p', 0, 'slide'),
        s('Close-up ng bata: mukha, kamay at paa', 'Patayin ang flash at gamitin ang ilaw mula sa bintana.', 'p', 0, 'slide'), B.crew, B.clip1]],
      ['Dedication', [
        s('Mga magulang na karga ang bata sa harap', 'Kunan ang tatlong mukha nang sabay, mula sa bahagyang gilid.', 'p', 1, 'fb slide'),
        B.speaker,
        s('Panalangin ng pastor para sa bata', 'Kunan ang kamay ng pastor at ang mukha ng bata sa iisang frame.', 'p', 1, 'fb slide web'),
        s('Pangako ng mga magulang', 'I-video nang buo para may alaala ang pamilya.', 'h', 0, 'recap slide'),
        s('Mga ninong at ninang kasama ang bata', 'Bata sa gitna. Tawagin sila bago sila bumalik sa upuan.', 'p', 1, 'slide'),
        s('Pag-abot ng certificate', 'Ipaharap ang certificate sa camera bago pindutin ang shutter.', 'p', 1, 'slide report'),
        B.wide, B.candid, B.clip2]],
      [POST, [
        s('Buong pamilya kasama ang pastor', 'Lolo at lola sa tabi ng mga magulang para buo ang mga henerasyon.', 'p', 1, 'slide fb'),
        s('Lolo at lola na karga ang bata', 'Hayaan silang tumingin sa bata, hindi sa camera.', 'p', 0, 'slide'), B.group, B.clip3]]] },

    { id: 'anniversary', icon: '🎉', name: 'Church anniversary', ex: '25th Church Anniversary', list: [
      [PRE, [B.venue, B.stage, B.details,
        s('Anniversary banner o theme sa stage', 'Kunan nang tuwid at walang nakaharang para magamit sa poster.', 'p', 1, 'fb tarp web'),
        s('Lumang photos ng church o history display', 'Iwasan ang silaw sa salamin: tumayo nang bahagyang nakagilid.', 'p', 0, 'slide recap'),
        s('Registration at pagdating ng guests', 'Kunan ang batian ng matagal nang hindi nagkita.', 'p', 0, 'fb recap'), B.crew, B.clip1]],
      [PROG, [
        s('Worship at pagbubukas ng program', 'Isang wide at isang malapitan sa unang kanta.', 'p', 0, 'fb slide'),
        B.wide, B.speaker,
        s('Founding members', 'Kunan silang magkakasama at ilista ang pangalan nila sa note.', 'p', 1, 'fb tarp report web'),
        s('Awards at recognitions', 'Kunan sa mismong abutan. Dapat kita ang plaque at ang dalawang mukha.', 'p', 1, 'fb report slide'),
        s('Special numbers', 'Isang photo ng buong grupo at 15 segundong video bawat number.', 'h', 1, 'recap reels'),
        s('Testimony o kuwento ng history ng church', 'I-video ang pinakamagandang isang minuto.', 'h', 0, 'recap web'),
        B.candid,
        s('Cake o thanksgiving moment', 'Pumuwesto sa harap ng cake bago pa tawagin ang pastor at leaders.', 'p', 1, 'fb slide recap'), B.clip2]],
      [POST, [
        s('Buong church sa iisang photo', 'Kumuha mula sa mataas na lugar: balcony, hagdan o matibay na mesa.', 'p', 1, 'fb tarp web report'),
        s('Pastor at pamilya niya', 'Unahin bago sila lapitan ng lahat.', 'p', 0, 'fb web'),
        s('Bawat ministry: youth, women, men, choir', 'Iisang puwesto, sunod-sunod ang tawag.', 'p', 0, 'fb web report'),
        s('Salu-salo', 'Kunan ang kuwentuhan sa mesa. Iwasan ang kuha habang ngumunguya.', 'p', 0, 'fb recap'), B.group, B.clip3]]] },

    { id: 'vbs', icon: '🎨', name: 'VBS', ex: 'VBS 2027', kids: 1, list: [
      [PRE, [B.venue, B.stage, B.details,
        s('Pila sa registration', 'Kunan mula sa likod ng mesa para kita ang mga bata at magulang.', 'p', 1, 'fb report recap'),
        s('Teachers na naghahanda ng materials', 'Kunan ang mesa mula sa itaas para kita ang makukulay na gamit.', 'p', 0, 'fb recap'), B.crew, B.clip1]],
      [PROG, [
        s('Singing at action songs', 'Lumuhod sa harap para kapantay mo ang mga bata.', 'h', 1, 'recap reels fb'),
        B.wide, B.speaker,
        s('Bawat class group kasama ang teacher', 'Ipahawak ang pangalan ng class para madaling hanapin pagkatapos.', 'p', 1, 'fb report slide'),
        s('Bible lesson o storytelling', 'Kunan ang mga batang nakikinig, kasama ang teacher sa frame.', 'p', 0, 'fb report web'),
        s('Crafts', 'Close-up ng mga kamay habang gumagawa, tapos ang tapos na gawa.', 'p', 1, 'fb recap slide'),
        s('Games', 'Gumamit ng burst at lumayo nang kaunti para kita ang takbuhan.', 'p', 1, 'fb recap reels tarp'),
        s('Memory verse recital', 'I-video nang buo at malapit para marinig ang bata.', 'h', 1, 'recap reels report'),
        B.candid,
        s('Snack time', 'Kunan ang tawanan sa mesa bago maubos ang pagkain.', 'p', 0, 'fb report'), B.clip2]],
      ['Closing program', [
        s('Closing program: presentation ng bawat class', 'Pumuwesto sa gitna at isang wide shot muna bago lumapit.', 'h', 1, 'recap fb report'),
        s('Pag-abot ng certificates', 'Iisang puwesto lang para tuloy-tuloy ang pila.', 'p', 0, 'slide report'),
        s('Teachers at volunteers: group photo', 'Kunan bago sila magligpit, habang kumpleto pa.', 'p', 1, 'fb tarp report'), B.group, B.clip3]]] },

    { id: 'christmas', icon: '🎄', name: 'Christmas program', ex: 'Church Christmas Program 2026', list: [
      [PRE, [B.venue, B.stage, B.details,
        s('Christmas tree, belen at lights', 'Bawasan ang brightness: i-tap ang ilaw sa screen, tapos ibaba ang slider.', 'p', 0, 'fb tarp slide'),
        s('Costumes sa backstage', 'Kunan habang nag-aayusan. Magpaalam sa mga magulang ng mga bata bago i-post.', 'p', 1, 'fb recap reels'), B.crew, B.clip1]],
      [PROG, [
        s('Bawat grupong nagpe-present', 'Isang wide photo ng buong grupo bago lumapit sa mga mukha.', 'p', 1, 'fb slide report'),
        s('Video ng bawat presentation', 'Kunan ang unang 30 segundo at ang ending pose.', 'h', 1, 'recap reels'),
        B.wide, B.speaker,
        s('Candle lighting o Silent Night', 'Patayin ang flash. Isandal ang phone sa upuan para hindi malabo.', 'p', 0, 'fb slide tarp'),
        B.candid, B.clip2]],
      ['Gift giving at raffle', [
        s('Gift giving', 'Kunan ang mukha ng tumatanggap sa mismong pagbukas.', 'p', 1, 'fb recap report'),
        s('Raffle winners', 'Kunan sila kasama ang prize at isulat ang pangalan sa note.', 'p', 1, 'fb report'),
        s('Games at tawanan', 'Humarap sa mga nanonood. Nandoon ang pinakamagandang reaksiyon.', 'p', 0, 'fb recap reels')]],
      [POST, [
        s('Buong cast sa stage', 'Ipa-announce na huwag munang magpalit ng costume.', 'p', 1, 'fb tarp slide report'),
        s('Family photos sa Christmas backdrop', 'Isang volunteer sa pila, isang kumukuha, para mabilis.', 'p', 0, 'fb slide'),
        s('Noche buena o salu-salo', 'Kunan ang mesa bago magsimulang kumain ang lahat.', 'p', 0, 'fb recap'), B.group, B.clip3]]] },

    { id: 'outreach', icon: '🤝', name: 'Outreach o feeding', ex: 'Feeding Program sa Barangay', kids: 1, list: [
      ['Bago umalis', [
        s('Team bago umalis', 'Kunan sa harap ng church o sasakyan, kasama ang mga dadalhin.', 'p', 1, 'fb report recap'),
        s('Pagre-repack ng pagkain o supplies', 'Kunan mula sa itaas para kita kung gaano karami.', 'p', 0, 'report fb recap'), B.details, B.crew]],
      ['Pagdating', [
        s('Lugar o komunidad', 'Isang wide shot na nagpapakita ng lugar. Igalang ang mga bahay at ang mga nakatira.', 'p', 1, 'report web recap'),
        B.venue, B.stage, B.clip1]],
      ['Outreach', [
        s('Mga taong pinaglilingkuran', 'Magpaalam muna. Kunan ang ngiti at ang usapan, hindi ang hirap nila.', 'p', 1, 'fb report web'),
        s('Pag-abot ng pagkain o tulong', 'Kunan ang mga kamay at mukha nang magkasama. Huwag ipaulit para lang sa camera.', 'p', 1, 'fb report recap'),
        s('Pagbabahagi ng Salita ng Diyos', 'Kunan mula sa likod ng mga nakikinig, kita ang nagsasalita.', 'p', 1, 'fb report web'),
        B.speaker, B.wide,
        s('Volunteers na nakikipaglaro o nakikipagkuwentuhan', 'Lumayo at mag-zoom nang kaunti para natural sila.', 'p', 0, 'fb recap slide'),
        B.candid, B.clip2]],
      [POST, [
        s('Team kasama ang komunidad', 'Paghaluin ang team at mga taga-roon, hindi magkahiwalay.', 'p', 1, 'fb tarp report web'),
        s('Pasasalamat ng isang taga-roon', 'I-video nang 30 segundo at itanong kung puwedeng i-post.', 'h', 0, 'recap reels report'),
        B.group, B.clip3]]] },

    { id: 'blank', icon: '📝', name: 'Blank', ex: 'Youth Fellowship', list: [
      [PRE, [B.venue, B.stage, B.details, B.crew, B.clip1]],
      [PROG, [B.wide, B.speaker, B.candid, B.clip2]],
      [POST, [B.group, B.clip3]]] }
  ];

  const api = {
    FORMATS, TAGS, TYPES: T,
    KIDS: 'Humingi muna ng permiso sa mga magulang bago mag-post ng photos o videos ng mga bata.',
    type: id => T.find(t => t.id === id) || T[T.length - 1],
    segments: id => api.type(id).list.map(g => g[0]),
    /* flat copy of a template's shots, in order, ready for the store */
    shots: id => api.type(id).list.flatMap(([segment, list]) => list.map(x => Object.assign({ segment }, x, { tags: x.tags.slice() })))
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.ShotTemplates = api;
})(typeof window !== 'undefined' ? window : this);

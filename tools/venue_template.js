// Blank Word template of the Joint Affidavit of Request for Change of Venue of Marriage (Family Code, Art. 8).
// Run from the repo root: NODE_PATH=/path/with/node_modules node tools/venue_template.js   (needs the "docx" package)
// Writes change-of-venue/templates/Affidavit-of-Request-for-Change-of-Venue.docx (long bond 8.5 x 13, Times New Roman 12).
const fs = require('fs'), path = require('path');
const { Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle, Table, TableRow, TableCell, WidthType } = require('docx');

const OUT = path.join(__dirname, '..', 'change-of-venue', 'templates'); fs.mkdirSync(OUT, { recursive: true });
const F = 'Times New Roman', SZ = 24;
const t = (text, o = {}) => new TextRun({ text, font: F, size: SZ, ...o });
const B = (text, o = {}) => t(text, { bold: true, ...o });
const P = (runs, o = {}) => new Paragraph({ spacing: { after: 160, line: 252 }, ...o, children: Array.isArray(runs) ? runs : [typeof runs === 'string' ? t(runs) : runs] });
const J = (runs, o = {}) => P(runs, { alignment: AlignmentType.JUSTIFIED, indent: { firstLine: 720 }, ...o });
const C = (runs, o = {}) => P(runs, { alignment: AlignmentType.CENTER, ...o });
const R = (runs, o = {}) => P(runs, { alignment: AlignmentType.RIGHT, spacing: { after: 0 }, ...o });
const num = (items) => items.map((r, i) => P([t(`${i + 1}.  `), ...(Array.isArray(r) ? r : [t(r)])], { alignment: AlignmentType.JUSTIFIED, indent: { left: 720, hanging: 360 }, spacing: { after: 100, line: 252 } }));
const bl = n => '_'.repeat(n);
const cell = (children, w) => new TableCell({ width: { size: w, type: WidthType.PERCENTAGE }, borders: { top: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, bottom: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, left: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, right: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' } }, children });
const sigcell = (name, cap) => cell([
  new Paragraph({ spacing: { before: 400, after: 0 }, alignment: AlignmentType.CENTER, border: { top: { style: BorderStyle.SINGLE, size: 6, color: '000000', space: 2 } }, indent: { left: 300, right: 300 }, children: [B(name)] }),
  new Paragraph({ spacing: { after: 0 }, alignment: AlignmentType.CENTER, children: [t(cap, { size: 20 })] }),
], 50);

const doc = new Document({
  creator: 'Dunong Agapay', title: 'Joint Affidavit of Request for Change of Venue of Marriage',
  sections: [{
    properties: { page: { size: { width: 12240, height: 18720 }, margin: { top: 1440, bottom: 1440, left: 1296, right: 1296 } } },
    children: [
      R('Republic of the Philippines'),
      R(`${bl(26)} ) S.S.`, { spacing: { after: 360 } }),
      C(B('JOINT AFFIDAVIT OF REQUEST', { size: 28 }), { spacing: { after: 0 } }),
      C(B('FOR CHANGE OF VENUE OF MARRIAGE', { size: 28 }), { spacing: { after: 60 } }),
      C(t('(Article 8, Family Code of the Philippines)', { size: 20 }), { spacing: { after: 320 } }),
      J([t('We, '), B(bl(30)), t(', of legal age, Filipino, single, with residence at '), t(bl(44)), t('; and '), B(bl(30)), t(', of legal age, Filipino, single, with residence at '), t(bl(44)), t(', after having been duly sworn to in accordance with law, hereby depose and state that:')]),
      ...num([
        [t('We are the contracting parties to a marriage to be solemnized on '), t(bl(22)), t(' at '), t(bl(10)), t(' by '), B(bl(34)), t(', '), t(bl(44)), t(' (position and church, LGU or court; CRASM No. '), t(bl(12)), t(' if a pastor, priest or minister);')],
        [t('Marriage License No. '), t(bl(14)), t(' was issued to us by the Office of the Local Civil Registrar of '), t(bl(24)), t(' on '), t(bl(20)), t(', and the same is valid and subsisting;')],
        'Article 8 of the Family Code of the Philippines provides that a marriage shall be solemnized publicly in the chambers of the judge or in open court, in the church, chapel or temple, or in the office of the consul-general, consul or vice-consul, as the case may be, and not elsewhere, except where both of the contracting parties request the solemnizing officer in writing, in which case the marriage may be solemnized at a house or place designated by them in a sworn statement to that effect;',
        [t('We hereby jointly and voluntarily request the above-named solemnizing officer to solemnize our marriage at '), B(bl(32)), t(', located at '), t(bl(52)), t(', which place we hereby designate as the venue of our marriage;')],
        'We understand that this request does not dispense with any other requirement of law for the validity of our marriage, including a valid marriage license and the authority of the solemnizing officer within the said place;',
        'We execute this affidavit to attest to the truth of the foregoing, to request the solemnization of our marriage at the place designated above, and for submission to the solemnizing officer and the Office of the Local Civil Registrar, and for whatever legal purpose it may serve.',
      ]),
      J([t('IN WITNESS WHEREOF, we have hereunto affixed our signatures this '), t(bl(6)), t(' day of '), t(bl(16)), t(', 20'), t(bl(3)), t(' at '), t(bl(26)), t(', Philippines.')], { spacing: { before: 120, after: 0 } }),
      new Table({ width: { size: 100, type: WidthType.PERCENTAGE }, rows: [new TableRow({ children: [sigcell(bl(30), 'Affiant (Groom)'), sigcell(bl(30), 'Affiant (Bride)')] })] }),
      new Paragraph({ spacing: { before: 300, after: 160 }, border: { top: { style: BorderStyle.DASHED, size: 6, color: '000000', space: 6 } }, alignment: AlignmentType.JUSTIFIED, children: [t('SUBSCRIBED AND SWORN to before me this '), t(bl(6)), t(' day of '), t(bl(16)), t(', 20'), t(bl(3)), t(' at '), t(bl(24)), t(', Philippines, affiants exhibiting to me their competent evidence of identity: '), t(bl(50)), t('.')] }),
      new Paragraph({ spacing: { before: 440, after: 0 }, indent: { left: 5400 }, border: { top: { style: BorderStyle.SINGLE, size: 6, color: '000000', space: 2 } }, alignment: AlignmentType.CENTER, children: [t('Notary Public')] }),
      P([t('Doc. No. ______;')], { spacing: { before: 220, after: 0 } }),
      P([t('Page No. ______;')], { spacing: { after: 0 } }),
      P([t('Book No. ______;')], { spacing: { after: 0 } }),
      P([t('Series of 20____.')], { spacing: { after: 240 } }),
      C(t('Free template from Dunong Agapay · agapay.dunong.org/change-of-venue · Made by Dunong', { size: 18, color: '666666' })),
    ],
  }],
});
Packer.toBuffer(doc).then(buf => { const f = path.join(OUT, 'Affidavit-of-Request-for-Change-of-Venue.docx'); fs.writeFileSync(f, buf); console.log('wrote', f, buf.length); });

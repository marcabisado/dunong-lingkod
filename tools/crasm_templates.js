// Blank Word templates for a pastor's CRASM application. Run: node tools/crasm_templates.js
// Writes crasm/templates/*.docx (long bond 8.5 x 13, Times New Roman 12). Same wording as the maker in crasm/index.html.
const fs = require('fs'), path = require('path');
const { Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle, Table, TableRow, TableCell, WidthType, PageBreak } = require('docx');

const OUT = path.join(__dirname, '..', 'crasm', 'templates'); fs.mkdirSync(OUT, { recursive: true });
const F = 'Times New Roman', SZ = 24;
const t = (text, o = {}) => new TextRun({ text, font: F, size: SZ, ...o });
const B = (text, o = {}) => t(text, { bold: true, ...o });
const P = (runs, o = {}) => new Paragraph({ spacing: { after: 200, line: 276 }, ...o, children: Array.isArray(runs) ? runs : [typeof runs === 'string' ? t(runs) : runs] });
const J = (runs, o = {}) => P(runs, { alignment: AlignmentType.JUSTIFIED, indent: { firstLine: 720 }, ...o });
const C = (runs, o = {}) => P(runs, { alignment: AlignmentType.CENTER, ...o });
const H = text => C(B(text.toUpperCase(), { size: 28 }), { spacing: { after: 320 } });
const sub = text => C(B(text, { size: 24 }), { spacing: { after: 280 } });
const blank = n => '_'.repeat(n);
const num = (items) => items.map((r, i) => P(Array.isArray(r) ? [t(`${i + 1}.  `), ...r] : [t(`${i + 1}.  `), t(r)], { alignment: AlignmentType.JUSTIFIED, indent: { left: 720, hanging: 360 }, spacing: { after: 120, line: 276 } }));
const box = (items) => items.map(r => P([t('☐  '), ...(Array.isArray(r) ? r : [t(r)])], { indent: { left: 720, hanging: 360 }, spacing: { after: 100, line: 276 } }));
const lh = () => [
  C(B('[CHURCH NAME AS REGISTERED WITH SEC]', { size: 30 }), { spacing: { after: 0 } }),
  C(t('SEC Registration No. [__________]', { size: 20 }), { spacing: { after: 0 } }),
  C(t('[Complete address of the church]', { size: 20 }), { spacing: { after: 0 } }),
  C(t('[Phone · Email]', { size: 20 }), { spacing: { after: 320 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: '000000', space: 4 } } }),
];
const sig = (name, lines, o = {}) => [
  new Paragraph({ spacing: { before: 440, after: 0 }, children: [t(' ')] }),
  new Paragraph({ spacing: { after: 0 }, border: { top: { style: BorderStyle.SINGLE, size: 6, color: '000000', space: 2 } }, indent: { right: 5200 }, ...o, children: [B(name)] }),
  ...lines.map(l => new Paragraph({ spacing: { after: 0 }, indent: { right: 5200 }, ...o, children: [t(l)] })),
];
const sigRight = (name, lines) => sig(name, lines, { indent: { left: 5200 } });
const psoBlock = () => [
  P([B('THE PROVINCIAL STATISTICAL OFFICER')], { spacing: { after: 0 } }),
  P('Philippine Statistics Authority', { spacing: { after: 0 } }),
  P('[Province] Provincial Statistical Office', { spacing: { after: 0 } }),
  P('[Address of the PSO]'),
];
const note = text => P(t(text, { size: 18, italics: true }), { spacing: { before: 200, after: 0 } });
const doc = children => new Document({
  creator: 'Dunong Agapay', title: 'CRASM template',
  styles: { default: { document: { run: { font: F, size: SZ } } } },
  sections: [{ properties: { page: { size: { width: 12240, height: 18720 }, margin: { top: 1440, bottom: 1440, left: 1296, right: 1296 } } }, children }],
});

const DOCS = {
  'CRASM-1-Certificate-of-Ordination-and-Appointment': [
    ...lh(), H('Certificate of Ordination and Appointment'),
    P(B('TO WHOM IT MAY CONCERN:')),
    J([t('This is to certify that '), B('[FULL NAME OF THE PASTOR]'), t(', of legal age, [Filipino] citizen, residing at [complete home address], was duly ordained to the ministry and appointed as '), B('[Pastor / Minister]'), t(' of [Church name] on [date of ordination or appointment] at [place], in accordance with the Constitution and By-Laws of the church.')]),
    J('By virtue of this appointment, [he/she] is authorized to perform the rites and ceremonies of the church, including the solemnization of marriages, within [the entire Philippines / the Province of ______], for as long as [he/she] remains a minister in good standing of this church.'),
    J('This certification is issued upon the request of the above-named minister for the purpose of applying for a Certificate of Registration of Authority to Solemnize Marriage (CRASM) with the Philippine Statistics Authority, and for whatever legal purpose it may serve.'),
    J('Issued this [____] day of [__________] [20__] at [City/Municipality], Philippines.'),
    ...sig('[NAME OF THE HEAD OF THE CHURCH]', ['[Title, e.g. Senior Pastor and President]', '[Church name]']),
    note('Template by Dunong Agapay (agapay.dunong.org/crasm). Replace every [bracket]. PSA asks for a copy of the appointment as pastor or minister; some offices also ask for a certified true copy of the certificate of ordination.'),
  ],
  'CRASM-2-Endorsement-Letter': [
    ...lh(), P('[Date]'), ...psoBlock(),
    P([B('Subject: Endorsement and designation of [Full name of the pastor] as Solemnizing Officer')]),
    P('Dear Sir/Madam:'),
    J([t('In my capacity as [Title] and head of '), B('[Church name]'), t(', a religious organization duly registered with the Securities and Exchange Commission under Registration No. [__________], with principal office at [complete address], I respectfully endorse and designate the following minister of our church to apply for a Certificate of Registration of Authority to Solemnize Marriage (CRASM), and certify the following details:')]),
    ...num([[B('Full name: '), t('[Full name of the pastor, as on the birth certificate]')], [B('Nationality: '), t('[Filipino]')], [B('Complete address: '), t('[Complete home address of the pastor]')], [B('Position in the church: '), t('[Pastor / Minister], ordained and appointed on [date]')], [B('Place of worship where the applicant regularly performs rites: '), t('[Name and complete address of the church, chapel or outreach]')], [B('Extent of territorial jurisdiction: '), t('[the entire Philippines / the Province of ______ / the City of ______]')]]),
    J('[Full name of the pastor] is a minister in good standing of our church and is authorized by our church, under Board Resolution No. [___], Series of [20__], to solemnize marriages in accordance with our rites and the laws of the Republic of the Philippines. I respectfully request that [his/her] application be given due course.'),
    J('Thank you.'), P('Respectfully yours,'),
    ...sig('[NAME OF THE HEAD OF THE CHURCH]', ['[Title]', '[Church name]', '[Phone · Email]']),
    note('PSA requires the endorsement to be issued within three (3) months before filing, and to state the five details above (full name, nationality, complete address, place of worship, territorial jurisdiction).'),
  ],
  'CRASM-3-Board-Resolution': [
    ...lh(), H('Board Resolution No. [___], Series of [20__]'),
    sub('RESOLUTION DESIGNATING [FULL NAME OF THE PASTOR] AS A SOLEMNIZING OFFICER OF [CHURCH NAME] AND AUTHORIZING [HIS/HER] APPLICATION FOR A CERTIFICATE OF REGISTRATION OF AUTHORITY TO SOLEMNIZE MARRIAGE (CRASM)'),
    P([B('WHEREAS'), t(', [Church name] is a religious organization duly registered with the Securities and Exchange Commission under Registration No. [__________] dated [date], with principal office at [complete address];')], { alignment: AlignmentType.JUSTIFIED }),
    P([B('WHEREAS'), t(', [Full name of the pastor] was duly ordained and appointed as [Pastor / Minister] of the church on [date] and is a minister in good standing;')], { alignment: AlignmentType.JUSTIFIED }),
    P([B('WHEREAS'), t(', under Article 7 of the Family Code of the Philippines, a minister of any church or religious sect duly authorized by his church or religious sect and registered with the Civil Registrar General may solemnize marriage within the limits of the written authority granted by his church;')], { alignment: AlignmentType.JUSTIFIED }),
    P([B('NOW, THEREFORE'), t(', on motion duly made and seconded, '), B('BE IT RESOLVED'), t(', as it is hereby resolved, that '), B('[FULL NAME OF THE PASTOR]'), t(' is designated as a solemnizing officer of [Church name], authorized to solemnize marriages within [the entire Philippines / the Province of ______] in accordance with the rites of the church;')], { alignment: AlignmentType.JUSTIFIED }),
    P([B('RESOLVED FURTHER'), t(', that [Name of the head of the church], [Title], is authorized to issue the endorsement, certificate of appointment and other certifications required by the Philippine Statistics Authority, and that [Full name of the pastor] is authorized to file [his/her] application for a CRASM with the Philippine Statistics Authority, [Province] Provincial Statistical Office, and to sign all papers needed for it;')], { alignment: AlignmentType.JUSTIFIED }),
    P([B('RESOLVED FINALLY'), t(', that this resolution shall take effect immediately.')], { alignment: AlignmentType.JUSTIFIED }),
    P([B('APPROVED'), t(' this [____] day of [__________] [20__] at [City/Municipality], Philippines, during the meeting of the Board of Trustees at which a quorum was present.')], { alignment: AlignmentType.JUSTIFIED }),
    new Table({ width: { size: 9648, type: WidthType.DXA }, columnWidths: [4824, 4824], borders: { top: { style: BorderStyle.NONE }, bottom: { style: BorderStyle.NONE }, left: { style: BorderStyle.NONE }, right: { style: BorderStyle.NONE }, insideHorizontal: { style: BorderStyle.NONE }, insideVertical: { style: BorderStyle.NONE } },
      rows: [0, 1, 2].map(() => new TableRow({ children: [0, 1].map(() => new TableCell({ width: { size: 4824, type: WidthType.DXA }, margins: { top: 500, right: 300, left: 0 }, children: [
        new Paragraph({ spacing: { after: 0 }, border: { top: { style: BorderStyle.SINGLE, size: 6, color: '000000', space: 2 } }, indent: { right: 400 }, alignment: AlignmentType.CENTER, children: [B('[TRUSTEE NAME]')] }),
        new Paragraph({ spacing: { after: 0 }, indent: { right: 400 }, alignment: AlignmentType.CENTER, children: [t('[Position, e.g. Chairman / Trustee]')] })] })) })) }),
    P('Certified correct:', { spacing: { before: 400 } }),
    ...sig('[NAME OF THE CORPORATE SECRETARY]', ['Corporate Secretary']),
  ],
  'CRASM-4-Secretarys-Certificate': [
    ...lh(), H('Secretary’s Certificate'),
    J([t('I, '), B('[NAME OF THE CORPORATE SECRETARY]'), t(', of legal age, Filipino, with office address at [address], after having been duly sworn in accordance with law, hereby depose and state that:')]),
    ...num([
      [t('I am the duly elected and qualified Corporate Secretary of '), B('[Church name]'), t(' (the “Church”), a religious organization duly registered with the Securities and Exchange Commission under Registration No. [__________], with principal office at [complete address];')],
      [t('At the meeting of the Board of Trustees of the Church held on [date] at [place], at which a quorum was present, the Board approved Board Resolution No. [___], Series of [20__], which reads in part: '), t('“RESOLVED, that [Full name of the pastor] is designated as a solemnizing officer of [Church name], authorized to solemnize marriages within [territorial jurisdiction] in accordance with the rites of the church; RESOLVED FURTHER, that [Name of the head of the church], [Title], is authorized to issue the endorsement, certificate of appointment and other certifications required by the Philippine Statistics Authority, and that [Full name of the pastor] is authorized to file [his/her] application for a CRASM.”', { italics: true })],
      'The attached copies of the Church’s SEC Certificate of Registration, Articles of Incorporation, By-Laws and latest General Information Sheet are true and faithful reproductions of the originals on file with the Church;',
      'The foregoing resolution has not been revoked, amended or modified, and remains in full force and effect as of this date.',
    ]),
    J('IN WITNESS WHEREOF, I have hereunto set my hand this [____] day of [__________] [20__] at [City/Municipality], Philippines.', { spacing: { before: 200, after: 200, line: 276 } }),
    ...sig('[NAME OF THE CORPORATE SECRETARY]', ['Corporate Secretary']),
    P('Attested by:', { spacing: { before: 300 } }),
    ...sig('[NAME OF THE HEAD OF THE CHURCH]', ['[Title]']),
    P([t('SUBSCRIBED AND SWORN to before me this ____ day of ______________ 20____ at ____________________, Philippines, affiant exhibiting to me [his/her] competent evidence of identity, ______________________ No. ______________ issued on ______________ at ______________.')], { alignment: AlignmentType.JUSTIFIED, spacing: { before: 500, after: 200, line: 276 }, border: { top: { style: BorderStyle.DASHED, size: 6, color: '000000', space: 8 } } }),
    P('Doc. No. ______;', { spacing: { after: 0 } }), P('Page No. ______;', { spacing: { after: 0 } }), P('Book No. ______;', { spacing: { after: 0 } }), P('Series of 20____.'),
    ...sigRight('NOTARY PUBLIC', []),
  ],
  'CRASM-5-Cover-Letter': [
    P('[Date]'), ...psoBlock(),
    P([B('Subject: Application for a Certificate of Registration of Authority to Solemnize Marriage (CRASM)')]),
    P('Dear Sir/Madam:'),
    J([t('I, '), B('[FULL NAME OF THE PASTOR]'), t(', [Pastor / Minister] of [Church name], respectfully submit my application for a Certificate of Registration of Authority to Solemnize Marriage, together with the following documents:')]),
    ...box(['OCRG-SO Form No. 1, accomplished in three (3) copies, subscribed and sworn to, with documentary stamp', 'Three (3) copies of 2×2 colored ID pictures, white background, signed at the back', 'Certificate of Ordination and Appointment as [Pastor / Minister], issued by the Church', 'Endorsement and designation from [Name of the head of the church], [Title], dated [date]', 'Board Resolution No. [___], Series of [20__], with Secretary’s Certificate (notarized)', 'Certified true copies of the Church’s SEC Certificate of Registration, Articles of Incorporation, By-Laws and latest General Information Sheet', 'PSA-issued Certificate of Live Birth (or Philippine passport / PhilID, original for presentation)', 'Proof of payment of the registration fee']),
    J('I may be reached at [mobile number] or [email] for any clarification. Thank you.', { spacing: { before: 200, after: 200, line: 276 } }),
    P('Respectfully yours,'),
    ...sig('[FULL NAME OF THE PASTOR]', ['[Pastor / Minister], [Church name]', '[Complete home address]']),
  ],
  'CRASM-6-Requirements-Checklist': [
    H('CRASM Application Checklist'),
    P([B('Applicant: '), t('__________________________   '), B('Church: '), t('__________________________')]),
    P([B('File at: '), t('PSA ____________________ Provincial Statistical Office')]),
    P(B('A. Papers from the church')),
    ...box(['Certificate of Ordination and Appointment, signed by the head of the church', 'Endorsement letter, signed by the head of the church, dated within 3 months of filing', 'Board Resolution, signed by the trustees', [t('Secretary’s Certificate, signed, attested, and '), B('notarized')], 'Photocopies of the SEC Certificate of Registration, Articles of Incorporation, By-Laws and latest GIS, each stamped “Certified true copy” and signed by the Secretary', 'Cover letter, signed by the applicant', [t('Sworn Statement of the head of the church that he/she is not applying for a CRASM, '), B('notarized'), t(' (if your PSA office asks for it)')]]),
    P(B('B. Papers of the applicant'), { spacing: { before: 200 } }),
    ...box(['OCRG-SO Form No. 1 from the PSA office, filled in, 3 copies, notarized with documentary stamp', 'Three 2×2 colored ID pictures, white background, taken within the last month, no eyeglasses, signed at the back', 'PSA Certificate of Live Birth (certified true copy), or Philippine passport / PhilID photocopy with the original', 'PSA Marriage Certificate, if a married woman (some offices ask for it)', 'Valid government ID with photocopy', '₱500 application fee (plus ₱100 per certified true copy requested)']),
    P(B('C. Steps'), { spacing: { before: 200 } }),
    ...num(['Fill in the documents and have each one signed by the right person. Have the Secretary’s Certificate notarized (bring an ID).', 'Get OCRG-SO Form No. 1 from the PSA Provincial Statistical Office (or its website), fill it in, and have it notarized in 3 copies.', 'File everything at the PSO of the place of assignment and pay the fee. Keep the official receipt and the claim stub.', 'Some offices call the applicant for a short interview, seminar or field visit. Wait for the SMS or call, then claim the CRASM.', 'Write the CRASM number and expiry on every marriage certificate you sign. Apply for renewal before it expires.']),
    note('General template by Dunong Agapay (agapay.dunong.org/crasm). Requirements can differ by PSA office; confirm with your PSO.'),
  ],
  'CRASM-7-Sworn-Statement-of-Head': [
    P('REPUBLIC OF THE PHILIPPINES  )', { spacing: { after: 0 } }),
    P('[CITY / MUNICIPALITY]  ) S.S.', { spacing: { after: 0 } }),
    P('x - - - - - - - - - - - - - - - - - - - - - - x'),
    H('Sworn Statement'),
    J([t('I, '), B('[NAME OF THE HEAD OF THE CHURCH]'), t(', of legal age, [married/single/widowed], [Filipino], and residing at [home address], after having been duly sworn in accordance with law, do hereby depose and state that:')]),
    ...num([
      [t('I am the [Title, e.g. Head Pastor and Chairman of the Board] of '), B('[Church name]'), t(', [a non-denominational Christian church], with SEC Registration No. [__________], situated at [complete address of the church], which is a duly registered entity under the laws of the Philippines;')],
      'I have not previously applied for, and do not wish to obtain, a Certificate of Registration of Authority to Solemnize Marriage (CRASM) in my function as [Title] of my religious organization;',
      [t('I have endorsed and designated '), B('[Full name of the pastor]'), t(', [Pastor] of our church, to apply for a CRASM as a solemnizing officer of our church; and')],
      'I am executing this Sworn Statement to attest to the truth of the foregoing statements and for whatever legal purpose it may serve.',
    ]),
    J('IN WITNESS WHEREOF, I have hereunto set my hand this [____] day of [__________] [20__] at [City/Municipality], Philippines.', { spacing: { before: 200, after: 200, line: 276 } }),
    ...sig('[NAME OF THE HEAD OF THE CHURCH]', ['Affiant']),
    P([t('SUBSCRIBED AND SWORN to before me this ____ day of ______________ 20____ at ____________________, Philippines, affiant exhibiting to me [his/her] competent evidence of identity, ______________________ No. ______________ issued on ______________ at ______________.')], { alignment: AlignmentType.JUSTIFIED, spacing: { before: 500, after: 200, line: 276 }, border: { top: { style: BorderStyle.DASHED, size: 6, color: '000000', space: 8 } } }),
    P('Doc. No. ______;', { spacing: { after: 0 } }), P('Page No. ______;', { spacing: { after: 0 } }), P('Book No. ______;', { spacing: { after: 0 } }), P('Series of 20____.'),
    ...sigRight('NOTARY PUBLIC', []),
    note('Needed when the senior pastor (head of the church) has no CRASM and an associate pastor, junior pastor or minister is applying. Skip it if the head is the applicant or already holds a CRASM. Have it notarized.'),
  ],
};

(async () => {
  for (const [name, children] of Object.entries(DOCS)) {
    const buf = await Packer.toBuffer(doc(children));
    fs.writeFileSync(path.join(OUT, name + '.docx'), buf);
    console.log('wrote', name + '.docx', buf.length);
  }
})();

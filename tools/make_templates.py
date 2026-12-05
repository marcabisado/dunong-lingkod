"""Makes the downloadable registration list templates in register/templates/.
Run: python3 tools/make_templates.py   (needs openpyxl)"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

GOLD = PatternFill('solid', fgColor='E3C786')
SETS = {
  'children': dict(
    title='Registration list (children)',
    cols=[('No.', 6), ('Date and time', 18), ('Class', 14), ('Full name', 28), ('Age', 7), ('Parent or guardian', 26),
          ('Contact number', 17), ('Church', 22), ('Allergies or health notes', 28), ('Agreed to privacy notice', 14), ('Photo permission', 14)],
    classes='Primary,Middlers,Juniors,Teens',
    note='Para sa VBS, Sunday School, Bible class ng mga bata at iba pang event ng mga bata.',
    note_en='For VBS, Sunday School, children\u2019s Bible class and other events for kids.'),
  'general': dict(
    title='Registration list (general)',
    cols=[('No.', 6), ('Date and time', 18), ('Class', 14), ('Full name', 28), ('Contact number', 17), ('Church', 22),
          ('Agreed to privacy notice', 14), ('Photo permission', 14)],
    classes='Adults,Youth,Children',
    note='Para sa lahat ng edad: adults, youth at children. Halimbawa sa Christmas party, raffle, Bible class, seminar at iba pang event.',
    note_en='For all ages: adults, youth and children. For example Christmas parties, raffles, Bible classes, seminars and other events.'),
}
HOW = {
 'How to use': ['How to use this list', 'note_en', '',
  '1. Write one person per row, starting on row 2. Do not change the column names in row 1.',
  '2. Class: pick from the list or type your own (for example Primary or Adults). Your workers fill this in, not the people registering.',
  '3. Agreed to privacy notice: write Yes once the person (or the parent or guardian, for a child) agrees that you keep their details for the event.',
  '4. Photo permission: Yes or No, whether their photos may be posted.',
  '',
  'Have the Excel file? To use it in Google Sheets, go to drive.google.com, click New › File upload, choose this file, then open it.',
  'To make IDs, certificates or a raffle: in Google Sheets, click File › Download › Microsoft Excel, then import the file into the ID Maker, Certificate Maker or Raffle Draw Maker at agapay.dunong.org. The Full name and Class columns are found by themselves.',
  '',
  'Keep the list safe: share it only with the workers who need it, and delete it when the event is over.',
  '',
  'Free template from Dunong Agapay · agapay.dunong.org · Made by Dunong'],
 'Paano gamitin': ['Paano gamitin ang listahang ito', 'note', '',
  '1. Isulat ang bawat tao sa sariling row, simula sa row 2. Huwag baguhin ang headers sa row 1.',
  '2. Class: pumili mula sa listahan o mag-type ng sarili (halimbawa Primary o Adults). Ang workers ang naglalagay nito, hindi ang nagre-register.',
  '3. Agreed to privacy notice: isulat ang Yes kapag pumayag na ang tao (o ang magulang o guardian, kung bata) na itago ang kanilang detalye para sa event.',
  '4. Photo permission: Yes o No kung puwedeng i-post ang kanilang litrato.',
  '',
  'Excel file ang hawak mo? Para gamitin sa Google Sheets: sa drive.google.com, i-click ang New › File upload, piliin ang file na ito, tapos buksan.',
  'Para gumawa ng IDs, certificates o raffle: sa Google Sheets, i-click ang File › Download › Microsoft Excel, tapos i-import ang file sa ID Maker, Certificate Maker o Raffle Draw Maker sa agapay.dunong.org. Kusang makikita ang Full name at Class.',
  '',
  'Ingatan ang listahan: i-share lang sa workers na kailangan ito, at burahin kapag tapos na ang event.',
  '',
  'Libreng template mula sa Dunong Agapay · agapay.dunong.org · Made by Dunong'],
}
for key, c in SETS.items():
    wb = Workbook(); ws = wb.active; ws.title = 'List'
    for i, (h, w) in enumerate(c['cols'], 1):
        cell = ws.cell(row=1, column=i, value=h)
        cell.font = Font(bold=True, color='2B2414'); cell.fill = GOLD
        cell.alignment = Alignment(vertical='center', wrap_text=True)
        ws.column_dimensions[cell.column_letter].width = w
    ws.row_dimensions[1].height = 32
    ws.freeze_panes = 'A2'
    names = [h for h, _ in c['cols']]
    L = lambda h: ws.cell(row=1, column=names.index(h) + 1).column_letter
    for r in range(2, 502):
        ws[f"{L('Contact number')}{r}"].number_format = '@'
        ws[f"{L('Date and time')}{r}"].number_format = 'm/d/yyyy h:mm'
    dv = DataValidation(type='list', formula1='"%s"' % c['classes'], allow_blank=True, showErrorMessage=False)
    dv.add(f"{L('Class')}2:{L('Class')}501"); ws.add_data_validation(dv)
    yn = DataValidation(type='list', formula1='"Yes,No"', allow_blank=True, showErrorMessage=False)
    yn.add(f"{L('Agreed to privacy notice')}2:{L('Photo permission')}501"); ws.add_data_validation(yn)
    for tab, lines in HOW.items():
        h = wb.create_sheet(tab)
        h.column_dimensions['A'].width = 110
        for i, t in enumerate(lines, 1):
            x = h.cell(row=i, column=1, value=c.get(t, t) if t in ('note', 'note_en') else t)
            x.alignment = Alignment(wrap_text=True, vertical='top')
            if i == 1: x.font = Font(bold=True, size=14)
    wb.properties.title = c['title']; wb.properties.creator = 'Dunong Agapay'
    wb.save(f'register/templates/registration-list-{key}.xlsx')
print('ok')

"""Build the three-page coursework report from tmp/pdfs/results.json.

This authoring helper needs reportlab; the submitted classifiers.py does not.
"""

import json

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.pdfgen import canvas


with open('tmp/pdfs/results.json', encoding='utf-8') as source:
    result = json.load(source)

PAGE_W, PAGE_H = A4
LEFT = 44
RIGHT = PAGE_W - LEFT
WIDTH = RIGHT - LEFT
INK = colors.HexColor('#172536')
MUTED = colors.HexColor('#536274')
TEAL = colors.HexColor('#117b83')
GRID = colors.HexColor('#dbe3e7')
SAND = colors.HexColor('#e9dcb8')
CRANK = colors.HexColor('#c9654f')
STORM = colors.HexColor('#6f87b8')
MAP_COLORS = {'safe': SAND, 'crank': CRANK, 'storm': STORM}

body = ParagraphStyle('body', fontName='Helvetica', fontSize=9.4,
                      leading=13.6, textColor=INK)
small = ParagraphStyle('small', parent=body, fontSize=8.3, leading=11.4)
cell = ParagraphStyle('cell', parent=body, fontSize=8.1, leading=10)
center = ParagraphStyle('center', parent=cell, alignment=TA_CENTER)


def title(pdf, page, name):
    pdf.setFillColor(TEAL)
    pdf.rect(0, PAGE_H - 12, PAGE_W, 12, fill=1, stroke=0)
    pdf.setFillColor(INK)
    pdf.setFont('Helvetica-Bold', 18)
    pdf.drawString(LEFT, PAGE_H - 55, name)
    pdf.setStrokeColor(GRID)
    pdf.line(LEFT, PAGE_H - 68, RIGHT, PAGE_H - 68)
    pdf.setFont('Helvetica', 8)
    pdf.setFillColor(MUTED)
    pdf.drawString(LEFT, 29, 'Survive the Scorch | AI Mini Project 03 | Group 16')
    pdf.drawRightString(RIGHT, 29, f'{page} / 3')


def heading(pdf, text, y):
    pdf.setFont('Helvetica-Bold', 11.5)
    pdf.setFillColor(TEAL)
    pdf.drawString(LEFT, y, text)
    return y - 19


def para(pdf, text, y, style=body, width=WIDTH):
    paragraph = Paragraph(text, style)
    _, height = paragraph.wrap(width, 1000)
    paragraph.drawOn(pdf, LEFT, y - height)
    return y - height - 8


def pct(value):
    return f'{100 * value:.1f}%'


def milliseconds(value):
    return '&lt;0.001' if value < 0.001 else f'{value:.2f}'


def draw_table(pdf, rows, widths, top, row_heights=None):
    prepared = []
    for row_number, row in enumerate(rows):
        style = center if row_number else ParagraphStyle('headercell', parent=center,
                                                         textColor=colors.white,
                                                         fontName='Helvetica-Bold')
        prepared.append([Paragraph(str(value), style) for value in row])
    table = Table(prepared, colWidths=widths, rowHeights=row_heights,
                  hAlign='LEFT')
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), TEAL),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1),
         [colors.white, colors.HexColor('#f2f6f7')]),
        ('GRID', (0, 0), (-1, -1), 0.35, GRID),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    _, height = table.wrap(WIDTH, 1000)
    table.drawOn(pdf, LEFT, top - height)
    return top - height - 11


def draw_curve(pdf, x, y, w, h, curve):
    plot_x, plot_y = x + 33, y + 23
    plot_w, plot_h = w - 48, h - 38
    pdf.setStrokeColor(GRID)
    pdf.setLineWidth(0.6)
    for level in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        yy = plot_y + (level - 0.5) / 0.5 * plot_h
        pdf.line(plot_x, yy, plot_x + plot_w, yy)
        pdf.setFont('Helvetica', 7)
        pdf.setFillColor(MUTED)
        pdf.drawRightString(plot_x - 5, yy - 2, f'{int(level * 100)}')
    for k in (1, 25, 50, 75, 99):
        xx = plot_x + (k - 1) / 98 * plot_w
        pdf.drawCentredString(xx, plot_y - 13, str(k))
    for key, color in (('train', TEAL), ('validation', CRANK)):
        pdf.setStrokeColor(color)
        pdf.setLineWidth(1.7)
        values = curve[key]
        path = pdf.beginPath()
        for i, value in enumerate(values):
            xx = plot_x + i / 98 * plot_w
            yy = plot_y + (value - 0.5) / 0.5 * plot_h
            if i == 0:
                path.moveTo(xx, yy)
            else:
                path.lineTo(xx, yy)
        pdf.drawPath(path)
    pdf.setFont('Helvetica', 8)
    pdf.setFillColor(TEAL)
    pdf.drawString(x + 280, y + h - 3, 'Training')
    pdf.setFillColor(CRANK)
    pdf.drawString(x + 360, y + h - 3, 'Validation')


def draw_map(pdf, k, x, y, w):
    grid = result['maps'][str(k)]
    cell_w = w / 60
    cell_h = cell_w
    height = 24 * cell_h
    for row in range(24):
        for col in range(60):
            pdf.setFillColor(MAP_COLORS[grid[row][col]])
            pdf.rect(x + col * cell_w, y + (23 - row) * cell_h,
                     cell_w + 0.08, cell_h + 0.08, fill=1, stroke=0)
    pdf.setFillColor(colors.HexColor('#172536'))
    for point, label in result['map_points']:
        px = x + point[0] * cell_w
        py = y + height - point[1] * cell_h
        pdf.circle(px, py, 0.75, fill=1, stroke=0)
    pdf.setStrokeColor(GRID)
    pdf.rect(x, y, w, height, fill=0, stroke=1)
    pdf.setFillColor(INK)
    pdf.setFont('Helvetica-Bold', 8.8)
    pdf.drawString(x, y + height + 6, f'k = {k}')
    return height


pdf = canvas.Canvas('report.pdf', pagesize=A4)
pdf.setTitle('Survive the Scorch - Group 16 Report')
pdf.setAuthor('Faizan Muhammad and Hasan Noman')

# Page 1: setup and results.
title(pdf, 1, 'Classification results')
pdf.setFillColor(MUTED)
pdf.setFont('Helvetica', 9)
pdf.drawString(LEFT, PAGE_H - 83,
               'Faizan Muhammad (BSCS25040)  |  Hasan Noman (BSCS25114)')
y = PAGE_H - 108
y = heading(pdf, '1. Evaluation method', y)
y = para(pdf, 'All models were trained only on their training split. We compared k, distance, '
         'scaling and smoothing on the validation split, then evaluated the selected settings '
         'once on the test split. Dataset sizes (train / validation / test): Scorch Map '
         '250 / 150 / 150; Flare 450 / 150 / 150; Transmissions 600 / 200 / 200.', y)
y = heading(pdf, '2. Baseline and selected models', y - 3)
rows = [['Dataset', 'Model', 'Settings', 'Train', 'Val.', 'Test', 'ms / val.']]
for name, label in (('scorch_map', 'Scorch Map'), ('flare', 'Flare'),
                    ('transmissions', 'Transmissions')):
    base = result['baseline'][name]
    chosen = result['selected'][name]
    if name == 'transmissions':
        setting = f'Bernoulli NB; smoothing {chosen["smoothing"]:g}'
    else:
        setting = (f'k={chosen["k"]}; {chosen["distance"]}; '
                   f'{"scaled" if chosen["scaled"] else "raw"}')
    rows.append([label, 'Majority', '-', pct(base['train']), pct(base['validation']),
                 pct(base['test']), milliseconds(base['ms_per_validation'])])
    metrics = chosen['metrics']
    rows.append([label, 'Selected', setting, pct(metrics['train']),
                 pct(metrics['validation']), pct(metrics['test']),
                 milliseconds(metrics['ms_per_validation'])])
y = draw_table(pdf, rows, [74, 59, 139, 47, 47, 47, 94], y)
y = para(pdf, 'Timing is wall-clock classification time divided by the number of validation '
         'examples for one run on this computer. Very short baseline timings are shown as '
         '&lt;0.001 ms and should be treated as approximate.', y, small)
y = heading(pdf, '3. What the results show', y - 4)
y = para(pdf, 'The selected k-NN models improve validation accuracy over majority voting '
         'by 24.7 percentage points on Scorch Map and 38.0 points on Flare. Bernoulli Naive '
         'Bayes improves Transmissions by 39.5 points. The test scores (86.0%, 82.0%, '
         '88.0%) are reported without changing the chosen settings.', y)
y = para(pdf, 'Model selection used validation accuracy. For ties, we preferred smaller k '
         'and smaller smoothing; the resulting choices are shown above. The test split '
         'played no part in these choices.', y)
pdf.showPage()

# Page 2: k sweep and maps.
title(pdf, 2, 'Choosing k on the Scorch Map')
y = PAGE_H - 93
y = para(pdf, 'The plot shows training and validation accuracy for every k from 1 through '
         '99 using raw coordinates and Euclidean distance. The four maps use that same '
         'distance; colored cells are predicted regions and black dots are training encounters.', y)
curve = result['curves']['scorch_map:euclidean:raw']
draw_curve(pdf, LEFT, 519, WIDTH, 175, curve)
pdf.setFont('Helvetica', 8)
pdf.setFillColor(MUTED)
pdf.drawString(LEFT + 29, 510, 'Accuracy (%)')
pdf.drawRightString(RIGHT - 12, 510, 'k')
map_w = 236
for k, x, yy in ((1, LEFT, 386), (5, RIGHT - map_w, 386),
                 (25, LEFT, 263), (99, RIGHT - map_w, 263)):
    draw_map(pdf, k, x, yy, map_w)
pdf.setFont('Helvetica', 8)
pdf.setFillColor(MUTED)
pdf.drawString(LEFT, 246, 'Sand: safe')
pdf.drawString(LEFT + 110, 246, 'Red: crank')
pdf.drawString(LEFT + 220, 246, 'Blue: storm')
y = 227
y = para(pdf, 'At k=1, every training example is its own nearest neighbor, so training '
         'accuracy is 100.0%; its 80.7% validation score and fragmented map show overfitting. '
         'At k=25 and k=99 the boundaries become coarse, with validation accuracy 74.0% '
         'and 62.7%, showing underfitting. k=5 gives 82.0% validation accuracy.', y, small)
y = para(pdf, 'Across both distance choices, Manhattan distance at k=8 gave the highest '
         'Scorch Map validation accuracy (87.3%), so we selected it. If k equals all 250 '
         'training examples, every query receives the same majority label, safe. Choosing '
         'k from test results would bias the final estimate of performance.', y, small)
pdf.showPage()

# Page 3: scaling and Bernoulli Naive Bayes.
title(pdf, 3, 'Scaling and radio transmissions')
y = PAGE_H - 94
y = heading(pdf, '4. Scaling the Flare measurements', y)
y = para(pdf, 'With Euclidean k=5, Flare validation accuracy rises from 45.3% without '
         'scaling to 80.0% with Min-Max scaling. In raw units, killzone_activity ranges '
         'from about 2,365 to 8,002, so it dominates differences measured in single '
         'degrees or fractions. Scaling each feature with training-set minima and maxima '
         'lets symptoms such as temperature, pupil response and tremor affect distance. '
         'The scaler is fitted on training data only to prevent validation or test '
         'information leaking into the model.', y)
y = para(pdf, 'The final Flare choice was scaled Manhattan k=14, selected by validation '
         'accuracy (84.7%) and evaluated at 82.0% on the test split.', y)
y = heading(pdf, '5. Bernoulli Naive Bayes', y - 4)
nb_rows = [['Smoothing', 'Training accuracy', 'Validation accuracy']]
for value in (0.01, 0.1, 1.0, 10.0):
    metrics = result['smoothing'][str(value)]
    nb_rows.append([f'{value:g}', pct(metrics['train']), pct(metrics['validation'])])
y = draw_table(pdf, nb_rows, [120, 190, 197], y)
y = para(pdf, 'Smoothing 0.01, 0.1 and 1 all reach 88.0% validation accuracy; 10 falls to '
         '72.5%. Strong smoothing pulls token likelihoods toward 0.5 and weakens useful '
         'word evidence. The predefined tie rule selected 0.01. The test accuracy is 88.0%.', y)
y = heading(pdf, 'Most telling tokens', y - 3)
words = result['top_words']
y = para(pdf, '<b>Right Arm:</b> ' + ', '.join(words['rightarm']) + '<br/>'
         '<b>WCKD:</b> ' + ', '.join(words['wckd']) + '.<br/>'
         'Tokens are ranked by P(token present | label) divided by that probability for '
         'the other label; token case is preserved.', y)
y = heading(pdf, 'Independence assumption', y - 3)
y = para(pdf, 'In a message such as "not safe", the words "not" and "safe" interact: '
         'together they reverse the meaning of "safe". Bernoulli Naive Bayes treats them '
         'as conditionally independent. It can still classify well when repeated label-specific '
         'token patterns outweigh such interactions across many messages.', y)
pdf.setFont('Helvetica', 7.7)
pdf.setFillColor(MUTED)
pdf.drawString(LEFT, 66, 'Source: course project brief and provided datasets; experiments run with the repository classifiers.py.')
pdf.save()
print('Created report.pdf')

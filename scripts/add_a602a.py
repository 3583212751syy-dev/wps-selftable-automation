# -*- coding: utf-8 -*-
import openpyxl, copy, os
from openpyxl.drawing.image import Image as XLImage
from openpyxl.comments import Comment
from openpyxl.formatting.formatting import ConditionalFormattingList

temp = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\temp"
tgt = r"C:\Users\Administrator\WPS Cloud\WPSDrive\1534933598\WPS云盘\自检表格_备份_20261218_1435.xlsx"
out = os.path.join(temp, "自检表格_加A602A_最终.xlsx")

wb = openpyxl.load_workbook(tgt)
ws = wb["Sheet1"]
ins = 45
old_merges = [str(m) for m in ws.merged_cells.ranges]
old_h = {r: ws.row_dimensions[r].height for r in range(ins, ws.max_row + 1)}
author = ws.cell(row=3, column=4).comment.author
cf_rules = [(str(cf.sqref), copy.deepcopy(rule)) for cf in list(ws.conditional_formatting) for rule in cf.rules]

ws.insert_rows(ins, 2)

for m in old_merges:
    rng = openpyxl.worksheet.cell_range.CellRange(m)
    if rng.min_row >= ins:
        rng.shift(row_shift=2)
    try:
        ws.merge_cells(str(rng))
    except Exception:
        pass

for r in range(ins, ws.max_row + 1):
    if r + 2 in old_h and old_h[r + 2]:
        ws.row_dimensions[r].height = old_h[r + 2]
ws.row_dimensions[ins].height = 34.0
ws.row_dimensions[ins + 1].height = 28.0

ws.conditional_formatting = ConditionalFormattingList()
for sq, rule in cf_rules:
    rng = openpyxl.worksheet.cell_range.CellRange(sq)
    if rng.min_row >= ins:
        rng.shift(row_shift=2)
    elif rng.max_row >= ins:
        rng.max_row += 2
    ws.conditional_formatting.add(str(rng), rule)

for im in ws._images:
    if im.anchor._from.row >= ins - 1:
        im.anchor._from.row += 2
newimg = XLImage(os.path.join(temp, "ZW-A602A_main.jpg"))
newimg.width = 160
newimg.height = 160
a = copy.deepcopy(ws._images[-1].anchor)
a._from.row = ins - 1
newimg.anchor = a
ws.add_image(newimg)

for r_from, r_to in [(43, ins), (44, ins + 1)]:
    for c in range(1, 18):
        dst = ws.cell(row=r_to, column=c)
        dst._style = copy.copy(ws.cell(row=r_from, column=c)._style)

ws.cell(row=ins, column=2).value = "ZW-A602A"
ws.cell(row=ins, column=3).value = "FULL"
for col in range(4, 17):
    ws.cell(row=ins, column=col).value = 0
ws.cell(row=ins, column=13).value = 1
ws.cell(row=ins + 1, column=13).value = 212.43
ws.cell(row=ins, column=17).value = 24

notes = {
    "D": ("12.1-12.10 期间｜销量 0 件\n12月10日 日结余库存：25"),
    "E": ("12月11日｜销量 0 件\n12月11日 日结余库存：25"),
    "F": ("12月12日｜销量 0 件\n12月12日 日结余库存：24"),
    "G": ("12月13日｜销量 0 件\n12月13日 日结余库存：24"),
    "H": ("12月14日｜销量 0 件\n12月14日 日结余库存：25"),
    "I": ("12月15日｜销量 0 件\n12月15日 日结余库存：25"),
    "J": ("12月16日｜销量 0 件\n12月16日 日结余库存：无记录（维持 25）"),
    "K": ("12月17日｜销量 0 件\n12月17日 日结余库存：25"),
    "L": ("12月18日｜销量 0 件\n12月18日 日结余库存：25"),
    "M": ("12月19日｜销量 1 件 / 均价 212.43 MXN\n12月19日 日结余库存：25"),
    "N": ("12月20日｜销量 0 件\n12月20日 日结余库存：24"),
    "O": ("12月21日｜销量 0 件\n12月21日 日结余库存：24"),
    "P": ("12月22日｜销量 0 件\n12月22日 日结余库存：24"),
}
for col, txt in notes.items():
    c = ws.cell(row=ins, column=openpyxl.utils.column_index_from_string(col))
    cm = Comment(txt, author)
    cm.width = 230
    cm.height = 70
    c.comment = cm
cq = ws.cell(row=ins, column=17)
cm = Comment("当前总库存 24 件（FULL）\n口径：12月18日 日结余库存 25 − 12/19~12/22 新增销量 1", author)
cm.width = 260
cm.height = 70
cq.comment = cm

tot = ins + 12
odd = [r for r in range(3, ins + 11, 2)]
for c in range(4, 18):
    L = openpyxl.utils.get_column_letter(c)
    ws.cell(row=tot, column=c).value = "=SUM(" + ",".join(f"{L}{r}" for r in odd) + ")"

wp = tot + 1
for c in range(4, 17):
    num = den = 0.0
    for r in odd:
        q = ws.cell(row=r, column=c).value
        p = ws.cell(row=r + 1, column=c).value
        if isinstance(q, (int, float)) and isinstance(p, (int, float)) and q:
            num += q * p
            den += q
    ws.cell(row=wp, column=c).value = round(num / den, 2) if den else None

wb.save(out)
print("saved", out, os.path.getsize(out))

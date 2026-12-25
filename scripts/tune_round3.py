# -*- coding: utf-8 -*-
import os, csv, shutil, datetime, io
import openpyxl
from openpyxl.styles import Border, Side, PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import FormulaRule
from openpyxl.formatting.formatting import ConditionalFormattingList
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import AnchorMarker, OneCellAnchor
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.marker import Marker
from openpyxl.chart.axis import ChartLines
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.data_source import StrRef

BASE = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6"
tgt = r"C:\Users\Administrator\WPS Cloud\WPSDrive\1534933598\WPS云盘\自检表格_备份_20261218_1435.xlsx"
temp = os.path.join(BASE, "temp")
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
shutil.copy2(tgt, os.path.join(temp, f"自检表格_三轮优化前_{stamp}.xlsx"))

price = {}
with open(os.path.join(BASE, "output", "蓝鲸BI_折扣价原价_全量_20261224.csv"), "r", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        price[row["sku"].strip()] = (float(row["discount_price"]), float(row["original_price"]))
print("价格源SKU数:", len(price))

wb = openpyxl.load_workbook(tgt)
ws = wb["Sheet1"]
sku_rows = list(range(3, 56, 2))
MED = Side(style="medium", color="FF1F4E79")
THIN = Side(style="thin", color="FFBFBFBF")
PX = 9525

# ---- 1. 主图贴合单元格 ----
imgs = []
for im in ws._images:
    b = im._data()
    if hasattr(b, "read"):
        b.seek(0)
        raw = b.read()
    else:
        raw = b
    imgs.append((im.anchor._from.row, raw))
ws._images = []
for row0, data in imgs:
    ni = XLImage(io.BytesIO(data))
    ni.width, ni.height = 44, 44
    ni.anchor = OneCellAnchor(_from=AnchorMarker(col=0, row=row0, colOff=19 * PX, rowOff=2 * PX),
                              ext=XDRPositiveSize2D(44 * PX, 44 * PX))
    ws.add_image(ni)
print("图片重建:", len(ws._images))

# ---- 2. 行高收紧 ----
for r in sku_rows:
    ws.row_dimensions[r].height = 32
    ws.row_dimensions[r + 1].height = 16

# ---- 3. 活动价 / 原价 ----
for col, title, color in [(18, "活动价\n(折扣价 MXN)", "FF0070C0"), (19, "原价\n(MXN)", "FF808080")]:
    h = ws.cell(1, col)
    h.value = title
    h.font = Font(name="微软雅黑", sz=9, b=True, color="FFFFFFFF")
    h.fill = PatternFill("solid", fgColor="FF1F4E79")
    h.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    h.border = Border(left=MED, right=MED, top=MED, bottom=MED)
    h2 = ws.cell(2, col)
    h2.fill = PatternFill("solid", fgColor="FF1F4E79")
    h2.border = Border(left=MED, right=MED, top=MED, bottom=MED)
    ws.merge_cells(start_row=1, start_column=col, end_row=2, end_column=col)
    ws.column_dimensions[get_column_letter(col)].width = 12

miss = []
for i, r in enumerate(sku_rows):
    sku = str(ws.cell(r, 2).value).strip()
    v = price.get(sku)
    ws.merge_cells(start_row=r, start_column=18, end_row=r + 1, end_column=18)
    ws.merge_cells(start_row=r, start_column=19, end_row=r + 1, end_column=19)
    for col, idx, color in [(18, 0, "FF0070C0"), (19, 1, "FF808080")]:
        c = ws.cell(r, col)
        if v:
            c.value = v[idx]
            c.number_format = "0.00"
        else:
            c.value = "—"
            c.number_format = "General"
        c.font = Font(name="微软雅黑", sz=9, b=(col == 18), color=color)
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = Border(left=MED, right=MED, top=MED if i == 0 else THIN,
                          bottom=MED if i == len(sku_rows) - 1 else THIN)
    if not v:
        miss.append(sku)
print("无价格SKU:", miss)

# ---- 4. 连续3格及以上无单才标红 ----
ws.conditional_formatting = ConditionalFormattingList()
f3 = ('AND(MOD(ROW(D3),2)=1,D3="",OR(IFERROR(COUNTBLANK(OFFSET(D3,0,-2,1,3)),0)=3,'
      'IFERROR(COUNTBLANK(OFFSET(D3,0,-1,1,3)),0)=3,IFERROR(COUNTBLANK(OFFSET(D3,0,0,1,3)),0)=3))')
ws.conditional_formatting.add("D3:P55", FormulaRule(formula=[f3],
                                                    fill=PatternFill("solid", fgColor="00FFC7CE"),
                                                    font=Font(color="009C0006"), stopIfTrue=False))
ws.conditional_formatting.add("Q3:Q55", FormulaRule(formula=['AND(MOD(ROW(Q3),2)=1,Q3>=1,Q3<=10)'],
                                                    fill=PatternFill("solid", fgColor="00FFEB9C"), stopIfTrue=False))

RED_F = PatternFill("solid", fgColor="FFFFC7CE")
RED_T = Font(name="微软雅黑", sz=10, b=True, color="FF9C0006")
hits = 0
for r in sku_rows:
    blank = [ws.cell(r, c).value in (None, "") for c in range(4, 17)]
    for i, isb in enumerate(blank):
        if not isb:
            continue
        seg, j = 1, i - 1
        while j >= 0 and blank[j]:
            seg += 1; j -= 1
        j = i + 1
        while j < len(blank) and blank[j]:
            seg += 1; j += 1
        if seg >= 3:
            cell = ws.cell(r, 4 + i)
            cell.fill = RED_F
            cell.font = RED_T
            hits += 1
print("静态标红格数:", hits)

# ---- 5. 折线图重建 ----
td, cg = wb["趋势数据"], wb["趋势图"]
cg._charts = []


def make_chart(r1, r2, title, height=9.2, width=30):
    ch = LineChart()
    ch.title = title
    ch.style = 12
    ch.add_data(Reference(td, min_col=3, max_col=15, min_row=r1, max_row=r2),
                titles_from_data=False, from_rows=True)
    for i, s in enumerate(ch.series):
        s.tx = SeriesLabel(strRef=StrRef(f"'趋势数据'!$A${r1 + i}"))
        s.smooth = False
        s.marker = Marker(symbol="circle", size=5)
        s.graphicalProperties.line.width = 21000
    ch.set_categories(Reference(td, min_col=3, max_col=15, min_row=1, max_row=1))
    ch.y_axis.title = "销量(件)"
    ch.x_axis.title = "日期"
    ch.y_axis.majorGridlines = ChartLines()
    ch.height, ch.width = height, width
    ch.display_blanks = "zero"
    return ch


for pos, ch in [
    ("A1", make_chart(32, 34, "总体销量趋势：FULL / 本地 / 合计")),
    ("A22", make_chart(2, 8, "SKU 趋势 1/4")),
    ("A43", make_chart(9, 15, "SKU 趋势 2/4")),
    ("A64", make_chart(16, 22, "SKU 趋势 3/4")),
    ("A85", make_chart(23, 28, "SKU 趋势 4/4（本地 REMOTE）")),
]:
    cg.add_chart(ch, pos)

wb.save(tgt)
print("SAVED", tgt, os.path.getsize(tgt))

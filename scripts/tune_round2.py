# -*- coding: utf-8 -*-
import os, datetime, glob, openpyxl
from openpyxl.styles import Border, Side, PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import FormulaRule
from openpyxl.formatting.formatting import ConditionalFormattingList
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.marker import Marker
from openpyxl.chart.axis import ChartLines

tgt = r"C:\Users\Administrator\WPS Cloud\WPSDrive\1534933598\WPS云盘\自检表格_备份_20261218_1435.xlsx"
temp = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\temp"
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
import shutil
shutil.copy2(tgt, os.path.join(temp, f"自检表格_二轮优化前_{stamp}.xlsx"))

wb = openpyxl.load_workbook(tgt)
ws = wb["Sheet1"]
sku_rows = [r for r in range(3, 56, 2)]
assert len(sku_rows) == 27

MED = Side(style="medium", color="FF1F4E79")

# ---------- 1. 无单单元格：0 置空 + 仅销量行空白标红 ----------
for r in sku_rows:
    for c in range(4, 17):
        cell = ws.cell(row=r, column=c)
        if cell.value == 0:
            cell.value = None

ws.conditional_formatting = ConditionalFormattingList()
ws.conditional_formatting.add(
    "D3:P55",
    FormulaRule(formula=['AND(MOD(ROW(D3),2)=1,D3="")'],
                fill=PatternFill("solid", fgColor="00FFC7CE"),
                font=Font(color="009C0006"), stopIfTrue=False))
ws.conditional_formatting.add(
    "Q3:Q55",
    FormulaRule(formula=['AND(MOD(ROW(Q3),2)=1,Q3>=1,Q3<=10)'],
                fill=PatternFill("solid", fgColor="00FFEB9C"), stopIfTrue=False))

# ---------- 2. 行高：数量高、价格窄 ----------
for r in sku_rows:
    ws.row_dimensions[r].height = 34
    ws.row_dimensions[r + 1].height = 17

# ---------- 3. 库存列拆开：上行库存、下行当前价格 ----------
old_merges = [str(m) for m in ws.merged_cells.ranges if m.min_col == 17]
for m in old_merges:
    try:
        ws.unmerge_cells(m)
    except Exception:
        pass

for r in sku_rows:
    up, dn = ws.cell(row=r, column=17), ws.cell(row=r + 1, column=17)
    up.alignment = Alignment(horizontal="center", vertical="center")
    up.border = Border(left=MED, right=MED, top=MED if r == 3 else None, bottom=Side(style="thin", color="FFBFBFBF"))
    dn.value = f'=IFERROR(LOOKUP(2,1/(D{r+1}:P{r+1}<>""),D{r+1}:P{r+1}),"")'
    dn.number_format = "0.00"
    dn.font = Font(name="微软雅黑", sz=9, b=True, color="FF1F4E79")
    dn.fill = PatternFill("solid", fgColor="FFF2F7FC") if (sku_rows.index(r) % 2 == 1) else PatternFill(fill_type=None)
    dn.alignment = Alignment(horizontal="center", vertical="center")
    dn.border = Border(left=MED, right=MED, top=Side(style="thin", color="FFBFBFBF"), bottom=MED)

ws.cell(row=1, column=17).value = "当前总库存\n当前价格"

# ---------- 4. 重建折线图（空值按 0 显示，保持曲线连续） ----------
td = wb["趋势数据"]
cg = wb["趋势图"]
cg._charts = []


def make_chart(r1, r2, cat_row, title, height=9.5, width=31):
    ch = LineChart()
    ch.title = title
    ch.style = 12
    data = Reference(td, min_col=1, max_col=15, min_row=r1, max_row=r2)
    ch.add_data(data, titles_from_data=True, from_rows=True)
    cats = Reference(td, min_col=3, max_col=15, min_row=cat_row, max_row=cat_row)
    ch.set_categories(cats)
    ch.y_axis.title = "销量(件)"
    ch.x_axis.title = "日期"
    ch.height = height
    ch.width = width
    ch.y_axis.majorGridlines = ChartLines()
    ch.display_blanks = "zero"
    for s in ch.series:
        s.smooth = False
        s.marker = Marker(symbol="circle", size=6)
        s.graphicalProperties.line.width = 22000
    return ch


for pos, ch in [
    ("A1", make_chart(32, 34, 31, "总体销量趋势：FULL / 本地 / 合计")),
    ("A24", make_chart(2, 8, 1, "SKU 销量趋势 1/4：CJC-A369A 等 7 个品")),
    ("A47", make_chart(9, 15, 1, "SKU 销量趋势 2/4：XZR-M5088M 等 7 个品")),
    ("A70", make_chart(16, 22, 1, "SKU 销量趋势 3/4：ZX-A1183A 等 7 个品")),
    ("A93", make_chart(23, 28, 1, "SKU 销量趋势 4/4：本地(REMOTE) 五个品")),
]:
    cg.add_chart(ch, pos)

wb.save(tgt)
print("SAVED", tgt)

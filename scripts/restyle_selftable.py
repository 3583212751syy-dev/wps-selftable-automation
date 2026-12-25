# -*- coding: utf-8 -*-
import os, datetime, openpyxl
from openpyxl.styles import Border, Side, PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule
from openpyxl.formatting.formatting import ConditionalFormattingList
from openpyxl.comments import Comment
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.marker import Marker
from openpyxl.chart.axis import ChartLines

src = r"C:\Users\Administrator\WPS Cloud\WPSDrive\1534933598\WPS云盘\自检表格_备份_20261218_1435.xlsx"
d = os.path.dirname(src)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
dst = os.path.join(d, f"自检表格_版式优化_{stamp}.xlsx")

wb = openpyxl.load_workbook(src)
ws = wb["Sheet1"]
sku_rows = list(range(3, 56, 2))
full_rows = [r for r in sku_rows if r <= 45]
local_rows = [r for r in sku_rows if r >= 47]
assert len(sku_rows) == 27 and len(full_rows) == 22 and len(local_rows) == 5

MED = Side(style="medium", color="FF1F4E79")
MED2 = Side(style="medium", color="FF8EA9DB")
THIN = Side(style="thin", color="FFBFBFBF")

# ---------- 1. 合计区改造（57~60 四行） ----------
for m in ["A57:A58", "B57:B58", "C57:C58", "Q57:Q58"]:
    try:
        ws.unmerge_cells(m)
    except Exception:
        pass
saved = {}
for c in ws[58]:
    if c.comment:
        saved[c.column] = (c.comment.text, c.comment.author)
for r in range(57, 61):
    for c in range(1, 18):
        cell = ws.cell(row=r, column=c)
        cell.value = None
        cell.comment = None


def sform(rows, col):
    return "=SUM(" + ",".join(f"{col}{r}" for r in rows) + ")"


blocks = [
    (57, full_rows, "FULL 合计", "FULL"),
    (58, local_rows, "本地(REMOTE) 合计", "REMOTE"),
]
for r, rows, label, typ in blocks:
    for ci in range(4, 18):
        col = get_column_letter(ci)
        ws.cell(row=r, column=ci).value = sform(rows, col)
    ws.cell(row=r, column=2).value = label
    ws.cell(row=r, column=3).value = typ

for ci in range(4, 18):
    col = get_column_letter(ci)
    ws.cell(row=59, column=ci).value = f"={col}57+{col}58"
ws.cell(row=59, column=2).value = "总销量 (FULL + 本地)"
ws.cell(row=59, column=3).value = "合计"

for ci in range(4, 17):
    col = get_column_letter(ci)
    terms = "+".join(f"{col}{r}*{col}{r+1}" for r in sku_rows)
    ws.cell(row=60, column=ci).value = f'=IFERROR(({terms})/{col}59,"")'
ws.cell(row=60, column=2).value = "整体加权均价 (MXN)"
ws.cell(row=60, column=3).value = "—"
ws.cell(row=60, column=17).value = "—"

# 四行各自独立显示标签，不做整列合并

styles = {57: ("FFDDEBF7", "FF1F3864"), 58: ("FFFCE4D6", "FF833C0B"),
          59: ("FF1F4E79", "FFFFFFFF"), 60: ("FFFFF2CC", "FF7F6000")}
for r, (bg, fc) in styles.items():
    for c in range(1, 18):
        cell = ws.cell(row=r, column=c)
        cell.fill = PatternFill("solid", fgColor=bg)
        cell.font = Font(name=cell.font.name or "微软雅黑", sz=11, b=True, color=fc)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(
            left=MED if c in (1, 17) else THIN, right=MED if c in (1, 17) else THIN,
            top=MED if r == 57 else THIN, bottom=MED if r == 60 else THIN)
    ws.row_dimensions[r].height = 30
for c in range(4, 18):
    ws.cell(row=57, column=c).number_format = "0"
    ws.cell(row=58, column=c).number_format = "0"
    ws.cell(row=59, column=c).number_format = "0"
    if c != 17:
        ws.cell(row=60, column=c).number_format = "0.00"
for col, info in saved.items():
    ws.cell(row=60, column=col).comment = Comment(info[0], info[1] or "Marvis")

# ---------- 2. SKU 分组：外框 + 交替底纹 ----------
for i, r in enumerate(sku_rows):
    for rr in (r, r + 1):
        for c in range(1, 18):
            cell = ws.cell(row=rr, column=c)
            b = cell.border
            cell.border = Border(
                left=MED if c == 1 else b.left,
                right=MED if c == 17 else b.right,
                top=MED if rr == r else b.top,
                bottom=MED if rr == r + 1 else b.bottom)
        for c in range(4, 17):
            cell = ws.cell(row=rr, column=c)
            cell.fill = PatternFill("solid", fgColor="FFF2F7FC") if i % 2 == 1 else PatternFill(fill_type=None)
    ws.cell(row=r, column=2).alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    # 类型列配色强化：FULL 深绿字，REMOTE 深橙字
    typ_cell = ws.cell(row=r, column=3)
    is_full = r <= 45
    typ_cell.fill = PatternFill("solid", fgColor="FFE2EFDA" if is_full else "FFFCE4D6")
    typ_cell.font = Font(name=typ_cell.font.name or "微软雅黑", sz=10,
                         b=True, color="FF375623" if is_full else "FFC55A11")
    typ_cell.alignment = Alignment(horizontal="center", vertical="center")

# ---------- 3. 表头强化 ----------
for c in range(1, 18):
    cell = ws.cell(row=1, column=c)
    cell.fill = PatternFill("solid", fgColor="FF1F4E79")
    cell.font = Font(name=cell.font.name or "微软雅黑", sz=10.5, b=True, color="FFFFFFFF")
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = Border(left=MED2, right=MED2, top=MED2, bottom=MED2)
ws.row_dimensions[1].height = 34

# ---------- 4. 条件格式范围收敛到 SKU 区 ----------
ws.conditional_formatting = ConditionalFormattingList()
ws.conditional_formatting.add("D3:P55", CellIsRule(operator="equal", formula=["0"],
    fill=PatternFill("solid", fgColor="00FFC7CE"), font=Font(color="009C0006")))
ws.conditional_formatting.add("Q3:Q55", CellIsRule(operator="between", formula=["1", "10"],
    fill=PatternFill("solid", fgColor="00FFEB9C")))

# ---------- 5. 趋势数据 sheet ----------
td = wb.create_sheet("趋势数据")
labels = [str(ws.cell(row=1, column=c).value).replace("\n", " ") for c in range(4, 17)]
HDR = "FF1F4E79"


def put_header(row, first, second=None):
    td.cell(row=row, column=1).value = first
    if second is not None:
        td.cell(row=row, column=2).value = second
    for j, lab in enumerate(labels):
        td.cell(row=row, column=3 + j).value = lab
    for c in range(1, 16):
        cell = td.cell(row=row, column=c)
        cell.fill = PatternFill("solid", fgColor=HDR)
        cell.font = Font(name="微软雅黑", sz=10, b=True, color="FFFFFFFF")
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(left=Side("thin", color="FFFFFFFF"), right=Side("thin", color="FFFFFFFF"),
                             top=Side("thin", color="FFFFFFFF"), bottom=Side("thin", color="FFFFFFFF"))


put_header(1, "SKU", "类型")
for i, r in enumerate(sku_rows):
    row = 2 + i
    td.cell(row=row, column=1).value = f"=Sheet1!B{r}"
    td.cell(row=row, column=2).value = f"=Sheet1!C{r}"
    for j in range(13):
        td.cell(row=row, column=3 + j).value = f"=Sheet1!{get_column_letter(4 + j)}{r}"
    for c in range(1, 16):
        cell = td.cell(row=row, column=c)
        cell.font = Font(name="微软雅黑", sz=10)
        cell.alignment = Alignment(horizontal="center", vertical="center")

# 汇总块
put_header(31, "汇总")
summ = [(32, 57, "FULL 合计"), (33, 58, "本地(REMOTE)"), (34, 59, "总销量")]
for row, sr, name in summ:
    td.cell(row=row, column=1).value = name
    for j in range(13):
        col = get_column_letter(4 + j)
        td.cell(row=row, column=3 + j).value = f"=Sheet1!{col}{sr}"
    for c in range(1, 16):
        cell = td.cell(row=row, column=c)
        cell.font = Font(name="微软雅黑", sz=10, b=(row == 34))
        cell.alignment = Alignment(horizontal="center", vertical="center")

# 均价块
put_header(37, "SKU 均价", "类型")
for i, r in enumerate(sku_rows):
    row = 38 + i
    td.cell(row=row, column=1).value = f"=Sheet1!B{r}"
    td.cell(row=row, column=2).value = f"=Sheet1!C{r}"
    for j in range(13):
        col = get_column_letter(4 + j)
        td.cell(row=row, column=3 + j).value = f"=Sheet1!{col}{r + 1}"
    for c in range(1, 16):
        cell = td.cell(row=row, column=c)
        cell.font = Font(name="微软雅黑", sz=10)
        cell.alignment = Alignment(horizontal="center", vertical="center")
        if c >= 3:
            cell.number_format = "0.00"

td.column_dimensions["A"].width = 22
td.column_dimensions["B"].width = 9
for j in range(13):
    td.column_dimensions[get_column_letter(3 + j)].width = 13
td.freeze_panes = "C2"

# ---------- 6. 趋势图 sheet ----------
cg = wb.create_sheet("趋势图")


def make_chart(r1, r2, cat_row, title, height=9.5, width=31):
    ch = LineChart()
    ch.title = title
    ch.style = 12
    data = Reference(td, min_col=1, max_col=15, min_row=r1, max_row=r2)
    ch.add_data(data, titles_from_data=True, from_rows=True)
    cats = Reference(td, min_col=3, max_col=15, min_row=cat_row, max_row=cat_row)
    ch.set_categories(cats)
    ch.y_axis.title = "销量(件)" if cat_row in (1, 31) else "销量(件)"
    ch.x_axis.title = "日期"
    ch.height = height
    ch.width = width
    ch.y_axis.majorGridlines = ChartLines()
    ch.x_axis.tickLblSkip = 1
    ch.x_axis.tickMarkSkip = 1
    for s in ch.series:
        s.smooth = False
        s.marker = Marker(symbol="circle", size=6)
        s.graphicalProperties.line.width = 22000
    return ch


charts = [
    ("A1", make_chart(32, 34, 31, "总体销量趋势：FULL / 本地 / 合计")),
    ("A24", make_chart(2, 8, 1, "SKU 销量趋势 1/4：CJC-A369A ~ XZR-M5083M")),
    ("A47", make_chart(9, 15, 1, "SKU 销量趋势 2/4：XZR-M5088M ~ ZW-A878A")),
    ("A70", make_chart(16, 22, 1, "SKU 销量趋势 3/4：ZX-A1183A ~ ZW-A602A")),
    ("A93", make_chart(23, 28, 1, "SKU 销量趋势 4/4：本地(REMOTE) 五个品")),
]
for pos, ch in charts:
    cg.add_chart(ch, pos)
cg.sheet_view.showGridLines = False
cg["A21"] = "说明：类别轴 12.1-12.10 为合并统计段，其余为单日；数据源为「趋势数据」表，随主表每日更新自动联动。"

wb.active = wb.sheetnames.index("Sheet1")
wb.save(dst)
print("SAVED", dst)
print("sheets", wb.sheetnames, "charts", len(cg._charts), "images", len(ws._images))

# -*- coding: utf-8 -*-
import os, shutil, datetime
import openpyxl
from openpyxl.styles import Border, Side, PatternFill, Font, Alignment

tgt = r"C:\Users\Administrator\WPS Cloud\WPSDrive\1534933598\WPS云盘\自检表格_备份_20261218_1435.xlsx"
temp = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\temp"
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
shutil.copy2(tgt, os.path.join(temp, f"自检表格_合并价格列前_{stamp}.xlsx"))

wb = openpyxl.load_workbook(tgt)
ws = wb["Sheet1"]
sku_rows = list(range(3, 56, 2))
MED = Side(style="medium", color="FF1F4E79")
THIN = Side(style="thin", color="FFBFBFBF")

# 先取出现有 S 列（原价）值，再删列
orig = {r: ws.cell(r, 19).value for r in sku_rows}
disc = {r: ws.cell(r, 18).value for r in sku_rows}

# 拆掉 S 列所有合并，再删列
for m in [str(m) for m in ws.merged_cells.ranges if m.min_col == 19]:
    ws.unmerge_cells(m)
ws.delete_cols(19, 1)

# 拆掉 R 列 SKU 区的两行合并，做成上下两行
for m in [str(m) for m in ws.merged_cells.ranges if m.min_col == 18 and m.min_row >= 3]:
    ws.unmerge_cells(m)

for i, r in enumerate(sku_rows):
    up, dn = ws.cell(r, 18), ws.cell(r + 1, 18)
    up.value = disc[r]
    up.number_format = "0.00" if isinstance(disc[r], (int, float)) else "General"
    up.font = Font(name="微软雅黑", sz=10, b=True, color="FF0070C0")
    up.fill = PatternFill("solid", fgColor="FFEAF3FA")
    up.alignment = Alignment(horizontal="center", vertical="center")
    up.border = Border(left=MED, right=MED, top=MED if i == 0 else THIN, bottom=THIN)

    dn.value = orig[r]
    dn.number_format = "0.00" if isinstance(orig[r], (int, float)) else "General"
    dn.font = Font(name="微软雅黑", sz=9, color="FF9C5700")
    dn.fill = PatternFill("solid", fgColor="FFFFF7E6")
    dn.alignment = Alignment(horizontal="center", vertical="center")
    dn.border = Border(left=MED, right=MED, top=THIN, bottom=MED if i == len(sku_rows) - 1 else THIN)

h = ws.cell(1, 18)
h.value = "活动价(最低)\n原价(MXN)"
h.font = Font(name="微软雅黑", sz=9, b=True, color="FFFFFFFF")
h.fill = PatternFill("solid", fgColor="FF1F4E79")
h.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
h.border = Border(left=MED, right=MED, top=MED, bottom=MED)
ws.cell(2, 18).fill = PatternFill("solid", fgColor="FF1F4E79")
ws.cell(2, 18).border = Border(left=MED, right=MED, top=MED, bottom=MED)
if not [m for m in ws.merged_cells.ranges if str(m) == "R1:R2"]:
    ws.merge_cells("R1:R2")
ws.column_dimensions["R"].width = 13

wb.save(tgt)
print("SAVED", os.path.getsize(tgt), "max_col", ws.max_column)

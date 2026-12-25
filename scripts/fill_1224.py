# -*- coding: utf-8 -*-
import openpyxl, csv, os, shutil, datetime
from copy import copy
from openpyxl.comments import Comment
from openpyxl.styles import PatternFill, Font
from openpyxl.formatting.rule import CellIsRule

BASE = r"C:\Users\Administrator\WPS Cloud\WPSDrive\1534933598\WPS云盘"
SRC = os.path.join(BASE, "自检表格_备份_20261218_1435.xlsx")
TMP = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\temp"
OUT = os.path.join(TMP, "自检表格_补数到1222.xlsx")
CSVP = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\output\蓝鲸BI_全量SKU日明细_20261217-20261222.csv"

DATES = ["2026-12-17","2026-12-18","2026-12-19","2026-12-20","2026-12-21","2026-12-22"]
LABELS = ["12月17日","12月18日","12月19日","12月20日","12月21日","12月22日"]

rows = list(csv.DictReader(open(CSVP, encoding="utf-8-sig")))
def fnum(v):
    if v is None: return None
    v = str(v).strip()
    if v in ("", "None"): return None
    try: return float(v)
    except: return None
DATA = {}
for r in rows:
    DATA[(r["日期"], r["SKU"])] = r

def get(d, sku, f):
    r = DATA.get((d, sku))
    return fnum(r[f]) if r else None

shutil.copy2(SRC, OUT)
wb = openpyxl.load_workbook(OUT)
ws = wb["Sheet1"]

# ---------- 记录插入前关键信息 ----------
old_stock = {}
for r in range(3, 54, 2):
    old_stock[r] = ws.cell(row=r, column=11).value
    cum = ws.cell(row=r, column=11).comment.text if ws.cell(row=r, column=11).comment else None
    old_stock.setdefault("cmt", {})[r] = cum
stock_cmt = old_stock.get("cmt", {})
old_stock_val = {r: old_stock[r] for r in range(3, 54, 2)}

skus = [ws.cell(row=r, column=2).value for r in range(3, 54, 2)]

# 表头 & 样式模板
hdr = ws["J1"]
num_style_up = copy(ws["J3"]._style)
num_style_dn = copy(ws["J4"]._style)
sum_style = copy(ws["J55"]._style)
avg_style = copy(ws["J56"]._style)
hdr_style = copy(ws["J1"]._style)

# ---------- 插入 6 列 ----------
ws.insert_cols(11, 6)

# 修复合并单元格：原 K 列(11) 相关合并 -> Q 列(17)
from openpyxl.worksheet.cell_range import CellRange
rngs = ws.merged_cells.ranges
for m in list(rngs):
    if m.min_col == 11 and m.max_col == 11:
        rngs.remove(m)
        rngs.add(CellRange(min_col=17, max_col=17, min_row=m.min_row, max_row=m.max_row))
# 新列 K~P 表头两行合并
for c in range(11, 17):
    rngs.add(CellRange(min_col=c, max_col=c, min_row=1, max_row=2))
# 清理合并区域内非左上单元格
for m in list(rngs):
    if m.min_col == m.max_col and m.max_row > m.min_row:
        for r in range(m.min_row + 1, m.max_row + 1):
            ws._cells.pop((r, m.min_col), None)

# 表头
for i, lab in enumerate(LABELS):
    c = 11 + i
    cell = ws.cell(row=1, column=c, value=f"{lab}\n销量 / 均价")
    cell._style = copy(hdr_style)
    ws.column_dimensions[openpyxl.utils.get_column_letter(c)].width = 13

# ---------- 主数据 ----------
GREEN = "00008000"; RED = "00C00000"; GRAY = "00808080"
written = {}
for idx, sku in enumerate(skus):
    r_up = 3 + idx * 2
    r_dn = r_up + 1
    prev_price = None
    # 历史有效均价（D..J）
    for c in range(4, 11):
        v = ws.cell(row=r_dn, column=c).value
        if isinstance(v, (int, float)):
            prev_price = float(v)
    for i, d in enumerate(DATES):
        c = 11 + i
        q = get(d, sku, "商品分析销售数量")
        qty = int(q) if q else 0
        price = get(d, sku, "平均售价(MXN)")
        # 销量
        cu = ws.cell(row=r_up, column=c, value=qty)
        cu._style = copy(num_style_up)
        # 均价
        if qty > 0 and price is not None:
            cd = ws.cell(row=r_dn, column=c, value=round(price, 2))
            cd._style = copy(num_style_dn)
            if prev_price is None:
                color = GRAY
            elif price > prev_price + 1e-9:
                color = GREEN
            elif price < prev_price - 1e-9:
                color = RED
            else:
                color = GRAY
            cd.font = Font(name=cd.font.name, sz=9, color=color)
            prev_price = price
        else:
            cd = ws.cell(row=r_dn, column=c, value=None)
            cd._style = copy(num_style_dn)
        # 批注
        stock_day = get(d, sku, "日结余库存")
        sd = f"{int(stock_day)}" if stock_day is not None else "无记录"
        txt = f"{LABELS[i]}｜销量 {qty} 件\n{LABELS[i]} 日结余库存：{sd}"
        cu.comment = Comment(txt, "Marvis", width=200, height=60)
        written[(sku, d)] = qty

# ---------- 当前总库存(Q) ----------
for idx, sku in enumerate(skus):
    r = 3 + idx * 2
    old = old_stock_val.get(r)
    if old is None:
        continue
    delta = sum(written.get((sku, d), 0) for d in ["2026-12-19","2026-12-20","2026-12-21","2026-12-22"])
    new = old - delta
    cell = ws.cell(row=r, column=17, value=new)
    cell._style = copy(ws.cell(row=r, column=4)._style) if False else cell._style
    cell.comment = Comment(
        f"库存口径：2026-12-18 时点可用库存 {old}（已含 12-18 及之前全部销量）\n"
        f"本列 = {old} − 12/19~12/22 新增销量 {delta} = {new}\n"
        f"BI 库存管理页当前实时值仅作参考", "Marvis", width=240, height=80)
    cell.number_format = '[=0]"售罄";0'

# ---------- 合计行 55 / 56 ----------
for c in range(11, 17):
    col = openpyxl.utils.get_column_letter(c)
    f = "=SUM(" + ",".join(f"{col}{r}" for r in range(3, 54, 2)) + ")"
    cell = ws.cell(row=55, column=c, value=f)
    cell._style = copy(sum_style)
col = "Q"
cell = ws.cell(row=55, column=17, value="=SUM(" + ",".join(f"Q{r}" for r in range(3, 54, 2)) + ")")
cell._style = copy(sum_style)

for c in range(11, 17):
    i = c - 11
    d = DATES[i]
    tot_q = sum(written.get((sku, d), 0) for sku in skus)
    tot_amt = 0.0
    for sku in skus:
        p = get(d, sku, "平均售价(MXN)")
        q = written.get((sku, d), 0)
        if q and p:
            tot_amt += q * p
    val = round(tot_amt / tot_q, 2) if tot_q else None
    cell = ws.cell(row=56, column=c, value=val)
    cell._style = copy(avg_style)

# ---------- 条件格式重建 ----------
ws.conditional_formatting._cf_rules.clear()
red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
red_font = Font(color="9C0006")
yellow_fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
rng_sales = f"D3:P55"
ws.conditional_formatting.add(rng_sales, CellIsRule(operator="equal", formula=["0"], fill=red_fill, font=red_font))
ws.conditional_formatting.add("Q3:Q55", CellIsRule(operator="between", formula=["1","10"], fill=yellow_fill))

# ---------- 广告费 sheet ----------
wa = wb["广告费"]
a_skus = [wa.cell(row=r, column=1).value for r in range(2, 37)]
a_hdr_style = copy(wa["B1"]._style)
a_data_style = copy(wa["B2"]._style)
wa.insert_cols(5, 6)
for i, lab in enumerate(LABELS):
    c = 5 + i
    cell = wa.cell(row=1, column=c, value=lab)
    cell._style = copy(a_hdr_style)
    wa.column_dimensions[openpyxl.utils.get_column_letter(c)].width = 12
wa.cell(row=1, column=11, value="九日合计")
wa.cell(row=1, column=11)._style = copy(a_hdr_style)
wa.cell(row=1, column=12, value="当前可用库存(12-24)")
wa.cell(row=1, column=12)._style = copy(a_hdr_style)
wa.column_dimensions["L"].width = 20
for idx, sku in enumerate(a_skus):
    r = 2 + idx
    for i, d in enumerate(DATES):
        c = 5 + i
        v = get(d, sku, "广告花费(MXN)")
        cell = wa.cell(row=r, column=c, value=round(v, 2) if v else 0.0)
        cell._style = copy(a_data_style)
    cell = wa.cell(row=r, column=11, value=f"=ROUND(SUM(B{r}:J{r}),2)")
    cell._style = copy(wa.cell(row=r, column=11)._style)
    cell.number_format = "0.00"
for c in range(2, 13):
    col = openpyxl.utils.get_column_letter(c)
    cell = wa.cell(row=37, column=c, value=f"=ROUND(SUM({col}2:{col}36),2)")
    cell._style = copy(wa.cell(row=37, column=c)._style)

# ---------- 退货 sheet 重建 ----------
wr = wb["退货"]
date_fmt = wr["A2"].number_format
detail_style = [copy(wr.cell(row=2, column=c)._style) for c in range(1, 7)]
sum_style_r = [copy(wr.cell(row=4, column=c)._style) for c in range(1, 7)]
total_style_r = [copy(wr.cell(row=7, column=c)._style) for c in range(1, 7)]
for r in range(2, wr.max_row + 1):
    for c in range(1, 7):
        wr.cell(row=r, column=c, value=None)

ret_rows = []
for d in DATES:
    day_total = [0, 0, 0.0]
    for r in rows:
        if r["日期"] != d:
            continue
        n = fnum(r["退货单数"])
        if not n:
            continue
        amt = fnum(r["退款金额(MXN)"]) or 0.0
        ret_rows.append(("detail", d, r["SKU"], int(n), int(fnum(r["退货件数"]) or 0), amt, r["退货状态"] or "retained"))
        day_total[0] += int(n); day_total[1] += int(fnum(r["退货件数"]) or 0); day_total[2] += amt
    ret_rows.append(("daily", d, "全部SKU", day_total[0], day_total[1], round(day_total[2], 2), "—"))

cur = 2
daily_rows = []
for item in ret_rows:
    kind, d, sku, n, qty, amt, st = item
    if kind == "detail":
        y, m, dd = map(int, d.split("-"))
        vals = [datetime.datetime(y, m, dd), sku, n, qty, amt, st]
        styles = detail_style
    else:
        y, m, dd = map(int, d.split("-"))
        vals = [f"{m}月{dd}日合计", sku, n, qty, amt, st]
        styles = sum_style_r
        daily_rows.append(cur)
    for c, v in enumerate(vals, start=1):
        cell = wr.cell(row=cur, column=c, value=v)
        cell._style = copy(styles[c-1])
        if c == 1 and kind == "detail":
            cell.number_format = date_fmt
    cur += 1
# 总计行
tq = "=SUM(" + ",".join(f"C{r}" for r in daily_rows) + ")"
tr = "=SUM(" + ",".join(f"D{r}" for r in daily_rows) + ")"
ta = "=ROUND(SUM(" + ",".join(f"E{r}" for r in daily_rows) + "),2)"
for c, v in enumerate(["六日合计", "全部SKU", tq, tr, ta, "—"], start=1):
    cell = wr.cell(row=cur, column=c, value=v)
    cell._style = copy(total_style_r[c-1])

wb.save(OUT)
print("saved", OUT, os.path.getsize(OUT))

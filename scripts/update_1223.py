# -*- coding: utf-8 -*-
import os, csv, re, copy as cp, shutil, json
from datetime import datetime
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font
from openpyxl.formatting.formatting import ConditionalFormattingList

WS = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6"
temp = os.path.join(WS, "temp"); outdir = os.path.join(WS, "output")
bak = os.path.join(temp, "自检表格_补1223前_20261225_111410.xlsx")
target = r"C:\Users\Administrator\WPS Cloud\WPSDrive\1534933598\WPS云盘\自检表格_备份_20261218_1435.xlsx"
csv_path = os.path.join(outdir, "蓝鲸BI_日明细_20261223.csv")

TS = datetime.now().strftime("%Y%m%d_%H%M%S")

# ---------- 1. 占用检测 ----------
occupied = False
reasons = []
if os.path.exists(os.path.join(os.path.dirname(target), "~$" + os.path.basename(target))):
    occupied = True; reasons.append("存在锁文件")
try:
    import win32com.client as wc
    try:
        app = wc.GetActiveObject("KET.Application")
        for wb_ in app.Workbooks:
            if os.path.normcase(os.path.abspath(wb_.FullName)) == os.path.normcase(os.path.abspath(target)):
                occupied = True; reasons.append("WPS 已打开该工作簿")
    except Exception as e:
        reasons.append("COM 枚举跳过: %s" % type(e).__name__)
except Exception as e:
    reasons.append("win32com 不可用")
print("占用判定:", occupied, reasons)

# ---------- 2. 读取 12/23 数据 ----------
rows = list(csv.DictReader(open(csv_path, encoding="utf-8-sig")))
def num(s):
    s = (s or "").strip()
    return float(s) if s != "" else None
d = {}
for r in rows:
    sku = r["SKU"].strip()
    sales = num(r["订单销售数量"])
    avg = num(r["平均售价(MXN)"])
    stock = num(r["当前可用库存合计"])
    disc = num(r["折扣价(MXN)"]); orig = num(r["原价(MXN)"])
    if avg is not None and avg == 0: avg = None
    ad = num(r["广告花费(MXN)"]) or 0.0
    d[sku] = dict(sales=int(sales) if sales else None, avg=avg,
                  stock=int(stock) if stock is not None else None,
                  disc=disc, orig=orig, ad=ad)
print("日明细 SKU 数:", len(d))

# 额外 8 个 SKU 广告费（Browser 采集，合计 5.89）
extra_ad = {"CQF-157": 0.0, "CYJ-A401A": 0.0, "TYP-240828-DPZVA4": 0.0, "TYP-A622A": 2.49,
            "WYX-A598A": 0.0, "YXY-A482A-1": 2.26, "YXY-A482A-2": 1.14, "ZW-A617A": 0.0}

wb = load_workbook(bak)

# ---------- 3. Sheet1 ----------
ws = wb["Sheet1"]
orig_merges = [str(m) for m in ws.merged_cells.ranges]
snap = {}
for r in range(1, 61):
    for c in (17, 18):
        cell = ws.cell(r, c)
        snap[(r, c)] = (cell.value, cp.copy(cell._style))
for m in orig_merges:
    ws.unmerge_cells(m)

# 旧 Q(17)->R(18), 旧 R(18)->S(19)
for r in range(1, 61):
    for old_c, new_c in ((18, 19), (17, 18)):
        v, st = snap[(r, old_c)]
        t = ws.cell(r, new_c)
        t.value = v
        t._style = cp.copy(st)

# 新列 Q(17)：表头
for rr in (1, 2):
    src = ws.cell(rr, 16)
    t = ws.cell(rr, 17)
    t._style = cp.copy(src._style)
ws.cell(1, 17).value = "12月23日\n销量 / 均价"
ws.cell(2, 17).value = None

# SKU 行映射
sku_rows = {}
for r in range(3, 56):
    if r % 2 == 1:
        v = ws.cell(r, 2).value
        if v:
            sku_rows[str(v).strip()] = r
print("Sheet1 SKU 数:", len(sku_rows))

GREEN, RED, GRAY = "00008000", "00C00000", "00808080"
FILL_RED = PatternFill("solid", fgColor="FFFFC7CE")
FONT_RED = "FF9C0006"

warnings = []
missing = [s for s in sku_rows if s not in d]
if missing: warnings.append("CSV 缺失 SKU: %s" % missing)

for sku, r in sku_rows.items():
    info = d.get(sku, {})
    odd, even = r, r + 1
    # 样式基准取 P 列
    for rr in (odd, even):
        ws.cell(rr, 17)._style = cp.copy(ws.cell(rr, 16)._style)
    ws.cell(odd, 17).value = info.get("sales")
    ws.cell(even, 17).value = info.get("avg")
    ws.cell(even, 17).number_format = "0.00"

# 均价涨跌字体色（含新列）：先验证既有列逻辑
def trend_color(seq):
    """seq: list of (col, value) 依列序；返回每列应得颜色"""
    res = []; last = None
    for _, v in seq:
        if isinstance(v, (int, float)):
            if last is None:
                res.append(GRAY)
            elif v > last + 1e-9:
                res.append(GREEN)
            elif v < last - 1e-9:
                res.append(RED)
            else:
                res.append(GRAY)
            last = v
        else:
            res.append(None)
    return res

mismatch = 0; checked = 0
for sku, r in sku_rows.items():
    even = r + 1
    seq = [(c, ws.cell(even, c).value) for c in range(4, 18)]
    pred = trend_color(seq)
    for (c, v), p in zip(seq, pred):
        if c == 17 or p is None:
            continue
        act = ws.cell(even, c).font.color.rgb if ws.cell(even, c).font.color else None
        if act in (GREEN, RED, GRAY):
            checked += 1
            if str(act)[-6:] != str(p)[-6:]:
                mismatch += 1
print("涨跌色逻辑校验: 比对 %d 格, 不符 %d" % (checked, mismatch))
if mismatch:
    warnings.append("涨跌色逻辑与既有 %d 格不符" % mismatch)

for sku, r in sku_rows.items():
    even = r + 1
    seq = [(c, ws.cell(even, c).value) for c in range(4, 18)]
    col = trend_color(seq)[-1]
    cell = ws.cell(even, 17)
    if col:
        f = cp.copy(cell.font); f.color = Font(color=col).color
        cell.font = f
    if cell.value is None:
        f = cp.copy(cell.font); f.color = Font(color=GRAY).color
        cell.font = f

# 连续 3 天无单标红（仅新列）
red_cells = []
for sku, r in sku_rows.items():
    odd = r
    vals = [ws.cell(odd, c).value for c in range(4, 18)]
    def blank(v): return v is None or v == ""
    base = None
    for c in range(4, 17):
        fg = ws.cell(odd, c).fill.fgColor.rgb if ws.cell(odd, c).fill and ws.cell(odd, c).fill.fgColor else None
        if fg and str(fg)[-6:] != "FFC7CE":
            base = fg; break
    for c in range(4, 17):
        fg = ws.cell(odd, c).fill.fgColor.rgb if ws.cell(odd, c).fill and ws.cell(odd, c).fill.fgColor else None
    if base is None:
        cell = ws.cell(odd, 17); cell.fill = PatternFill(fill_type=None)
    else:
        cell = ws.cell(odd, 17); cell.fill = PatternFill("solid", fgColor=str(base)[-6:])
    if blank(vals[-1]) and len(vals) >= 3 and blank(vals[-2]) and blank(vals[-3]):
        cell = ws.cell(odd, 17)
        cell.fill = cp.copy(FILL_RED)
        f = cp.copy(cell.font); f.color = Font(color=FONT_RED).color
        cell.font = f
        red_cells.append((sku, cell.coordinate))
print("新列标红: %d 个 %s" % (len(red_cells), red_cells))

# 库存 / 价格
chg_stock = []; chg_price = []
for sku, r in sku_rows.items():
    info = d.get(sku, {})
    odd, even = r, r + 1
    old_stock = ws.cell(odd, 18).value
    if info.get("stock") is not None:
        ws.cell(odd, 18).value = info["stock"]
        if old_stock != info["stock"]:
            chg_stock.append((sku, old_stock, info["stock"]))
    old_disc = ws.cell(odd, 19).value; old_orig = ws.cell(even, 19).value
    ws.cell(odd, 19).value = info.get("disc") if info.get("disc") is not None else "—"
    ws.cell(even, 19).value = info.get("orig") if info.get("orig") is not None else "—"
    if (old_disc, old_orig) != (info.get("disc"), info.get("orig")):
        chg_price.append((sku, old_disc, info.get("disc"), old_orig, info.get("orig")))
print("库存变动 %d 项: %s" % (len(chg_stock), chg_stock))
print("价格变动 %d 项: %s" % (len(chg_price), chg_price))

# 合计行 57-60
FULL_ROWS = list(range(3, 46, 2))       # 3..45
REMOTE_ROWS = [47, 49, 51, 53, 55]
def L(c): return chr(64 + c) if c <= 26 else "A" + chr(64 + c - 26)

orig60 = {c: ws.cell(60, c).value for c in range(4, 17)}
for r in (57, 58, 59, 60):
    ws.cell(r, 17)._style = cp.copy(ws.cell(r, 16)._style)

for c in range(4, 18):
    col = L(c)
    ws.cell(57, c).value = "=SUM(" + ",".join(f"{col}{x}" for x in FULL_ROWS) + ")"
    ws.cell(58, c).value = "=SUM(" + ",".join(f"{col}{x}" for x in REMOTE_ROWS) + ")"
    ws.cell(59, c).value = f"={col}57+{col}58"
    pairs = "+".join(f"{col}{x}*{col}{x+1}" for x in FULL_ROWS + REMOTE_ROWS)
    if c == 17:
        ws.cell(60, c).value = f'=IFERROR(({pairs})/{col}59,"")'
    else:
        ws.cell(60, c).value = orig60[c]
ws.cell(57, 18).value = "=SUM(" + ",".join(f"R{x}" for x in FULL_ROWS) + ")"
ws.cell(58, 18).value = "=SUM(" + ",".join(f"R{x}" for x in REMOTE_ROWS) + ")"
ws.cell(59, 18).value = "=R57+R58"
ws.cell(60, 18).value = "—"
for r in (57, 58, 59, 60):
    ws.cell(r, 19).value = None

# 合并区恢复（Q/R 右移一位）
def shift_col(m):
    a, b = m.split(":")
    def sh(x):
        mm = re.match(r"([A-Z]+)(\d+)", x)
        col, row = mm.group(1), mm.group(2)
        if col in ("Q", "R"):
            col = "S" if col == "R" else "R"
        return col + row
    return sh(a) + ":" + sh(b)

for m in orig_merges:
    ws.merge_cells(shift_col(m))
ws.merge_cells("Q1:Q2")

# 列宽
ws.column_dimensions["Q"].width = 13.0
ws.column_dimensions["R"].width = 13.0
ws.column_dimensions["S"].width = 13.0

# 条件格式
rules = []
for rng, rl in list(ws.conditional_formatting._cf_rules.items()):
    for rule in rl:
        rules.append((str(rng.sqref), cp.deepcopy(rule)))
ws.conditional_formatting = ConditionalFormattingList()
for sqref, rule in rules:
    if sqref.startswith("D3"):
        ws.conditional_formatting.add("D3:Q55", rule)
    else:
        rule.formula = ["AND(MOD(ROW(R3),2)=1,R3>=1,R3<=10)"]
        ws.conditional_formatting.add("R3:R55", rule)

# ---------- 4. 趋势数据 ----------
wt = wb["趋势数据"]
for r in range(1, 65):
    src = wt.cell(r, 15)
    t = wt.cell(r, 16)
    t._style = cp.copy(src._style)
    if r in (1, 31, 37):
        t.value = "12月23日 销量 / 均价"
    elif 2 <= r <= 28:
        t.value = f"=Sheet1!Q{2 * r - 1}"
    elif r in (32, 33, 34):
        t.value = f"=Sheet1!Q{54 + r}"   # 32->Q57? 计算见下
    elif 38 <= r <= 64:
        t.value = f"=Sheet1!Q{2 * r - 72}"
# 修正 32/33/34
wt.cell(32, 16).value = "=Sheet1!Q57"
wt.cell(33, 16).value = "=Sheet1!Q58"
wt.cell(34, 16).value = "=Sheet1!Q59"
wt.column_dimensions["P"].width = wt.column_dimensions["O"].width or 16

# ---------- 5. 趋势图 ----------
wch = wb["趋势图"]
def shift_ref(s):
    if not s: return s
    return re.sub(r"\$O(\$\d+)", r"$P\1", s)
cnt = 0
for ch in wch._charts:
    for s in ch.series:
        for holder, attr in ((getattr(s, "val", None), "numRef"), (getattr(s, "cat", None), "numRef"), (getattr(s, "cat", None), "strRef")):
            if holder is None: continue
            ref = getattr(holder, attr, None)
            if ref is not None and ref.f:
                new = shift_ref(ref.f)
                if new != ref.f:
                    ref.f = new; cnt += 1
print("图表引用更新:", cnt)

# ---------- 6. 广告费 ----------
gs = wb["广告费"]
snapg = {(r, c): (gs.cell(r, c).value, cp.copy(gs.cell(r, c)._style)) for r in range(1, 38) for c in (11, 12)}
for r in range(1, 38):
    for old_c, new_c in ((12, 13), (11, 12)):
        v, st = snapg[(r, old_c)]
        t = gs.cell(r, new_c)
        t.value = v
        t._style = cp.copy(st)
gs.cell(1, 12).value = "十日合计"
# 新 K 列
gs.cell(1, 11)._style = cp.copy(gs.cell(1, 10)._style)
gs.cell(1, 11).value = "12月23日"
ad_map = {sku: d[sku]["ad"] for sku in d}
ad_map.update(extra_ad)
ad_written = []
for r in range(2, 37):
    sku = gs.cell(r, 1).value
    gs.cell(r, 11)._style = cp.copy(gs.cell(r, 10)._style)
    if sku is None:
        continue
    sku = str(sku).strip()
    v = ad_map.get(sku)
    gs.cell(r, 11).value = round(v, 2) if v is not None else None
    if v is not None:
        ad_written.append((sku, round(v, 2)))
gs.cell(37, 11)._style = cp.copy(gs.cell(37, 10)._style)
gs.cell(37, 11).value = "=ROUND(SUM(K2:K36),2)"
gs.cell(37, 13).value = "=ROUND(SUM(M2:M36),2)"
for r in range(2, 37):
    gs.cell(r, 12).value = f"=ROUND(SUM(B{r}:K{r}),2)"
gs.cell(37, 12).value = "=ROUND(SUM(L2:L36),2)"
ad_total = round(sum(v for _, v in ad_written), 2)
print("广告费写入 %d 个 SKU, 合计 %.2f" % (len(ad_written), ad_total))
gs.column_dimensions["K"].width = gs.column_dimensions["J"].width or 11

# ---------- 7. 退货 ----------
rt = wb["退货"]
snap13 = [(rt.cell(13, c).value, cp.copy(rt.cell(13, c)._style)) for c in range(1, 7)]
for c in range(1, 7):
    rt.cell(13, c)._style = cp.copy(rt.cell(11, c)._style)
rt.cell(13, 1).value = datetime(2026, 12, 23)
rt.cell(13, 2).value = "ZW-A878A"
rt.cell(13, 3).value = 2
rt.cell(13, 4).value = 0
rt.cell(13, 5).value = 0
rt.cell(13, 6).value = "retained"
for c in range(1, 7):
    rt.cell(14, c)._style = cp.copy(rt.cell(12, c)._style)
rt.cell(14, 1).value = "12月23日合计"
rt.cell(14, 2).value = "全部SKU"
rt.cell(14, 3).value = 2
rt.cell(14, 4).value = 0
rt.cell(14, 5).value = 0
rt.cell(14, 6).value = "—"
for c in range(1, 7):
    rt.cell(15, c)._style = cp.copy(snap13[c - 1][1])
rt.cell(15, 1).value = "七日合计"
rt.cell(15, 2).value = "全部SKU"
rt.cell(15, 3).value = "=SUM(C4,C5,C7,C9,C11,C12,C14)"
rt.cell(15, 4).value = "=SUM(D4,D5,D7,D9,D11,D12,D14)"
rt.cell(15, 5).value = "=ROUND(SUM(E4,E5,E7,E9,E11,E12,E14),2)"
rt.cell(15, 6).value = "—"

# ---------- 8. 保存 ----------
if occupied:
    save_path = os.path.join(os.path.dirname(target), f"自检表格_补1223后_{TS}.xlsx")
else:
    save_path = target
wb.save(save_path)
print("已保存:", save_path, os.path.getsize(save_path))

meta = dict(target=target, save_path=save_path, occupied=occupied, reasons=reasons,
            chg_stock=chg_stock, chg_price=chg_price, red_cells=red_cells,
            ad_total=ad_total, warnings=warnings, ts=TS)
json.dump(meta, open(os.path.join(temp, "write_meta.json"), "w", encoding="utf-8"), ensure_ascii=False, default=str)
print(json.dumps({k: v for k, v in meta.items() if k not in ("chg_stock", "chg_price")}, ensure_ascii=False, default=str))

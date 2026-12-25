# -*- coding: utf-8 -*-
import csv, os
D = '2026-12-23'
sku27 = ["CJC-A369A","CJH-A918A","CYJ-A431A","TYP-A256A","XTT-A303A","XZR-M5043M","XZR-M5083M","XZR-M5088M","ZJY-A412A","ZJY-A432A","ZW-A328A","ZW-A570A","ZW-A608A","ZW-A878A","ZX-A1183A","ZW-A540A-XL","TYP-A1709A","XTT-A307A","XTT-A402A","XTT-A793A","XTT-A845A","ZW-A602A","CYJ-A342A","SCH-240906-QIGAN","TYP-A390A","SGC-11DY","YXY-A405A"]

orders = {"XZR-M5043M":(2,205.19),"XTT-A307A":(1,74.93),"CJH-A918A":(1,81.66),"ZJY-A412A":(3,291.92),
          "ZW-A878A":(1,218.82),"ZW-A328A":(2,254.18),"CYJ-A342A":(2,292.03),"XZR-M5088M":(2,78.02)}

pa_txt = "ZJY-A412A|320.97|3|106.99|19|13\nXZR-M5043M|225.61|2|112.81|48|45\nCYJ-A342A|321.10|2|160.55|0|45\nZW-A328A|279.48|2|139.74|70|69\nXZR-M5088M|164.98|2|82.49|63|62\nZW-A878A|240.60|1|240.60|38|37\nXTT-A307A|82.39|1|82.39|45|44\nCJH-A918A|89.79|1|89.79|38|37\nTYP-A390A|0.00|0|0|0|47\nTYP-A256A|0.00|0|0|8|9\nXTT-A402A|0.00|0|0|49|49\nCYJ-A431A|0.00|0|0|17|16\nZJY-A432A|0.00|0|0|10|10\nTYP-A622A|0.00|0|0|30|30\nTYP-A1709A|0.00|0|0|27|27\nZW-A540A-XL|0.00|0|0|22|22\nZX-A1183A|0.00|0|0|15|15\nYXY-A405A|0.00|0|0|0|44\nXTT-A303A|0.00|0|0|15|15\nCJC-A369A|0.00|0|0|14|12\nZW-A570A|0.00|0|0|33|33\nZW-A608A|0.00|0|0|23|23\nYXY-A482A-1|0.00|0|0|29|29\nYXY-A482A-2|0.00|0|0|31|31\nZW-A602A|0.00|0|0|24|24"
pa = {}
for line in pa_txt.strip().split("\n"):
    p = line.split("|")
    pa[p[0]] = (float(p[1]), int(p[2]), float(p[3]), int(float(p[4])), int(p[5]))

ads_txt = """XTT-A303A|10.57
ZJY-A412A|15.78
ZW-A570A|17.25
CYJ-A431A|16.34
CJC-A369A|5.47
ZW-A328A|5.65
CYJ-A342A|1.03
ZW-A608A|1.88
ZW-A878A|17.12
XZR-M5043M|14.52
TYP-A256A|23.59
ZW-A602A|9.56
XZR-M5088M|1.77
YXY-A482A-1|2.26
XTT-A307A|12.94
CJH-A918A|3.73
TYP-A390A|5.12
ZX-A1183A|0.53
TYP-A1709A|2.22
YXY-A405A|1.11
XTT-A402A|1.59
TYP-A622A|2.49
ZJY-A432A|5.82
ZW-A540A-XL|4.19
YXY-A482A-2|1.14"""
ads = {}
for line in ads_txt.strip().split("\n"):
    k, v = line.split("|")
    ads[k] = float(v)
ads_all_total = round(sum(ads.values()), 2)

stock_txt = """XZR-M5088M|FULL|62
XZR-M5083M|FULL|28
ZW-A602A|FULL|24
YXY-A482A-2|FULL|31
YXY-A482A-1|FULL|29
SCH-240906-QIGAN|REMOTE|49
SCH-240906-QIGAN|REMOTE|50
SCH-240906-QIGAN|REMOTE|50
SCH-240906-QIGAN|REMOTE|50
CJH-A918A|FULL|37
ZW-A608A|FULL|23
ZW-A570A|FULL|33
XTT-A307A|FULL|44
CJC-A369A|FULL|12
ZW-A328A|FULL|69
XTT-A303A|FULL|15
SGC-11DY|REMOTE|48
SYY-A1942A|FULL|48
SYY-A1933A|FULL|42
YXY-A405A|REMOTE|44
CYJ-A401A|REMOTE|46
XZR-M5062M|FULL|0
XZR-M5071M|FULL|0
ZX-A1183A|FULL|15
SYY-A1926A|FULL|48
ZW-A540A-XL|FULL|22
WYX-A598A|FULL|10
TYP-A1709A|FULL|27
TYP-A622A|FULL|30
ZW-A878A|REMOTE|2
ZW-A878A|FULL|37
XTT-A845A|FULL|0
XTT-A793A|FULL|0
ZJY-A432A|FULL|10
CYJ-A431A|FULL|16
ZJY-A412A|FULL|13
XTT-A402A|FULL|49
TYP-A256A|FULL|9
XZR-M5043M|FULL|45
TYP-A390A|REMOTE|47
CYJ-A342A|REMOTE|45
CYJ-A342A|REMOTE|0
SYY-A1961A|FULL|45"""
stock = {}
for line in stock_txt.strip().split("\n"):
    k, t, v = line.split("|")
    stock.setdefault(k, {"FULL": 0, "REMOTE": 0})
    stock[k][t] += int(v)

price_txt = """ZW-A878A|234.28|450.00|234.28
ZJY-A412A|106.99|193.44|106.99
XZR-M5043M|115.43|198.00|115.43
TYP-A390A|105.23|111.18|105.23
TYP-A256A|273.80|450.00|273.80
XTT-A402A|72.75|129.00|72.75
CYJ-A431A|120.57|193.44|120.57
ZJY-A432A|179.00|179.00|179.00
TYP-A622A|596.55|888.00|596.55
TYP-A1709A|218.25|298.00|218.25
WYX-A598A|198.85|298.00|198.85
ZW-A540A-XL|419.00|419.00|419.00
CYJ-A342A|160.55|169.00|160.55
SYY-A1926A|212.43|245.00|212.43
ZX-A1183A|251.10|279.00|251.10
XZR-M5088M|84.10|198.00|84.10
YXY-A405A|283.10|298.00|283.10
XZR-M5083M|117.37|198.00|117.37
SYY-A1933A|160.05|185.00|160.05
SYY-A1942A|163.93|179.00|163.93
SGC-11DY|86.33|155.00|86.33
XTT-A303A|118.63|193.44|118.63
ZW-A328A|134.99|259.00|134.99
CJC-A369A|134.15|193.44|134.15
XTT-A307A|82.39|149.24|82.39
ZW-A570A|92.47|194.44|92.47
ZW-A608A|87.62|194.44|87.62
CJH-A918A|89.79|159.00|89.79
YXY-A482A-1|187.24|298.00|187.24
YXY-A482A-2|163.93|298.00|163.93
ZW-A602A|206.06|298.00|206.06"""
price = {}
for line in price_txt.strip().split("\n"):
    k, d, o, c = line.split("|")
    price[k] = (float(d), float(o), float(c))

ret = {"ZW-A878A": (2, 0, 0.0, "retained", 487.52)}

temp = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\temp"
out = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\output"

hdr = ["日期","SKU","订单销售数量","订单销售额(MXN)","商品分析销售额(MXN)","商品分析销售数量","平均售价(MXN)","日结余库存","广告花费(MXN)","当前可用库存(FULL)","当前可用库存(REMOTE)","当前可用库存合计","退货单数","退货件数","退款金额(MXN)","退货状态","折扣价(MXN)","原价(MXN)","当前售价(MXN)","退货销售额参考(MXN)"]
def m2(v):
    return "" if v == "" else "%.2f" % float(v)

def i2(v):
    return "" if v == "" else str(int(v))

rows = []
for s in sku27:
    oq, oa = orders.get(s, ("", ""))
    pa_amt, pa_num, avg, stock_day, curr = pa.get(s, ("", "", "", "", ""))
    ad = ads.get(s, 0.0)
    st = stock.get(s, {"FULL": 0, "REMOTE": 0})
    rn, ru, rr, rs, rv = ret.get(s, ("", "", "", "", ""))
    if s in price:
        pd_, po, pc = price[s]
    else:
        pd_ = po = pc = ""
    rows.append([D, s, i2(oq), m2(oa), m2(pa_amt), i2(pa_num), m2(avg), i2(stock_day), m2(ad),
                 i2(st["FULL"]), i2(st["REMOTE"]), i2(st["FULL"] + st["REMOTE"]),
                 i2(rn), i2(ru), m2(rr), rs, m2(pd_), m2(po), m2(pc), m2(rv)])
p1 = os.path.join(out, "蓝鲸BI_日明细_20261223.csv")
with open(p1, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(hdr)
    w.writerows(rows)

o_sum = round(sum(v[1] for k, v in orders.items()), 2)
oq_sum = sum(v[0] for k, v in orders.items())
pa_sum = round(sum(v[0] for k, v in pa.items()), 2)
pan_sum = sum(v[1] for v in pa.values())
ad27 = round(sum(ads.get(s, 0.0) for s in sku27), 2)
full = sum(stock.get(s, {"FULL":0})["FULL"] for s in sku27)
remote = sum(stock.get(s, {"FULL":0,"REMOTE":0})["REMOTE"] for s in sku27)
ret_cnt = sum(v[0] for v in ret.values())
ret_unit = sum(v[1] for v in ret.values())
ret_amt = round(sum(v[2] for v in ret.values()), 2)

summary = [
    ["指标","数值"],
    ["日期", D],
    ["店铺", "G-701-朱兴组-宋宇烨-DDHFAEBGC93508"],
    ["站点/币种", "MLM / MXN"],
    ["主表SKU数", len(sku27)],
    ["订单销售数量合计", oq_sum],
    ["订单销售额合计(MXN)", o_sum],
    ["商品分析销售额合计(MXN)", pa_sum],
    ["商品分析销售数量合计", pan_sum],
    ["广告花费合计-全店铺(MXN)", ads_all_total],
    ["广告花费合计-27SKU(MXN)", ad27],
    ["广告花费-其他SKU(MXN)", round(ads_all_total - ad27, 2)],
    ["ACOS-全店铺(%)", round(ads_all_total / pa_sum * 100, 2)],
    ["当前可用库存合计-FULL", full],
    ["当前可用库存合计-REMOTE", remote],
    ["当前可用库存合计", full + remote],
    ["退货单数合计", ret_cnt],
    ["退货件数合计", ret_unit],
    ["退款金额合计(MXN)", ret_amt],
    ["退货销售额参考合计(MXN)", round(sum(v[4] for v in ret.values()), 2)],
    ["有销售SKU数", len([1 for s in sku27 if pa.get(s, (0,))[0] > 0])],
    ["有订单SKU数", len([s for s in sku27 if s in orders])],
    ["有广告花费SKU数", len([s for s in sku27 if ads.get(s, 0) > 0])],
    ["数据来源", "蓝鲸BI 订单管理/商品分析/广告流量/退货管理/库存管理/listing 只读页面"],
    ["读取时间", "2026-12-25"],
]
p2 = os.path.join(out, "蓝鲸BI_每日汇总_20261223.csv")
with open(p2, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerows(summary)

print("rows", len(rows), "order_amt", o_sum, "order_qty", oq_sum, "pa_amt", pa_sum, "pa_num", pan_sum, "ad_all", ads_all_total, "ad27", ad27, "full", full, "remote", remote)
print(p1)
print(p2)
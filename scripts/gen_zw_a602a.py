# -*- coding: utf-8 -*-
import csv, os
out_dir = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\output"
os.makedirs(out_dir, exist_ok=True)

img_i = "https://http2.mlstatic.com/D_685504-MLM122300226384_122026-I.jpg"
img_o = "https://http2.mlstatic.com/D_685504-MLM122300226384_122026-O.jpg"
img_f = "https://http2.mlstatic.com/D_685504-MLM122300226384_122026-F.jpg"

# 日期 -> (商品分析销售额, 销售数量, 平均售价, 日结余库存)   None 表示商品分析无该SKU记录
an = {
 '2026-12-01': ('0.00', 0, 0, 0),
 '2026-12-02': None,
 '2026-12-03': None,
 '2026-12-04': None,
 '2026-12-05': ('0.00', 0, 0, 0),
 '2026-12-06': None,
 '2026-12-07': ('0.00', 0, 0, 0),
 '2026-12-08': ('0.00', 0, 0, 0),
 '2026-12-09': None,
 '2026-12-10': ('0.00', 0, 0, 25),
 '2026-12-11': ('0.00', 0, 0, 25),
 '2026-12-12': ('0.00', 0, 0, 24),
 '2026-12-13': ('0.00', 0, 0, 24),
 '2026-12-14': ('0.00', 0, 0, 25),
 '2026-12-15': ('0.00', 0, 0, 25),
 '2026-12-16': None,
}
order_qty = {d: 0 for d in an}
order_total = {'2026-12-01':14,'2026-12-02':24,'2026-12-03':18,'2026-12-04':26,'2026-12-05':28,'2026-12-06':25,'2026-12-07':35,'2026-12-08':12,
 '2026-12-09':19,'2026-12-10':15,'2026-12-11':14,'2026-12-12':21,'2026-12-13':10,'2026-12-14':19,'2026-12-15':25,'2026-12-16':16}

path = os.path.join(out_dir, "蓝鲸BI_ZW-A602A_日明细_20261201-20261216.csv")
header = ["日期","SKU","订单管理销售数量(按下单日期)","商品分析_销售额(MXN)","商品分析_销售数量","商品分析_平均售价(MXN)","日结余库存","当日订单总条数","数据说明","商品主图URL(-I)","商品主图URL(-O)","商品主图URL(-F)"]
rows = []
for d in sorted(an):
    a = an[d]
    if a is None:
        amt, num, price, stock = "", "", "", ""
        note = "商品分析页当日无该SKU记录（无销售且无库存快照行）"
    else:
        amt, num, price, stock = a
        if (str(amt) in ('0.00','0') and num == 0 and price == 0):
            note = "当日无销售，库存快照有该SKU行"
        else:
            note = "正常"
    rows.append([d,"ZW-A602A",order_qty[d],amt,num,price,stock,order_total[d],note,img_i,img_o,img_f])

with open(path,"w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(rows)

# 主图单独表
path2 = os.path.join(out_dir, "蓝鲸BI_ZW-A602A_商品主图.csv")
with open(path2,"w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["SKU","主图URL(BI原始-I)","高清图URL(-O)","高清原图URL(-F)","图片ID","备注"])
    w.writerow(["ZW-A602A",img_i,img_o,img_f,"D_685504-MLM122300226384_122026","I=约90px原始; O=约400-500px; F=约1200px高清；三者HTTP 200可访问"])

print(path)
print(path2)
print("rows:", len(rows))

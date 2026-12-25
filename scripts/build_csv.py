# -*- coding: utf-8 -*-
import csv, os
OUT = r"C:\Users\Administrator\AppData\Roaming\Tencent\Marvis\User\oAN1i2Z-JimwAZYpSDWj7kaI2r-k\workspace\conv_6986f882940143288cdc603816f324a6\output"
os.makedirs(OUT, exist_ok=True)
def num(x):
    if x is None: return 0.0
    s = str(x).replace(',', '').strip()
    if s in ('', '-', '--', 'None'): return 0.0
    try: return float(s)
    except Exception: return 0.0
dates = ['2026-12-17','2026-12-18','2026-12-19','2026-12-20','2026-12-21','2026-12-22']
order = {
 '2026-12-17': {'rows':14,'total':21,'agg':{"XTT-A303A":1,"ZW-A878A":2,"ZX-A1183A":2,"ZJY-A412A":2,"ZW-A540A-XL":3,"XZR-M5043M":1,"CJC-A369A":2,"ZJY-A432A":8}},
 '2026-12-18': {'rows':4,'total':4,'agg':{"ZW-A878A":2,"ZJY-A432A":2}},
 '2026-12-19': {'rows':8,'total':8,'agg':{"CYJ-A431A":1,"XZR-M5043M":1,"XZR-M5083M":2,"ZW-A602A":1,"ZW-A878A":1,"ZW-A608A":1,"CJC-A369A":1}},
 '2026-12-20': {'rows':10,'total':11,'agg':{"ZW-A540A-XL":1,"XTT-A303A":1,"XZR-M5043M":4,"ZW-A328A":1,"ZW-A878A":2,"CJC-A369A":1,"CJH-A918A":1}},
 '2026-12-21': {'rows':14,'total':15,'agg':{"XZR-M5083M":1,"XZR-M5043M":4,"XTT-A307A":1,"CJC-A369A":1,"CYJ-A431A":2,"ZW-A570A":1,"ZJY-A432A":1,"XTT-A303A":2,"ZJY-A412A":1,"ZW-A878A":1}},
 '2026-12-22': {'rows':12,'total':18,'agg':{"ZW-A328A":1,"XTT-A307A":2,"CJH-A918A":1,"ZW-A878A":1,"CYJ-A431A":4,"XZR-M5083M":1,"CJC-A369A":1,"TYP-A390A":3,"XTT-A303A":3,"XZR-M5043M":1}},
}
prod_raw = {
 '2026-12-17': "ZJY-A432A~1,296.00~8~162~21;ZW-A540A-XL~1,998.00~3~666~26;ZJY-A412A~230.90~2~115.45~22;ZW-A878A~498.00~2~249~46;ZX-A1183A~558.00~2~279~17;CJC-A369A~286.00~2~143~19;XZR-M5043M~119.00~1~119~57;XTT-A303A~198.00~1~198~22;TYP-A390A~0.00~0~0~0;TYP-A256A~0.00~0~0~8;XTT-A402A~0.00~0~0~49;CYJ-A431A~0.00~0~0~24;TYP-A622A~0.00~0~0~30;TYP-A1709A~0.00~0~0~27;WYX-A598A~0.00~0~0~10;CYJ-A342A~0.00~0~0~0;CYJ-A401A~0.00~0~0~0;SGC-11DY~0.00~0~0~0;ZW-A328A~0.00~0~0~20;XTT-A307A~0.00~0~0~48;ZW-A570A~0.00~0~0~34;ZW-A608A~0.00~0~0~24;CJH-A918A~0.00~0~0~40;YXY-A482A-2~0.00~0~0~31;ZW-A602A~0.00~0~0~25;XZR-M5088M~0.00~0~0~64;XZR-M5083M~0.00~0~0~32",
 '2026-12-18': "ZJY-A432A~518.00~2~259~12;ZW-A878A~483.06~2~241.53~44;XZR-M5043M~0.00~0~0~57;TYP-A390A~0.00~0~0~0;TYP-A256A~0.00~0~0~8;ZJY-A412A~0.00~0~0~20;CYJ-A431A~0.00~0~0~24;TYP-A622A~0.00~0~0~30;TYP-A1709A~0.00~0~0~27;ZW-A540A-XL~0.00~0~0~23;CYJ-A342A~0.00~0~0~0;CQF-157~0.00~0~0~0;ZX-A1183A~0.00~0~0~15;YXY-A405A~0.00~0~0~0;SGC-11DY~0.00~0~0~0;XTT-A303A~0.00~0~0~21;ZW-A328A~0.00~0~0~20;CJC-A369A~0.00~0~0~17;XTT-A307A~0.00~0~0~48;ZW-A570A~0.00~0~0~34;ZW-A608A~0.00~0~0~24;CJH-A918A~0.00~0~0~40;ZW-A602A~0.00~0~0~25;XZR-M5083M~0.00~0~0~32",
 '2026-12-19': "XZR-M5043M~115.43~1~115.43~57;CYJ-A431A~119.44~1~119.44~24;ZW-A878A~245.99~1~245.99~42;XZR-M5083M~121.00~1~121~32;CJC-A369A~136.53~1~136.53~16;ZW-A608A~198.00~1~198~24;ZW-A602A~212.43~1~212.43~25;XZR-M5083M~121.00~1~121~32;TYP-A390A~0.00~0~0~0;TYP-A256A~0.00~0~0~8;XTT-A402A~0.00~0~0~49;ZJY-A412A~0.00~0~0~20;ZJY-A432A~0.00~0~0~11;TYP-A622A~0.00~0~0~30;TYP-A1709A~0.00~0~0~27;ZW-A540A-XL~0.00~0~0~23;CYJ-A342A~0.00~0~0~0;ZX-A1183A~0.00~0~0~15;YXY-A405A~0.00~0~0~0;SGC-11DY~0.00~0~0~0;XTT-A303A~0.00~0~0~21;ZW-A328A~0.00~0~0~20;XTT-A307A~0.00~0~0~48;CJH-A918A~0.00~0~0~40;YXY-A482A-2~0.00~0~0~31",
 '2026-12-20': "XZR-M5043M~451.22~4~112.81~56;ZW-A878A~491.98~2~245.99~41;ZW-A540A-XL~666.00~1~666~23;XTT-A303A~123.19~1~123.19~21;ZW-A328A~142.44~1~142.44~39;CJC-A369A~143.04~1~143.04~16;CJH-A918A~159.00~1~159~40;TYP-A390A~0.00~0~0~0;TYP-A256A~0.00~0~0~8;ZJY-A412A~0.00~0~0~20;CYJ-A431A~0.00~0~0~23;ZJY-A432A~0.00~0~0~11;TYP-A622A~0.00~0~0~30;TYP-A1709A~0.00~0~0~27;WYX-A598A~0.00~0~0~10;CYJ-A342A~0.00~0~0~0;TYP-240828-DPZVA4~0.00~0~0~0;ZX-A1183A~0.00~0~0~15;YXY-A405A~0.00~0~0~0;SGC-11DY~0.00~0~0~0;XTT-A307A~0.00~0~0~48;ZW-A570A~0.00~0~0~34;ZW-A608A~0.00~0~0~23;YXY-A482A-1~0.00~0~0~29;ZW-A602A~0.00~0~0~24;XZR-M5083M~0.00~0~0~30",
 '2026-12-21': "XZR-M5043M~456.47~4~114.12~52;CYJ-A431A~250.26~2~125.13~23;XTT-A303A~235.18~2~117.59~20;ZJY-A412A~111.55~1~111.55~21;ZJY-A432A~259.00~1~259~11;ZW-A878A~240.60~1~240.6~39;CJC-A369A~143.04~1~143.04~15;XTT-A307A~92.15~1~92.15~48;ZW-A570A~96.03~1~96.03~34;XZR-M5083M~119.71~1~119.71~30;TYP-A390A~0.00~0~0~0;TYP-A256A~0.00~0~0~8;XTT-A402A~0.00~0~0~49;TYP-A1709A~0.00~0~0~27;WYX-A598A~0.00~0~0~10;ZW-A540A-XL~0.00~0~0~22;CYJ-A342A~0.00~0~0~0;ZX-A1183A~0.00~0~0~15;SGC-11DY~0.00~0~0~0;ZW-A328A~0.00~0~0~68;ZW-A608A~0.00~0~0~23;CJH-A918A~0.00~0~0~39;YXY-A482A-1~0.00~0~0~29;ZW-A602A~0.00~0~0~24;XZR-M5088M~0.00~0~0~64",
 '2026-12-22': "CYJ-A431A~460.36~4~115.09~20;TYP-A390A~305.07~3~101.69~0;XTT-A303A~339.72~3~113.24~18;XTT-A307A~164.78~2~82.39~47;XZR-M5043M~115.43~1~115.43~48;ZW-A878A~245.99~1~245.99~37;ZW-A328A~139.74~1~139.74~72;CJC-A369A~134.15~1~134.15~15;CJH-A918A~89.79~1~89.79~39;XZR-M5083M~114.84~1~114.84~29;ZZ-09DY~0.00~0~0~0;XTT-A402A~0.00~0~0~49;ZJY-A412A~0.00~0~0~19;ZJY-A432A~0.00~0~0~10;TYP-A622A~0.00~0~0~30;TYP-A1709A~0.00~0~0~27;ZW-A540A-XL~0.00~0~0~22;CYJ-A342A~0.00~0~0~0;ZX-A1183A~0.00~0~0~15;YXY-A405A~0.00~0~0~0;SGC-11DY~0.00~0~0~0;ZW-A570A~0.00~0~0~32;ZW-A608A~0.00~0~0~23;YXY-A482A-1~0.00~0~0~29;ZW-A602A~0.00~0~0~24;XZR-M5088M~0.00~0~0~64",
}
ad = {
 '2026-12-17': {"XZR-M5083M":35.39,"ZW-A608A":18.96,"XTT-A303A":5.38,"ZW-A540A-XL":44.89,"SGC-11DY":3.11,"CJC-A369A":31.58,"ZJY-A432A":20.11,"ZX-A1183A":9.31,"ZW-A328A":11.52,"CYJ-A342A":7.95,"ZW-A878A":20.69,"XZR-M5043M":18.51,"TYP-A1709A":13.75,"CYJ-A431A":4.11,"TYP-A256A":31.63,"ZJY-A412A":8.04,"ZW-A570A":2.51,"TYP-A622A":4.5,"ZW-A602A":0.26,"TYP-A390A":4.42,"YXY-A482A-1":0,"XTT-A307A":1.83,"CJH-A918A":1.99,"XZR-M5088M":7.72,"WYX-A598A":5.78,"YXY-A405A":0,"TYP-240828-DPZVA4":0,"XTT-A402A":1.21,"CYJ-A401A":0.15,"YXY-A482A-2":0.24,"CQF-157":0},
 '2026-12-18': {"ZW-A608A":18.8,"SGC-11DY":8.2,"XTT-A303A":13.25,"ZW-A540A-XL":39.78,"XZR-M5083M":30.28,"CJC-A369A":44.63,"ZW-A328A":15.37,"CYJ-A342A":10.05,"ZJY-A432A":31.58,"ZW-A878A":16.65,"XZR-M5043M":21.71,"ZX-A1183A":10.22,"ZJY-A412A":1.88,"CYJ-A431A":4.1,"TYP-A1709A":4.23,"TYP-A256A":10.35,"TYP-A390A":7.91,"XTT-A307A":1.26,"YXY-A405A":2.02,"YXY-A482A-1":0,"ZW-A602A":1.74,"CJH-A918A":5.19,"TYP-A622A":0.73,"WYX-A598A":0,"ZW-A570A":5.29,"TYP-240828-DPZVA4":0,"XTT-A402A":0,"CQF-157":1.78,"YXY-A482A-2":0,"XZR-M5088M":0},
 '2026-12-19': {"ZJY-A432A":58.36,"SGC-11DY":3.31,"ZW-A540A-XL":29.67,"CJC-A369A":18.79,"ZW-A608A":5.49,"XTT-A303A":6.32,"CYJ-A342A":2.09,"ZW-A328A":1.32,"ZX-A1183A":1.65,"ZW-A878A":27.33,"ZJY-A412A":0,"XZR-M5043M":16.04,"TYP-A256A":15.79,"CYJ-A431A":4.56,"TYP-A390A":1.58,"TYP-A1709A":9.06,"YXY-A405A":2.58,"ZW-A602A":0.38,"YXY-A482A-1":0,"CJH-A918A":1.11,"XTT-A307A":0.85,"XZR-M5083M":3.69,"XTT-A402A":0.64,"TYP-240828-DPZVA4":0,"WYX-A598A":0,"TYP-A622A":2,"CQF-157":0,"YXY-A482A-2":1.14,"XZR-M5088M":0},
 '2026-12-20': {"SGC-11DY":1,"ZW-A540A-XL":62.7,"CJC-A369A":9.45,"ZW-A608A":4.01,"ZW-A570A":9.91,"ZW-A328A":4.56,"XTT-A303A":7.26,"ZJY-A432A":21.59,"XZR-M5043M":15.04,"ZJY-A412A":4.31,"CYJ-A342A":3.44,"ZW-A878A":3.05,"ZX-A1183A":5.82,"CYJ-A431A":6.82,"TYP-A256A":19.64,"TYP-A390A":18.88,"TYP-A1709A":1.87,"XZR-M5083M":2.19,"ZW-A602A":1.89,"YXY-A405A":2.59,"YXY-A482A-1":0.46,"XTT-A307A":3.24,"CJH-A918A":1.9,"XTT-A402A":0,"TYP-A622A":0.17,"TYP-240828-DPZVA4":2.7,"WYX-A598A":3.2,"CQF-157":0,"XZR-M5088M":0,"YXY-A482A-2":0},
 '2026-12-21': {"ZW-A608A":11.3,"SGC-11DY":1.77,"XTT-A303A":11.75,"CJC-A369A":33.61,"XZR-M5083M":135.95,"ZW-A540A-XL":25.96,"ZW-A328A":12.4,"ZW-A570A":58.39,"ZJY-A432A":28.47,"ZJY-A412A":13.39,"CYJ-A342A":1.03,"ZW-A878A":10.93,"XZR-M5043M":55.29,"TYP-A1709A":11.18,"XTT-A307A":5.28,"ZX-A1183A":7.35,"CYJ-A431A":8.42,"ZW-A602A":7.22,"TYP-A256A":11.67,"YXY-A482A-1":2.04,"TYP-A390A":44.82,"YXY-A405A":0,"TYP-A622A":0,"CJH-A918A":5.45,"XTT-A402A":4.92,"WYX-A598A":3.77,"TYP-240828-DPZVA4":0,"XZR-M5088M":7.71,"CQF-157":0,"YXY-A482A-2":0},
 '2026-12-22': {"ZJY-A432A":49.79,"ZW-A608A":3.94,"CJC-A369A":32.97,"ZW-A570A":28.35,"SGC-11DY":1.2,"ZJY-A412A":16.56,"XTT-A303A":5.6,"ZW-A328A":11.12,"ZW-A540A-XL":17,"CYJ-A342A":9.1,"CYJ-A431A":10.18,"ZW-A878A":27.53,"XZR-M5043M":35.9,"XZR-M5088M":4.76,"ZW-A602A":15.82,"XZR-M5083M":17.42,"YXY-A482A-1":0.74,"TYP-A390A":8.27,"CJH-A918A":5.62,"YXY-A405A":1.63,"XTT-A402A":3.85,"TYP-A622A":15.85,"TYP-A1709A":2.84,"ZX-A1183A":1.41,"TYP-240828-DPZVA4":0,"WYX-A598A":0,"XTT-A307A":2.31,"CQF-157":0,"YXY-A482A-2":0,"TYP-A256A":0,"ZZ-09DY":0.49},
}
ret = {
 '2026-12-17': [{"sku":"ZJY-A412A","num":0,"refund":111.9,"money":"refunded","status":"delivered"},{"sku":"CJH-A918A","num":0,"refund":89.1,"money":"refunded","status":"closed"}],
 '2026-12-18': [],
 '2026-12-19': [{"sku":"ZJY-A412A","num":0,"refund":None,"money":"retained","status":"shipped"}],
 '2026-12-20': [{"sku":"ZJY-A412A","num":0,"refund":None,"money":"retained","status":"label_generated"}],
 '2026-12-21': [{"sku":"ZW-A878A","num":0,"refund":None,"money":"retained","status":"shipped"},{"sku":"ZW-A878A","num":0,"refund":259,"money":"refunded","status":"shipped"}],
 '2026-12-22': [],
}
inv_raw = """SYY-A2467A~50~REMOTE~under_review;SYY-A2458A~50~REMOTE~paused;SYY-A2457A~50~REMOTE~paused;SYY-A2455A~50~REMOTE~paused;SYY-A2454A~50~REMOTE~paused;XZR-M5088M~62~FULL~active;SYY-A2421A~1~REMOTE~paused;SYY-A2413A~50~REMOTE~paused;SYY-A2403A~50~REMOTE~paused;XZR-M5083M~28~FULL~active;SYY-A2371A~50~REMOTE~paused;SYY-A2352A~50~REMOTE~paused;SYY-A2345A~50~REMOTE~paused;SYY-A2335A~50~REMOTE~paused;SYY-A2331A~50~REMOTE~paused;SYY-A2322A~50~REMOTE~paused;ZW-A592A~0~REMOTE~paused;ZW-A602A~24~FULL~active;SYY-A2310A~50~REMOTE~paused;YXY-A482A-2~31~FULL~active;YXY-A482A-1~29~FULL~active;SYY-A2292A~50~REMOTE~paused;SCH-240906-QIGAN~49~REMOTE~paused;SCH-240906-QIGAN~50~REMOTE~under_review;SYY-A2270A~50~REMOTE~paused;SYY-A2269A~50~REMOTE~paused;SYY-A2260A~50~REMOTE~paused;SCH-240906-QIGAN~50~REMOTE~under_review;CJH-A918A~37~FULL~active;ZX-A870A~50~REMOTE~under_review;ZW-A608A~23~FULL~active;ZW-A570A~33~FULL~active;SYY-A2241A~50~REMOTE~paused;XTT-A307A~44~FULL~active;CJC-A369A~14~FULL~active;ZW-A328A~70~FULL~active;XTT-A303A~15~FULL~active;SYY-A2216A~50~REMOTE~paused;SYY-A2215A~50~REMOTE~paused;SYY-A2182A~50~REMOTE~paused;SYY-A2167A~50~REMOTE~paused;SYY-A2143A~50~REMOTE~paused;SYY-A2108A~50~REMOTE~paused;SYY-A2110A~50~REMOTE~paused;SYY-A2086A~50~REMOTE~paused;SYY-A2077A~50~REMOTE~paused;SYY-A2076A~50~REMOTE~paused;SYY-A2066A~50~REMOTE~paused;SYY-A2055A~50~REMOTE~paused;SYY-A2046A~50~REMOTE~paused;SYY-A2037A~50~REMOTE~paused;SYY-A2045A~50~REMOTE~paused;SYY-A2024A~50~REMOTE~paused;SGC-11DY~48~REMOTE~active;ZZ-04DY~0~REMOTE~paused;ZZ-01DY~50~REMOTE~under_review;ZW-A670A~50~REMOTE~paused;SYY-A1942A~15~FULL~paused;SYY-A1933A~15~FULL~active;XTT-A550A~0~REMOTE~paused;XZR-M5083M~28~FULL~active;YXY-A405A~44~REMOTE~active;CYJ-A401A~46~REMOTE~paused;YXL-A416A~50~REMOTE~paused;XZR-M5088M~62~FULL~active;XZR-M5062M~0~FULL~under_review;XZR-M5071M~0~FULL~paused;ZX-A1183A~15~FULL~active;YXY-A346A~50~REMOTE~paused;CQF-114~0~REMOTE~paused;CQF-157~35~REMOTE~paused;TYP-156~5~REMOTE~paused;TYP-67~49~REMOTE~paused;SCH-71~50~REMOTE~paused;SYY-A1926A~15~FULL~active;SYY-A1921A~50~REMOTE~paused;SYY-A1902A~50~REMOTE~paused;PFY-53~0~REMOTE~paused;SYY-A1900A~50~REMOTE~paused;TYP-240830-DLT100~50~REMOTE~paused;TYP-240828-DPZVA4~31~REMOTE~paused;TYP-240826-ZQJP10~47~REMOTE~paused;TYP-A292A~0~REMOTE~paused;TYP-240905-HJPJ4~15~REMOTE~paused;SCH-2407018-LD~0~REMOTE~paused;TYP-05~0~REMOTE~paused;CQF-240803-GYKGD~2~REMOTE~paused;SCH-2407010-GJH~2~REMOTE~paused;TYP-186~5~REMOTE~paused;CYJ-A342A~45~REMOTE~active;ZX-A775A~50~REMOTE~paused;ZW-A878A~2~REMOTE~paused;TYP-240829-DTDB12~2~REMOTE~paused;SYY-A2467A~50~REMOTE~paused;SYY-A2459A~50~REMOTE~paused;SYY-A2448A~50~REMOTE~paused;SYY-A2431A~50~REMOTE~paused;SYY-A2430A~50~REMOTE~paused;SYY-A2429A~50~REMOTE~paused;SYY-A2389A~50~REMOTE~paused;SYY-A2383A~50~REMOTE~paused;SYY-A2382A~50~REMOTE~paused;SYY-A2368A~50~REMOTE~paused;SYY-A2367A~50~REMOTE~paused;SYY-A2351A~50~REMOTE~paused;SYY-A2330A~50~REMOTE~paused;ZW-A540A-XL~22~FULL~active;WYX-A598A~10~FULL~active;TYP-A620A~0~REMOTE~paused;TYP-A1709A~27~FULL~active;HQQ-A1383A~0~REMOTE~paused;TYP-A622A~30~FULL~active;SYY-A2293A~50~REMOTE~paused;SYY-A2279A~50~REMOTE~paused;SYY-A2249A~50~REMOTE~paused;SYY-A2248A~50~REMOTE~paused;SYY-A2247A~50~REMOTE~paused;ZW-A878A~37~FULL~active;XTT-A845A~0~FULL~paused;XTT-A793A~0~FULL~paused;SCH-240906-QIGAN~50~REMOTE~under_review;ZJY-A432A~10~FULL~active;CYJ-A431A~17~FULL~active;ZJY-A412A~15~FULL~active;XTT-A402A~49~FULL~active;TYP-A256A~8~FULL~active;SYY-A2221A~50~REMOTE~paused;SYY-A2190A~50~REMOTE~paused;SYY-A2181A~50~REMOTE~paused;SYY-A2158A~50~REMOTE~paused;XZR-M5062M~50~REMOTE~paused;SYY-A2148A~50~REMOTE~paused;SYY-A2120A~50~REMOTE~paused;SYY-A2119A~50~REMOTE~paused;SYY-A2096A~50~REMOTE~paused;SYY-A2056A~50~REMOTE~paused;SYY-A2036A~50~REMOTE~paused;SYY-A2025A~50~REMOTE~paused;SYY-A2014A~50~REMOTE~paused;SYY-A1972A~50~REMOTE~paused;SYY-A1971A~50~REMOTE~paused;SYY-A1961A~15~FULL~active;SGC-12DY~50~REMOTE~paused;ZZ-09DY~50~REMOTE~active;ZW-A789A~50~REMOTE~paused;XTT-A804A~0~REMOTE~paused;ZX-A730A~50~REMOTE~paused;SYY-A1934A~50~REMOTE~paused;CYJ-A526A~50~REMOTE~paused;XTT-A536A~0~REMOTE~paused;ZW-A506A~0~REMOTE~paused;ZW-A487A~50~REMOTE~paused;TYP-A390A~47~REMOTE~active;XZR-M5043M~46~FULL~active;CQF-A278A~49~REMOTE~paused;TYP-226-Negro~50~REMOTE~paused;SCH-88~50~REMOTE~paused;SYY-A1923A~50~REMOTE~paused;PFY-56~5~REMOTE~paused;TYP-240905-BGZQXQ~49~REMOTE~paused;SYY-A1901A~50~REMOTE~paused;TYP-240904-LSHXC~50~REMOTE~paused;SCH-240830-LXNZX~50~REMOTE~paused;TYP-240809-ZXDK~50~REMOTE~paused;TYP-240829-DTDB12~50~REMOTE~paused;SCH-240826-YYSQ~49~REMOTE~paused;CQF-240803-GYKGD~50~REMOTE~paused;CQF-240725-JLED4~0~REMOTE~paused;ZW-A617A~50~REMOTE~paused;CYJ-A342A~0~REMOTE~paused;XTT-A454A~18~REMOTE~paused"""
prod = {}
for d in dates:
    m = {}
    for cell in prod_raw[d].split(';'):
        if not cell.strip(): continue
        parts = cell.split('~')
        sku = parts[0]; amt = num(parts[1]); qty = num(parts[2]); stk = num(parts[4])
        e = m.setdefault(sku, {'amt':0.0,'qty':0.0,'stock':None})
        e['amt'] += amt; e['qty'] += qty
        e['stock'] = stk if e['stock'] is None else max(e['stock'], stk)
    for sku, e in m.items():
        e['avg'] = round(e['amt']/e['qty'], 2) if e['qty'] > 0 else 0.0
    prod[d] = m
inv_rows = []; inv_map = {}
for cell in inv_raw.split(';'):
    if not cell.strip(): continue
    sku, avail, gtype, status = cell.split('~')
    a = num(avail)
    inv_rows.append({'sku':sku,'avail':a,'type':gtype,'status':status})
    k = (sku, gtype)
    inv_map[k] = max(inv_map.get(k, 0.0), a)
def inv_text(sku):
    return ';'.join('%s:%g' % (k[1], v) for k, v in sorted(inv_map.items()) if k[0] == sku)
main_path = os.path.join(OUT, '蓝鲸BI_全量SKU日明细_20261217-20261222.csv')
sum_path = os.path.join(OUT, '蓝鲸BI_每日汇总校验_20261217-20261222.csv')
inv_path = os.path.join(OUT, '蓝鲸BI_当前可用库存全量_20261224.csv')
summ = []
with open(main_path, 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f)
    w.writerow(['日期','SKU','订单销售数量','商品分析销售额(MXN)','商品分析销售数量','平均售价(MXN)','日结余库存','广告花费(MXN)','当前可用库存(FULL/REMOTE)','退货单数','退货件数','退款金额(MXN)','退货状态'])
    for d in dates:
        skus = set(order[d]['agg'].keys()) | set(prod[d].keys()) | set(ad[d].keys())
        for r in ret[d]: skus.add(r['sku'])
        for sku in sorted(skus):
            p = prod[d].get(sku, {})
            rr = [x for x in ret[d] if x['sku'] == sku]
            refund = sum(num(x['refund']) for x in rr)
            w.writerow([d, sku,
                order[d]['agg'].get(sku, ''),
                ('%.2f' % p['amt']) if p else '',
                ('%g' % p['qty']) if p else '',
                ('%.2f' % p['avg']) if p else '',
                ('%g' % p['stock']) if p and p.get('stock') is not None else '',
                ('%.2f' % ad[d][sku]) if sku in ad[d] else '',
                inv_text(sku),
                len(rr) if rr else '',
                ('%g' % sum(num(x['num']) for x in rr)) if rr else '',
                ('%.2f' % refund) if rr else '',
                ';'.join(sorted(set(x['money'] + '/' + x['status'] for x in rr)))])
        summ.append([d, order[d]['total'], order[d]['rows'], len(order[d]['agg']),
            int(sum(v['qty'] for v in prod[d].values())),
            round(sum(v['amt'] for v in prod[d].values()), 2), len(prod[d]),
            round(sum(ad[d].values()), 2), len(ad[d]),
            len(ret[d]), round(sum(num(x['refund']) for x in ret[d]), 2), len(skus)])
with open(sum_path, 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f)
    w.writerow(['日期','订单页总销量(校验)','订单明细行数','订单SKU数','商品分析销量合计','商品分析销售额合计(MXN)','商品分析SKU数','广告花费合计(MXN)','广告SKU数','退货单数','退款金额合计(MXN)','当日出现SKU总数(并集)'])
    for r in summ: w.writerow(r)
    w.writerow(['合计', sum(r[1] for r in summ), sum(r[2] for r in summ), '',
                sum(r[4] for r in summ), round(sum(r[5] for r in summ), 2), '',
                round(sum(r[7] for r in summ), 2), '', sum(r[9] for r in summ),
                round(sum(r[10] for r in summ), 2), ''])
with open(inv_path, 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f)
    w.writerow(['SKU','商品类型','商品状态','可用库存','快照日期'])
    for r in inv_rows: w.writerow([r['sku'], r['type'], r['status'], '%g' % r['avail'], '2026-12-24'])
    w.writerow([])
    w.writerow(['SKU','商品类型','说明','按SKU去重后可用库存','快照日期'])
    for k in sorted(inv_map): w.writerow([k[0], k[1], '重复 listing 取最大值', '%g' % inv_map[k], '2026-12-24'])
print('main rows:', sum(1 for _ in open(main_path, encoding='utf-8-sig')) - 1)
for r in summ: print(r)
print('inv detail rows:', len(inv_rows), 'inv unique:', len(inv_map))

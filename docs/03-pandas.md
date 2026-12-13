# Part 3 · pandas และเครื่องมือจัดการข้อมูล 🐼

> ⏱️ 3.5 ชั่วโมง (รวมพัก 15 นาที) · ต้องผ่าน Part 2 มาก่อน

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/KittipoomNaknut/data-mining-course/blob/main/notebooks/Part3_Pandas.ipynb)

[⬅️ Part 2](02-python-basics.md) · [🏠 หน้าหลัก](../README.md) · [Part 4 ➡️](04-data-mining-techniques.md)

---

## 🎯 จบ Part นี้แล้วจะ…

- [ ] อ่านไฟล์ CSV เป็น DataFrame และ **สำรวจข้อมูลก่อนทำอะไร**
- [ ] เลือกคอลัมน์ กรองแถวด้วยหลายเงื่อนไข และเรียงลำดับ
- [ ] หาและแก้ปัญหาข้อมูลสกปรก 5 แบบที่เจอบ่อยในงานจริง
- [ ] สร้างคอลัมน์ใหม่ และใช้ function ของตัวเองกับทั้งคอลัมน์
- [ ] สรุปข้อมูลด้วย `groupby` และ `pivot_table`
- [ ] รวมสองตารางด้วย `merge`
- [ ] เลือกกราฟให้เหมาะกับคำถาม และบันทึกรูป
- [ ] เปรียบเทียบตัวเลขอย่าง **ยุติธรรม** (normalize ก่อนเทียบ)

## 🗓️ แผนการเรียน

| บท | หัวข้อ | เวลา | แบบฝึก |
|:---:|---|:---:|:---:|
| 0 | เชื่อม Drive + ดาวน์โหลดข้อมูล | 5 นาที | — |
| 1 | จาก list ของ dict สู่ DataFrame | 15 นาที | 1.1 |
| 2 | อ่านไฟล์และสำรวจข้อมูล 🔍 | 25 นาที | 2.1 |
| 3 | เลือกและกรองข้อมูล | 30 นาที | 3.1–3.2 |
| 4 | ทำความสะอาดข้อมูล 🧹 | 40 นาที | 4.1–4.5 |
| ☕ | พัก | 15 นาที | |
| 5 | สร้างคอลัมน์ใหม่ | 15 นาที | 5.1 |
| 6 | groupby และ pivot_table | 30 นาที | 6.1–6.2 |
| 7 | รวมตารางด้วย merge | 15 นาที | 7.1 |
| 8 | วาดกราฟ 📈 | 20 นาที | 8.1 |
| 9 | 🏆 มินิโปรเจกต์: รายงานผู้บริหาร | 30 นาที | P1–P5 |
| 10 | บันทึกไฟล์ลง Drive | 5 นาที | — |

> [!IMPORTANT]
> ต้องทำ **บทที่ 10 (บันทึกไฟล์)** ให้เสร็จ — Part 4 ใช้ไฟล์ `coffee_sales_clean.csv` ที่บันทึกตรงนี้

---

## 📘 สรุปเนื้อหา

### 1 · DataFrame คืออะไร

| pandas | คืออะไร | เทียบกับ Excel |
|---|---|---|
| `DataFrame` | ทั้งตาราง | ทั้งชีต |
| `Series` | คอลัมน์เดียว | หนึ่งคอลัมน์ |
| `index` | ป้ายกำกับแถว | เลขแถวด้านซ้าย |

```python
import pandas as pd
rows = [{"branch": "บางแสน", "seats": 30}, {"branch": "พัทยา", "seats": 24}]
t = pd.DataFrame(rows)
t["seats"].sum()      # ไม่ต้องเขียน loop เอง
```

### 2 · สำรวจก่อนเสมอ 🔍

| คำสั่ง | บอกอะไร |
|---|---|
| `df.head()` / `df.tail()` | ดูแถวแรก / สุดท้าย |
| `df.shape` | (จำนวนแถว, จำนวนคอลัมน์) |
| `df.info()` | ชื่อคอลัมน์ ชนิดข้อมูล จำนวนค่าที่ไม่หาย |
| `df.describe()` | สถิติสรุปของคอลัมน์ตัวเลข — **ดู min / max หาค่าแปลก** |
| `df.isna().sum()` | ค่าหายในแต่ละคอลัมน์ |
| `df["col"].nunique()` / `.unique()` / `.value_counts()` | ค่าที่ไม่ซ้ำ / นับแต่ละค่า |

> 💡 คอลัมน์ที่ควรเป็นตัวเลขแต่ `info()` บอกว่าเป็น `object` หรือ `str` → **มีบางแถวที่ไม่ใช่ตัวเลขปนอยู่**

### 3 · เลือกและกรอง

```python
df["cups"]                                   # คอลัมน์เดียว → Series
df[["date", "cups"]]                         # หลายคอลัมน์ → วงเล็บ 2 ชั้น
df[df["temp"] > 33]                          # กรองแถว
df[(df["branch"] == "พัทยา") & (df["temp"] > 33)]   # & = และ  | = หรือ  ← ต้องมีวงเล็บครอบแต่ละเงื่อนไข
df[df["branch"].isin(["บางแสน", "ศรีราชา"])]
df.loc[5, "cups"]                            # แถว+คอลัมน์ด้วยชื่อ
df.sort_values("cups", ascending=False)
```

> ⚠️ ใน pandas ใช้ `&` `|` ไม่ใช่ `and` `or`

### 4 · ทำความสะอาดข้อมูล 🧹

ปัญหาที่เจอบ่อยในข้อมูลจริง และเครื่องมือที่ใช้แก้:

| ปัญหา | ตรวจด้วย | แก้ด้วย |
|---|---|---|
| แถวซ้ำ | `df.duplicated().sum()` | `df.drop_duplicates()` |
| ข้อความไม่สม่ำเสมอ (ช่องว่าง, สะกดต่าง) | `.unique()`, `repr()` | `.str.strip()`, `.replace({...})` |
| ตัวเลขมีสัญลักษณ์ปน | `info()` บอกว่าเป็นข้อความ | `.str.replace()` + `.astype(int)` |
| วันที่เป็นข้อความ | `info()` | `pd.to_datetime()` |
| ค่าหาย | `.isna().sum()` | `.dropna()` หรือ `.fillna()` |
| ค่าผิดปกติ (outlier) | `describe()`, `sort_values()` | กรองเฉพาะช่วงที่เป็นไปได้ |

**หลักคิด**
1. ทำบน **สำเนา** `df = raw.copy()` เก็บต้นฉบับไว้เทียบเสมอ
2. ทุกการลบต้อง **อธิบายเหตุผลได้** และนับว่าลบไปกี่แถว
3. **ลบ vs เติม:** การเติมค่าหาย (`fillna`) คือการ "เดา" ข้อมูล ถ้าค่าหายมีไม่มาก การลบมักปลอดภัยกว่า ถ้าหายเยอะ การลบอาจทำให้ข้อมูลเอียง
4. หลังกรองแถวแล้วจะแก้คอลัมน์ต่อ ให้ใส่ `.copy()` ต่อท้ายเพื่อเลี่ยงคำเตือน `SettingWithCopyWarning`

### 5 · คอลัมน์ใหม่

```python
df["total"] = df["cups"] * df["price"]        # คำนวณทั้งคอลัมน์
df["month"] = df["date"].dt.month              # ดึงส่วนของวันที่ผ่าน .dt
df["level"] = df["temp"].apply(my_function)    # ใช้ function ของเรากับทุกแถว
```

### 6 · สรุปข้อมูล: Split → Apply → Combine

```mermaid
flowchart LR
    A["ตารางทั้งหมด"] -- "แบ่งตาม branch" --> B1["บางแสน"] & B2["ศรีราชา"] & B3["พัทยา"]
    B1 -- "sum()" --> C["ผลรวม<br/>3 แถว"]
    B2 -- "sum()" --> C
    B3 -- "sum()" --> C
```

```python
df.groupby("branch")["total"].sum()
df.groupby("menu")["cups"].agg(["sum", "mean", "max"])
df.groupby(["branch", "menu"])["total"].sum()          # หลายระดับ
df.pivot_table(index="branch", columns="menu", values="total", aggfunc="sum")
s.idxmax()                                              # ป้ายกำกับของค่ามากสุด
```

### 7 · merge (เหมือน VLOOKUP)

```python
price_list = pd.DataFrame({"menu": ["A", "B"], "cost": [10, 12]})
df.merge(price_list, on="menu")      # จับคู่ด้วยคอลัมน์ menu
```

> ⚠️ ถ้าค่าในคอลัมน์ที่ใช้จับคู่สะกดไม่ตรงกันแม้แต่ช่องว่างเดียว แถวนั้นจะ **หายไปเงียบๆ** — อีกเหตุผลที่ต้องทำความสะอาดก่อน

### 8 · เลือกกราฟให้ตรงคำถาม

| อยากเห็นอะไร | กราฟ | คำสั่ง |
|---|---|---|
| แนวโน้มตามเวลา | เส้น | `.plot.line()` |
| เปรียบเทียบกลุ่ม | แท่ง | `.plot.bar()` / `.plot.barh()` |
| การกระจายของค่า | ฮิสโตแกรม | `.plot.hist()` |
| การกระจายแยกกลุ่ม | กล่อง | `.boxplot(column=..., by=...)` |
| ความสัมพันธ์ 2 ตัวแปร | จุด | `.plot.scatter(x=..., y=...)` |

```python
plt.savefig("figures/ชื่อรูป.png", dpi=150, bbox_inches="tight")   # ต้องอยู่ก่อน plt.show()
```

### 9 · เปรียบเทียบอย่างยุติธรรม ⚖️

ก่อนสรุปว่า "A ดีกว่า B" ให้ถามว่า **ฐานเท่ากันไหม** — จำนวนวัน จำนวนสาขา จำนวนลูกค้า
ถ้าไม่เท่า ให้เทียบ **ค่าเฉลี่ยต่อหน่วย** (ต่อวัน ต่อสาขา ต่อคน) แทนยอดรวม

---

## 🧾 Cheat Sheet

| งาน | คำสั่ง |
|---|---|
| อ่าน / บันทึก | `pd.read_csv()` · `.to_csv(index=False)` |
| สำรวจ | `.head()` `.shape` `.info()` `.describe()` `.isna().sum()` `.value_counts()` |
| เลือก / กรอง | `df["c"]` · `df[cond]` · `&` `\|` · `.isin()` · `.loc[]` · `.sort_values()` |
| ทำความสะอาด | `.drop_duplicates()` `.dropna()` `.fillna()` `.str.strip()` `.replace()` `.astype()` `pd.to_datetime()` |
| คอลัมน์ใหม่ | `df["new"] = …` · `.dt.month` · `.apply(func)` |
| สรุป | `.groupby().agg()` · `.pivot_table()` · `.idxmax()` |
| รวมตาราง | `.merge(on=…)` |
| กราฟ | `.plot.line()` `.plot.bar()` `.plot.hist()` `.plot.scatter()` `.boxplot()` |

## 🧩 เคล็ดลับเวลาทำแบบฝึก

- แบบฝึกบท 4 ทำ **ต่อเนื่องบนตัวแปร `df` ตัวเดียว** ถ้าพลาดกลางทาง ให้รันตั้งแต่ `df = raw.copy()` ใหม่
- `KeyError: 'xxx'` = สะกดชื่อคอลัมน์ผิด ลอง `df.columns` ดู
- กรองหลายเงื่อนไขแล้ว Error? ตรวจว่ามีวงเล็บครอบแต่ละเงื่อนไขครบ
- กราฟภาษาไทยเป็นสี่เหลี่ยม? รันเซลล์แรกใหม่ (มันโหลดฟอนต์ไทยให้)

## 📝 ทบทวนตัวเอง

1. ทำไมคอลัมน์ตัวเลขถึงถูกอ่านเป็นข้อความได้? ตรวจยังไง?
2. ถ้าลบแถวที่มีค่าหายไป 40% ของข้อมูล จะเกิดปัญหาอะไรได้บ้าง?
3. `groupby("branch")["x"].sum()` กับ `pivot_table(index="branch", values="x", aggfunc="sum")` ต่างกันไหม?
4. ยกตัวอย่างการเปรียบเทียบที่ "ไม่ยุติธรรม" ในข่าวหรือชีวิตจริงมา 1 ตัวอย่าง

## 📎 อ่านเพิ่ม

- [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [pandas: Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [pandas: Group by — split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html)

---

[⬅️ Part 2](02-python-basics.md) · [🏠 หน้าหลัก](../README.md) · [Part 4 ➡️](04-data-mining-techniques.md)

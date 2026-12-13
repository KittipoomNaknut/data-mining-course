<div align="center">

<img src="assets/banner.svg" alt="ขุดทองจากข้อมูล — Data Mining" width="100%">

# ⛏️ Data Mining: ขุดทองจากข้อมูล

**คอร์ส Data Mining เบื้องต้น ตั้งแต่ Python ศูนย์ จนถึงการให้คอมพิวเตอร์หารูปแบบเอง**
เรียนบน Google Colab · ไม่ต้องติดตั้งโปรแกรม · ใช้ข้อมูลร้านกาแฟ 3 สาขาในชลบุรีตลอดทั้งคอร์ส

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![scikit--learn](https://img.shields.io/badge/scikit--learn-1.x-F7931E?logo=scikitlearn&logoColor=white)
![Colab](https://img.shields.io/badge/Google%20Colab-ready-F9AB00?logo=googlecolab&logoColor=white)
![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey)

</div>

---

## 📚 สารบัญ

- [เริ่มตรงนี้](#-เริ่มตรงนี้)
- [เนื้อหาทั้งคอร์ส](#-เนื้อหาทั้งคอร์ส)
- [เรื่องเล่าของคอร์ส: ร้านกาแฟบางแสน](#-เรื่องเล่าของคอร์ส-ร้านกาแฟบางแสน)
- [วิธีเรียนให้ได้ผล](#-วิธีเรียนให้ได้ผล)
- [โครงสร้าง repo](#-โครงสร้าง-repo)
- [เอกสารเพิ่มเติม](#-เอกสารเพิ่มเติม)
- [ถามคำถาม / แจ้งปัญหา](#-ถามคำถาม--แจ้งปัญหา)

---

## 🚀 เริ่มตรงนี้

1. มี **บัญชี Gmail** (ใช้เข้า Google Colab และเก็บงานใน Google Drive)
2. อ่าน **[คู่มือเตรียมตัว (00-setup)](docs/00-setup.md)** — 5 นาที รู้จัก Colab และวิธีบันทึกงาน
3. กดปุ่ม **Open in Colab** ของ Part ที่เรียน ⬇️ แล้ว **File → Save a copy in Drive** ก่อนเริ่มพิมพ์ทุกครั้ง

> [!IMPORTANT]
> notebook ที่เปิดจากปุ่มด้านล่างเป็น **ต้นฉบับ** ถ้าพิมพ์โดยไม่ Save a copy งานจะ **ไม่ถูกบันทึก**

---

## 🗺️ เนื้อหาทั้งคอร์ส

| Part | หัวข้อ | สิ่งที่จะทำได้ | คู่มือ | Notebook | เวลา |
|:---:|---|---|:---:|:---:|:---:|
| **1** | Data Mining คืออะไร | อธิบายว่า Data Mining ช่วยธุรกิจตัดสินใจอย่างไร และแยกงาน 4 แบบได้ | [📖 อ่าน](docs/01-intro-data-mining.md) | [🖼️ สไลด์](docs/01-intro-data-mining.md#-สไลด์) | 1.5–2 ชม. |
| **2** | Python พื้นฐาน | ใช้ตัวแปร if loop list dict function กับข้อมูลยอดขาย | [📖 อ่าน](docs/02-python-basics.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/KittipoomNaknut/data-mining-course/blob/main/notebooks/Part2_Python_Basics.ipynb) | 3.5 ชม. |
| **3** | pandas และเครื่องมือ | อ่าน ทำความสะอาด สรุป รวมตาราง และวาดกราฟข้อมูลจริง | [📖 อ่าน](docs/03-pandas.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/KittipoomNaknut/data-mining-course/blob/main/notebooks/Part3_Pandas.ipynb) | 3.5 ชม. |
| **4** | ลงมือขุด | Regression, Classification, Clustering, Association ด้วย scikit-learn | [📖 อ่าน](docs/04-data-mining-techniques.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/KittipoomNaknut/data-mining-course/blob/main/notebooks/Part4_Mining.ipynb) | 3.5 ชม. |
| **5** | *เร็วๆ นี้* | — | — | — | — |

```mermaid
flowchart LR
    P1["Part 1<br/>Data Mining คืออะไร"] --> P2["Part 2<br/>Python พื้นฐาน"]
    P2 --> P3["Part 3<br/>pandas<br/>ทำความสะอาดข้อมูล"]
    P3 -- "coffee_sales_clean.csv" --> P4["Part 4<br/>ลงมือขุด<br/>4 เทคนิค"]
    P4 --> P5["Part 5<br/>เร็วๆ นี้"]
```

---

## ☕ เรื่องเล่าของคอร์ส: ร้านกาแฟบางแสน

ทั้งคอร์สใช้โจทย์เดียว เพื่อให้โฟกัสที่ **วิธีคิด** ไม่ต้องเริ่มทำความเข้าใจโจทย์ใหม่ทุกบท

| Part | ร้านเราอยู่ตรงไหน | คำถามที่ตอบ |
|---|---|---|
| 2 | ร้านเดียว ข้อมูล 7 วันใน list | สัปดาห์นี้ขายได้เท่าไร วันไหนไม่ถึงเป้า |
| 3 | 3 สาขา (บางแสน ศรีราชา พัทยา) 2 เดือน **ข้อมูลสกปรก** | สาขาไหนรายได้ดี เดือนไหนดีกว่ากัน อากาศร้อนช่วยขายไหม |
| 4 | ข้อมูลสะอาดจาก Part 3 + บิลขาย | พรุ่งนี้ขายได้กี่แก้ว วันไหนขายดี วันขายมีกี่แบบ ลูกค้าซื้ออะไรคู่กัน |

> ข้อมูลทั้งหมดเป็น **ข้อมูลจำลอง** สร้างขึ้นเพื่อการเรียนการสอน ไม่ใช่ข้อมูลของร้านจริง

---

## 🧭 วิธีเรียนให้ได้ผล

- **รันทีละเซลล์ ตามลำดับ** (`Shift + Enter`) — แต่ละบทใช้ผลจากบทก่อน
- ช่องที่เขียน `None  # ✏️ แก้ตรงนี้` คือแบบฝึก เติมแล้วรัน **ตัวตรวจอัตโนมัติ** จะบอกผล

  | สัญลักษณ์ | ความหมาย |
  |:---:|---|
  | ⏳ | ยังไม่ได้ทำ |
  | ✅ | ถูกต้อง |
  | ❌ | ยังไม่ถูก (มี 💡 คำใบ้ให้) |

- ตัวตรวจเก็บคำตอบเป็น **รหัส** จึงไม่มีเฉลยให้แอบดู — ติดตรงไหนให้อ่าน 💡 คำใบ้ อ่านคู่มือของ Part นั้น หรือถาม TA
- เจอ Error อย่าตกใจ อ่าน **บรรทัดสุดท้าย** ก่อนเสมอ ดูตารางใน [FAQ](docs/faq.md#-error-ที่เจอบ่อย)
- Part 3–4 จะเก็บไฟล์ไว้ใน Google Drive ของเราเองที่ `MyDrive/DataMining_Workspace/` → [อ่านเหตุผล](docs/00-setup.md#-โฟลเดอร์ทำงานใน-google-drive)

---

## 📁 โครงสร้าง repo

```
data-mining-course/
├── README.md                     ← หน้านี้
├── docs/                         ← คู่มือการเรียนแต่ละ Part (อ่านก่อน/หลังเรียน)
│   ├── 00-setup.md               ← เตรียมตัว: Colab, Drive, โฟลเดอร์ทำงาน
│   ├── 01-intro-data-mining.md   ← Part 1 + ลิงก์สไลด์
│   ├── 02-python-basics.md       ← Part 2
│   ├── 03-pandas.md              ← Part 3
│   ├── 04-data-mining-techniques.md ← Part 4 (มีทฤษฎีและสูตร)
│   ├── glossary.md               ← อภิธานศัพท์ ไทย–อังกฤษ
│   └── faq.md                    ← คำถามที่พบบ่อย + Error ที่เจอบ่อย
├── notebooks/                    ← แบบฝึกบน Colab (กด Open in Colab จากตารางด้านบน)
│   ├── Part2_Python_Basics.ipynb
│   ├── Part3_Pandas.ipynb
│   └── Part4_Mining.ipynb
├── data/
│   ├── coffee_sales_raw.csv      ← ข้อมูลดิบที่ Part 3 ดาวน์โหลดอัตโนมัติ
│   └── README.md                 ← พจนานุกรมข้อมูล
├── tools/
│   └── check_repo.py             ← ตัวตรวจ repo (ใช้ใน GitHub Actions)
└── assets/                       ← รูปประกอบ
```

---

## 📎 เอกสารเพิ่มเติม

| เรื่อง | ลิงก์ |
|---|---|
| คู่มือ Python อย่างเป็นทางการ | [docs.python.org/3/tutorial](https://docs.python.org/3/tutorial/) |
| คู่มือ pandas | [pandas.pydata.org/docs](https://pandas.pydata.org/docs/user_guide/index.html) |
| 10 minutes to pandas | [pandas.pydata.org/…/10min](https://pandas.pydata.org/docs/user_guide/10min.html) |
| คู่มือ scikit-learn | [scikit-learn.org/stable/user_guide](https://scikit-learn.org/stable/user_guide.html) |
| แนะนำ Google Colab | [colab.research.google.com](https://colab.research.google.com/notebooks/intro.ipynb) |
| อภิธานศัพท์ของคอร์ส | [docs/glossary.md](docs/glossary.md) |

---

## 💬 ถามคำถาม / แจ้งปัญหา

- ถามในห้องเรียนหรือถาม TA ได้เสมอ
- เจอปัญหากับ notebook (ตัวตรวจผิด, ลิงก์เสีย, ดาวน์โหลดข้อมูลไม่ได้) → เปิด **[Issue](https://github.com/KittipoomNaknut/data-mining-course/issues/new/choose)**
- ⚠️ **อย่าโพสต์โค้ดคำตอบแบบฝึกใน Issue** — ให้เล่าว่าลองอะไรไปแล้ว และ Error ขึ้นว่าอะไร

---

<div align="center">

จัดทำโดย **กิตติภูมิ นาคนัตถ์** ([@KittipoomNaknut](https://github.com/KittipoomNaknut)) · ผู้ช่วยสอน สาขาวิชาสถิติประยุกต์ มจพ.

เนื้อหาเผยแพร่ภายใต้สัญญาอนุญาต [CC BY-NC-SA 4.0](LICENSE.md)

</div>

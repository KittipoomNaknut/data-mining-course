# ❓ คำถามที่พบบ่อย (FAQ)

[🏠 หน้าหลัก](../README.md) · [00 เตรียมตัว](00-setup.md)

---

## 💾 บันทึกงาน และ Google Drive

<details>
<summary><b>ทำงานไปแล้ว ปิดหน้าเว็บ กลับมางานหายหมด</b></summary>

ส่วนใหญ่เกิดจากพิมพ์ใน notebook ต้นฉบับ (ที่เปิดจาก GitHub) โดยไม่ได้ **File → Save a copy in Drive**
ครั้งต่อไปให้ Save a copy ก่อนเริ่ม แล้วเปิดไฟล์จาก Google Drive → `Colab Notebooks` · ดู [00-setup ข้อ 2](00-setup.md#2--เปิด-notebook-และบันทึกสำเนาของตัวเอง-)
</details>

<details>
<summary><b>หาไฟล์ที่ Save a copy ไว้ไม่เจอ</b></summary>

เปิด [drive.google.com](https://drive.google.com) → **My Drive → Colab Notebooks** ชื่อไฟล์ขึ้นต้นด้วย `Copy of …`
</details>

<details>
<summary><b>กดอนุญาต Drive แล้วขึ้น Error / ค้าง</b></summary>

1. ตรวจว่าเลือก **บัญชีเดียวกับที่เปิด Colab อยู่**
2. ต้องติ๊กอนุญาต **ทุกช่อง** ในหน้าขอสิทธิ์
3. ลอง **Runtime → Restart session** แล้วรันเซลล์แรกใหม่
4. ถ้ายังไม่ได้ แก้เป็น `USE_DRIVE = False` แล้วเรียนต่อไปก่อน
</details>

<details>
<summary><b>Part 4 ขึ้นว่า FileNotFoundError: ไม่พบ coffee_sales_clean.csv</b></summary>

Part 4 ใช้ไฟล์ที่บันทึกตอนจบ Part 3 (บทที่ 10) แก้ได้ 2 ทาง
- กลับไปทำ Part 3 ให้ถึงบทที่ 10 แล้วรันเซลล์บันทึกไฟล์
- ขอไฟล์ `coffee_sales_clean.csv` จาก TA แล้วลากใส่โฟลเดอร์ `DataMining_Workspace/data/` ในแถบ 📁 ด้านซ้ายของ Colab

แล้วรันเซลล์แรกของ Part 4 ใหม่
</details>

<details>
<summary><b>Part 3 ดาวน์โหลดข้อมูลไม่ได้</b></summary>

ดาวน์โหลด [`data/coffee_sales_raw.csv`](../data/coffee_sales_raw.csv) จากหน้า GitHub นี้ (กดปุ่ม ⬇️ Download raw file)
แล้วลากใส่โฟลเดอร์ `DataMining_Workspace/data/` ใน Colab จากนั้นรันเซลล์แรกใหม่
</details>

---

## ✅ ตัวตรวจคำตอบ

<details>
<summary><b>มั่นใจว่าตอบถูก แต่ตัวตรวจขึ้น ❌</b></summary>

ตรวจตามลำดับนี้
1. **ชนิดข้อมูล** — ตัวตรวจแสดงค่าที่เราได้ ถ้ามีเครื่องหมายคำพูด `'…'` แปลว่ายังเป็นข้อความ
2. **การปัดทศนิยม** — โจทย์ให้ปัดกี่ตำแหน่ง? ใช้ `round(ค่า, n)`
3. **ช่องว่าง / ตัวสะกด** ในข้อความ ต้องตรงทุกตัวอักษร
4. **ลำดับใน list** — โจทย์ให้เรียงไหม
5. **รันเซลล์ก่อนหน้าครบหรือยัง** — ลอง Runtime → Restart session and run all
6. ใช้ `random_state` ตามโจทย์หรือเปล่า (Part 4)
</details>

<details>
<summary><b>ขอดูเฉลยได้ไหม</b></summary>

ตัวตรวจเก็บคำตอบเป็นรหัส (hash) จึงไม่มีเฉลยใน notebook — ตั้งใจให้เป็นแบบนี้ เพื่อให้ได้ฝึกคิดเอง 🙂
ติดตรงไหนให้อ่าน 💡 คำใบ้ อ่านคู่มือของ Part นั้น หรือถาม TA ในคาบ
</details>

---

## 🐞 Error ที่เจอบ่อย

| Error | แปลว่า | แก้ยังไง |
|---|---|---|
| `SyntaxError` | เขียนผิดไวยากรณ์ | ดูวงเล็บ / เครื่องหมายคำพูด / `:` ท้าย `if` `for` `def` |
| `IndentationError` | ย่อหน้าผิด | บรรทัดข้างใน `if` `for` `def` ต้องย่อหน้า 4 ช่องว่างเท่ากัน |
| `NameError: name 'x' is not defined` | ไม่รู้จักชื่อ | สะกดผิด? ตัวพิมพ์เล็ก-ใหญ่? **ยังไม่ได้รันเซลล์ที่สร้างตัวแปร?** |
| `TypeError: can only concatenate str …` | เอาข้อความบวกตัวเลข | แปลงด้วย `str()` / `int()` หรือใช้ f-string |
| `TypeError: 'NoneType' object …` | ตัวแปรยังเป็น `None` | ยังไม่ได้ทำแบบฝึกข้อก่อนหน้า |
| `KeyError: 'xxx'` | ไม่มีคอลัมน์/คีย์ชื่อนี้ | ดู `df.columns` หรือ `d.keys()` |
| `IndexError: list index out of range` | ตำแหน่งเกิน | index เริ่มที่ 0 ตัวสุดท้ายคือ `len - 1` |
| `ValueError: could not convert string to float` | แปลงข้อความเป็นตัวเลขไม่ได้ | มีตัวอักษร/สัญลักษณ์ปนอยู่ ต้องลบออกก่อน |
| `ValueError: Input contains NaN` | มีค่าหายส่งเข้าโมเดล | จัดการค่าหายก่อน |
| `ModuleNotFoundError` | ไม่มีไลบรารี | รัน `!pip install ชื่อไลบรารี` |
| `FileNotFoundError` | หาไฟล์ไม่เจอ | ดูว่าไฟล์อยู่ในโฟลเดอร์ที่ถูก และรันเซลล์แรกแล้ว |

---

## 📊 กราฟ

<details>
<summary><b>ภาษาไทยในกราฟเป็นสี่เหลี่ยม □□□</b></summary>

รันเซลล์แรกของ notebook ใหม่ (มันโหลดฟอนต์ Sarabun ให้) ถ้ายังไม่หาย ให้ **Runtime → Restart session** แล้วรันใหม่ทั้งหมด
</details>

<details>
<summary><b>บันทึกรูปแล้วได้รูปว่างเปล่า</b></summary>

ต้องเรียก `plt.savefig(...)` **ก่อน** `plt.show()`
</details>

---

## 💻 Colab

<details>
<summary><b>Colab ขึ้นว่า "Runtime disconnected"</b></summary>

ปล่อยไว้นานเกินไปโดยไม่ได้ใช้ ตัวแปรทั้งหมดหาย → รันใหม่ตั้งแต่เซลล์แรก (งานที่พิมพ์ไว้ไม่หาย ถ้า Save a copy แล้ว)
</details>

<details>
<summary><b>รันเซลล์แล้วไม่มีอะไรเกิดขึ้น / ค้างนาน</b></summary>

ดูว่ามีเซลล์อื่นกำลังรันอยู่ไหม (มีไอคอนหมุน) กด ⏹️ หยุด หรือ **Runtime → Interrupt execution**
</details>

---

ยังไม่เจอคำตอบ? ถาม TA หรือเปิด [Issue](https://github.com/KittipoomNaknut/data-mining-course/issues/new/choose)

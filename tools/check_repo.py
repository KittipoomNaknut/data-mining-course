"""ตรวจความเรียบร้อยของ repo ก่อนเผยแพร่ (ใช้ใน GitHub Actions และรันเองได้)

    python tools/check_repo.py

ตรวจ 4 เรื่อง
1. ไม่มีไฟล์เฉลยหลุดเข้ามา (ชื่อไฟล์ / โค้ดที่เป็นเฉลย)
2. notebook ทุกไฟล์เป็น JSON ที่ถูกต้อง และไม่มี output ค้าง (กันผลลัพธ์ที่เป็นคำตอบติดมา)
3. ตัวตรวจ check() ทุกจุดเก็บคำตอบเป็นรหัส hash เท่านั้น ไม่ใช่ค่าจริง
4. ลิงก์ภายในไฟล์ markdown ชี้ไปยังไฟล์ที่มีอยู่จริง
"""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HASH = re.compile(r"^[0-9a-f]{16}$")
FORBIDDEN_NAME = re.compile(r"(solution|เฉลย|answer)", re.IGNORECASE)
FORBIDDEN_CODE = ["def clean(", "def make_raw(", "def make_baskets_answer"]

errors = []

def err(msg):
    errors.append(msg)
    print("❌", msg)

# 1 · ชื่อไฟล์ ------------------------------------------------------------
for p in ROOT.rglob("*"):
    if ".git" in p.parts or p.is_dir():
        continue
    if FORBIDDEN_NAME.search(p.name) and p.name != "check_repo.py":
        err(f"ชื่อไฟล์ดูเหมือนเฉลย: {p.relative_to(ROOT)}")

# 2–3 · notebook -----------------------------------------------------------
nbs = sorted((ROOT / "notebooks").glob("*.ipynb"))
if not nbs:
    err("ไม่พบ notebook ในโฟลเดอร์ notebooks/")
for nb_path in nbs:
    rel = nb_path.relative_to(ROOT)
    try:
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(f"{rel}: JSON เสีย ({e})")
        continue
    if nb.get("nbformat") != 4:
        err(f"{rel}: ไม่ใช่ nbformat 4")
    n_checks = n_todo = 0
    for i, cell in enumerate(nb.get("cells", [])):
        src = "".join(cell.get("source", []))
        if "ฉบับเฉลย" in src:
            err(f"{rel} เซลล์ {i}: พบคำว่า 'ฉบับเฉลย' — นี่คือไฟล์เฉลย!")
        if cell.get("cell_type") != "code":
            continue
        if cell.get("outputs"):
            err(f"{rel} เซลล์ {i}: มี output ค้างอยู่ (ให้ Clear all outputs ก่อน commit)")
        for bad in FORBIDDEN_CODE:
            if bad in src:
                err(f"{rel} เซลล์ {i}: พบโค้ดที่ไม่ควรอยู่ในฉบับนักศึกษา `{bad}`")
        n_todo += len(re.findall(r"(=\s*None\s*#\s*✏️|#\s*✏️\s*(เขียน|สร้าง|ลอง))", src))
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue  # เซลล์ 'ซ่อมโค้ด' ตั้งใจให้ผิดไวยากรณ์
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "check" and len(node.args) >= 2:
                n_checks += 1
                key = node.args[1]
                if not (isinstance(key, ast.Constant) and isinstance(key.value, str) and HASH.match(key.value)):
                    err(f"{rel} เซลล์ {i} บรรทัด {node.lineno}: check() ไม่ได้ใช้รหัส hash — คำตอบอาจหลุด")
    print(f"✔ {rel}: ตัวตรวจ {n_checks} จุด · ช่องแบบฝึก {n_todo} ช่อง")
    if n_todo < 3:
        err(f"{rel}: พบช่องแบบฝึกที่ยังว่าง (None  # ✏️) แค่ {n_todo} ช่อง — อาจเป็นฉบับเฉลย")

# 4 · ลิงก์ภายใน markdown ---------------------------------------------------
LINK = re.compile(r"\]\(([^)\s]+)\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    for target in LINK.findall(md.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = target.split("#")[0]
        if path and not (md.parent / path).resolve().exists():
            err(f"{md.relative_to(ROOT)}: ลิงก์เสีย → {target}")

print()
if errors:
    print(f"พบปัญหา {len(errors)} จุด")
    sys.exit(1)
print("✅ ผ่านทุกข้อ — พร้อมเผยแพร่")

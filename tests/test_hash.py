"""
tests/test_hash.py
ทดสอบ SHA-256 hashing
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from crypto.hash import hash_file, verify_file_hash

# สร้างไฟล์ทดสอบ
with open("test_sample.txt", "w", encoding="utf-8") as f:
    f.write("สวัสดีจาก Bikini Bottom!")

# hash ไฟล์ต้นฉบับ
h = hash_file("test_sample.txt")
print(f"Hash ต้นฉบับ : {h}")
print(f"ตรวจสอบ     : {verify_file_hash('test_sample.txt', h)}  ← ควรเป็น True")

# แก้ไขไฟล์
with open("test_sample.txt", "a", encoding="utf-8") as f:
    f.write(" TAMPERED!")

print(f"หลังแก้ไข   : {verify_file_hash('test_sample.txt', h)}  ← ควรเป็น False")
"""
tests/test_blockchain.py
ทดสอบ Blockchain
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from blockchain.chain import Blockchain

# 1. สร้าง blockchain
bc = Blockchain()
print("✅ สร้าง Blockchain สำเร็จ (Genesis block พร้อมแล้ว)")

# 2. เพิ่ม event
bc.add_event("FILE_SIGNED", {
    "filename": "secret.txt",
    "hash": "e76561cf...",
    "signer": "Kanyavan"
})
print("✅ เพิ่ม FILE_SIGNED event สำเร็จ")

bc.add_event("VERIFY_PASS", {
    "filename": "secret.txt",
    "verifier": "Jantarat",
    "result": "valid"
})
print("✅ เพิ่ม VERIFY_PASS event สำเร็จ")

bc.add_event("TAMPER_DETECTED", {
    "filename": "secret.txt",
    "expected_hash": "e76561cf...",
    "actual_hash": "000000ff..."
})
print("✅ เพิ่ม TAMPER_DETECTED event สำเร็จ")

# 3. แสดง chain
print("\n--- Chain ทั้งหมด ---")
bc.print_chain()

# 4. ตรวจสอบความสมบูรณ์
print(f"\n✅ Chain valid: {bc.is_valid()}  ← ควรเป็น True")

# 5. จำลองการแก้ไข block (attack!)
bc.chain[1].data["signer"] = "HACKER"
print(f"✅ หลังถูกแก้ไข: {bc.is_valid()}  ← ควรเป็น False")
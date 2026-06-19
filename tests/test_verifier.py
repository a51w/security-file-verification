"""
tests/test_verifier.py
ทดสอบ Verification System
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from crypto.rsa_sign import generate_key_pair
from verify.verifier import sign_file, verify_file, get_audit_log, is_blockchain_valid

# 1. สร้าง key pair
private_key, public_key = generate_key_pair()
print("✅ สร้าง key pair สำเร็จ")

# 2. สร้างไฟล์ทดสอบ
with open("important.txt", "w", encoding="utf-8") as f:
    f.write("Krabby Patty Secret Formula!")

# 3. เซ็นไฟล์
print("\n--- Sign File ---")
result = sign_file("important.txt", private_key, "Kanyavan")

# 4. ตรวจสอบไฟล์ปกติ
print("\n--- Verify ปกติ ---")
verify_file("important.txt", result["hash"],
            result["signature"], public_key, "Jantarat")

# 5. แก้ไขไฟล์แล้วตรวจใหม่
print("\n--- Verify หลังถูกแก้ไข ---")
with open("important.txt", "a", encoding="utf-8") as f:
    f.write(" (แก้โดย Plankton!)")

verify_file("important.txt", result["hash"],
            result["signature"], public_key, "Jantarat")

# 6. ดู Audit Log
print("\n--- Audit Log ---")
for event in get_audit_log():
    print(f"  Block #{event['index']} [{event['event_type']}] → {event['data']['filename']}")

# 7. ตรวจสอบ blockchain
print(f"\n✅ Blockchain valid: {is_blockchain_valid()}")
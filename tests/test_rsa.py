"""
tests/test_rsa.py
ทดสอบ RSA signing
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from crypto.hash import hash_file
from crypto.rsa_sign import generate_key_pair, sign_hash, verify_signature

# 1. สร้าง key pair
private_key, public_key = generate_key_pair()
print("✅ สร้าง key pair สำเร็จ")

# 2. hash ไฟล์
h = hash_file("test_sample.txt")
print(f"✅ Hash: {h[:20]}...")

# 3. เซ็นชื่อ
signature = sign_hash(private_key, h)
print(f"✅ Signature: {len(signature)} bytes")

# 4. ตรวจสอบ signature ถูกต้อง
result = verify_signature(public_key, h, signature)
print(f"✅ Verify ปกติ: {result}  ← ควรเป็น True")

# 5. ลองเปลี่ยน hash แล้วตรวจใหม่
fake_hash = "0000000000000000000000000000000000000000000000000000000000000000"
result2 = verify_signature(public_key, fake_hash, signature)
print(f"✅ Verify hash ปลอม: {result2}  ← ควรเป็น False")
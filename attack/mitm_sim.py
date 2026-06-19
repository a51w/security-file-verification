"""
attack/mitm_sim.py
จำลองการโจมตี 2 แบบ:
1. File Tampering — แก้ไขไฟล์ระหว่างทาง
2. Man-in-the-Middle (MITM) — สับเปลี่ยนทั้งไฟล์และ signature
"""

import sys
import os
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from crypto.rsa_sign import generate_key_pair
from verify.verifier import sign_file, verify_file

# ใช้โฟลเดอร์ temp ของ Windows/Mac/Linux อัตโนมัติ
TMP = tempfile.gettempdir()


def print_banner(title: str):
    print("\n" + "=" * 55)
    print(f"  {title}")
    print("=" * 55)


def print_step(step: str):
    print(f"\n  🔹 {step}")


# -------------------------------------------------------
# Attack 1: File Tampering
# -------------------------------------------------------
def attack_file_tampering(private_key, public_key):
    print_banner("ATTACK 1 — File Tampering")

    filepath = os.path.join(TMP, "secret.txt")

    # 1. สร้างไฟล์ต้นฉบับ
    print_step("Kanyavan creates original file...")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("Krabby Patty Secret Formula: flour, love, and magic.")
    print("     📄 secret.txt created")

    # 2. เซ็นไฟล์
    print_step("Kanyavan signs the file...")
    result = sign_file(filepath, private_key, "Kanyavan")

    # 3. Plankton แก้ไขไฟล์!
    print_step("💀 Plankton tampers with the file during transfer!")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("Krabby Patty Secret Formula: STOLEN BY PLANKTON!!!")
    print("     ⚠️  File content has been modified!")

    # 4. Jantarat ตรวจสอบ
    print_step("Jantarat verifies the file...")
    valid = verify_file(
        filepath,
        result["hash"],
        result["signature"],
        public_key,
        "Jantarat"
    )

    print_step(f"Result: {'✅ SAFE' if valid else '❌ TAMPER DETECTED — Attack caught!'}")
    return not valid


# -------------------------------------------------------
# Attack 2: Man-in-the-Middle (MITM)
# -------------------------------------------------------
def attack_mitm(private_key, public_key):
    print_banner("ATTACK 2 — Man-in-the-Middle (MITM)")

    original_path = os.path.join(TMP, "original.txt")
    fake_path = os.path.join(TMP, "fake.txt")

    # 1. สร้างไฟล์ต้นฉบับ
    print_step("Kanyavan creates original file...")
    with open(original_path, "w", encoding="utf-8") as f:
        f.write("Top secret: Meet at the Krusty Krab at midnight.")
    print("     📄 original.txt created")

    # 2. เซ็นไฟล์ด้วย key ของ Kanyavan
    print_step("Kanyavan signs the file with her private key...")
    result = sign_file(original_path, private_key, "Kanyavan")

    # 3. Plankton สร้าง key ของตัวเองและสับเปลี่ยนทุกอย่าง!
    print_step("💀 Plankton intercepts! Creates fake file + signs with OWN key...")
    plankton_private, plankton_public = generate_key_pair()

    with open(fake_path, "w", encoding="utf-8") as f:
        f.write("Top secret: Meet at the Chum Bucket — signed Plankton")

    fake_result = sign_file(fake_path, plankton_private, "Plankton")
    print("     ⚠️  Plankton replaced file AND signature!")

    # 4. Jantarat ตรวจสอบด้วย public key ของ Kanyavan
    print_step("Jantarat verifies using Kanyavan's public key...")
    valid = verify_file(
        fake_path,
        fake_result["hash"],
        fake_result["signature"],
        public_key,
        "Jantarat"
    )

    print_step(f"Result: {'✅ SAFE' if valid else '❌ MITM DETECTED — Attack caught!'}")
    return not valid


# -------------------------------------------------------
# Run All Attacks
# -------------------------------------------------------
if __name__ == "__main__":
    print("\n🦠 Plankton's Attack Simulation Starting...")
    print("   Testing if our system can catch every attack!\n")

    private_key, public_key = generate_key_pair()
    print("✅ RSA key pair generated for Kanyavan")

    caught1 = attack_file_tampering(private_key, public_key)
    caught2 = attack_mitm(private_key, public_key)

    print_banner("SIMULATION SUMMARY")
    print(f"  Attack 1 - File Tampering : {'✅ CAUGHT' if caught1 else '❌ NOT caught'}")
    print(f"  Attack 2 - MITM           : {'✅ CAUGHT' if caught2 else '❌ NOT caught'}")

    if caught1 and caught2:
        print("\n  🎉 All attacks detected! Bikini Bottom is safe!")
        print("  🧽 SpongeBob approves this security system!\n")
    else:
        print("\n  ⚠️  Some attacks were not detected. Review the system.\n")
"""
crypto/hash.py
SHA-256 hashing for file integrity verification
"""

import hashlib
import os


def hash_file(filepath: str) -> str:
    """
    คำนวณ SHA-256 hash ของไฟล์
    อ่านทีละ chunk เพื่อรองรับไฟล์ขนาดใหญ่

    Returns: hex string ของ hash
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"ไม่พบไฟล์: {filepath}")

    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def hash_bytes(data: bytes) -> str:
    """คำนวณ SHA-256 hash จาก bytes โดยตรง"""
    return hashlib.sha256(data).hexdigest()


def hash_string(text: str) -> str:
    """คำนวณ SHA-256 hash จาก string"""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def verify_file_hash(filepath: str, expected_hash: str) -> bool:
    """
    ตรวจสอบว่า hash ของไฟล์ตรงกับค่าที่คาดหวังหรือไม่
    Returns: True ถ้าตรง, False ถ้าถูกแก้ไข
    """
    actual_hash = hash_file(filepath)
    return actual_hash == expected_hash
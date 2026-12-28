"""Hàm chuỗi dùng chung."""

import re
import unicodedata

QUOTES = str.maketrans({"“": '"', "”": '"', "‘": "'", "’": "'", "–": "-", "—": "-", "\u00a0": " "})


def fold(text):
    """Bỏ dấu tiếng Việt, chữ thường: 'Đất đai' -> 'dat dai'."""
    text = unicodedata.normalize("NFD", text.replace("Đ", "D").replace("đ", "d"))
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", fold(text)).strip("-")


def squash(text):
    """Dạng so sánh câu trích: bỏ khác biệt về khoảng trắng, kiểu ngoặc và số chú thích. Giữ dấu và từng con số."""
    text = re.sub(r"\[\^e?\d+\]", "", unicodedata.normalize("NFC", text)).translate(QUOTES)
    return re.sub(r"\s+", " ", text).strip().lower()

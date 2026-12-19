import pandas as pd
import json
import re
from pathlib import Path

# =====================================
# 1. MEMBACA DATASET
# =====================================

file_path = "data/dataset-tickets.csv"
df = pd.read_csv(file_path)

# =====================================
# 2. POLA INFORMASI PRIBADI
# =====================================

phone_pattern = re.compile(
    r'(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)'
)

# =====================================
# 3. FUNGSI PENYAMARAN
# =====================================

def mask_phone(text):
    if pd.isna(text):
        return None

    text = str(text)

    def replace_match(match):
        candidate = match.group()
        digits = re.sub(r'\D', '', candidate)

        # Samarkan kandidat dengan 8-15 digit
        if 8 <= len(digits) <= 15:
            return "[REDACTED]"

        return candidate

    return phone_pattern.sub(replace_match, text)


# =====================================
# 4. TRANSFORMASI DATA
# =====================================

documents = []
masked_count = 0

tag_columns = [f"tag_{i}" for i in range(1, 9)]

for index, row in df.iterrows():

    # Mengumpulkan tag yang tersedia
    tags = []

    for col in tag_columns:
        value = row[col]

        if pd.notna(value) and str(value).strip():
            tags.append(str(value).strip())

    # Menyiapkan isi dokumen
    doc = {}

    for col in df.columns:

        # Tag akan digabung menjadi array
        if col in tag_columns:
            continue

        value = row[col]

        if pd.isna(value):
            doc[col] = None

        elif col in ["subject", "body", "answer"]:

            original = str(value)
            cleaned = mask_phone(original)

            if cleaned != original:
                masked_count += 1

            doc[col] = cleaned

        else:
            doc[col] = value.item() if hasattr(value, "item") else value

    # Tambahkan array tag
    doc["tags"] = tags

    # Identitas sumber
    doc["source_dataset"] = "dataset-tickets.csv"
    doc["source_row_id"] = index + 1

    documents.append(doc)


# =====================================
# 5. MENYIMPAN HASIL CLEANING
# =====================================

output_path = Path("data/cleaned_tickets.jsonl")

with output_path.open("w", encoding="utf-8") as file:
    for doc in documents:
        file.write(json.dumps(doc, ensure_ascii=False) + "\n")


# =====================================
# 6. LAPORAN HASIL CLEANING
# =====================================

print("=" * 50)
print("HASIL DATA CLEANING")
print("=" * 50)

print("Jumlah data sumber:", len(df))
print("Jumlah dokumen hasil cleaning:", len(documents))
print("Jumlah kandidat yang disamarkan:", masked_count)
print("Jumlah dokumen gagal:", len(df) - len(documents))

print("\nFile hasil:", output_path)
print("Cleaning selesai!")

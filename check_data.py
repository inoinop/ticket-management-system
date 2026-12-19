
import pandas as pd
import re

file_path = "data/dataset-tickets.csv"
df = pd.read_csv(file_path)

# 1. Memeriksa variasi version
print("DISTRIBUSI VERSION")
print(df["version"].value_counts(dropna=False))

# 2. Memeriksa email tanpa menampilkan alamatnya
email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

# 3. Memeriksa pola nomor telepon
phone_pattern = r'(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)'

print("\nPEMERIKSAAN INFORMASI PRIBADI")

for col in ["subject", "body", "answer"]:
    text = df[col].dropna().astype(str)

    email_count = text.str.count(email_pattern).sum()
    phone_count = text.str.count(phone_pattern).sum()

    print(f"\nKolom: {col}")
    print("Indikasi email:", email_count)
    print("Indikasi nomor telepon:", phone_count)

print("\nPemeriksaan tambahan selesai.")

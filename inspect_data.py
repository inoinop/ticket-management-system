
import pandas as pd

# Membaca dataset
file_path = "data/dataset-tickets.csv"
df = pd.read_csv(file_path)

print("=" * 50)
print("DATA UNDERSTANDING")
print("=" * 50)

# Informasi dataset
print("\n1. DIMENSI DATA")
print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])

# Nama kolom
print("\n2. NAMA KOLOM")
print(df.columns.tolist())

# Tipe data
print("\n3. TIPE DATA")
print(df.dtypes)

# Missing values
print("\n4. MISSING VALUES")
print(df.isnull().sum())

# Duplikasi
print("\n5. DUPLIKASI")
print("Jumlah duplikat:", df.duplicated().sum())

# Distribusi kategori
print("\n6. DISTRIBUSI KATEGORI")

for col in ["type", "queue", "priority", "language"]:
    print(f"\n{col.upper()}")
    print(df[col].value_counts(dropna=False))

print("\nPemeriksaan selesai.")

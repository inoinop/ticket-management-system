import json
from datetime import datetime, timezone
from pathlib import Path

from pymongo import MongoClient, ASCENDING
from pymongo.errors import BulkWriteError

# =====================================
# 1. KONFIGURASI
# =====================================

MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "ticket_management"
COLLECTION_NAME = "tickets"

INPUT_FILE = Path("data/cleaned_tickets.jsonl")
ERROR_FILE = Path("data/import_errors.jsonl")

BATCH_SIZE = 1000

# =====================================
# 2. KONEKSI MONGODB
# =====================================

client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]
collection = db[COLLECTION_NAME]

# =====================================
# 3. PERSIAPAN IMPORT
# =====================================

if not INPUT_FILE.exists():
    raise FileNotFoundError(f"File tidak ditemukan: {INPUT_FILE}")

existing_count = collection.count_documents({})

if existing_count > 0:
    print("Import dibatalkan!")
    print("Collection sudah berisi", existing_count, "dokumen.")
    print("Hindari import ulang agar tidak terjadi duplikasi.")
    client.close()
    raise SystemExit

# Indeks unik untuk identitas sumber
collection.create_index(
    [
        ("source_dataset", ASCENDING),
        ("source_row_id", ASCENDING)
    ],
    unique=True,
    name="unique_source_row"
)

# =====================================
# 4. PROSES IMPORT
# =====================================

batch = []

total_read = 0
total_inserted = 0
total_failed = 0

with ERROR_FILE.open("w", encoding="utf-8") as error_file:

    with INPUT_FILE.open("r", encoding="utf-8") as file:

        for line in file:

            total_read += 1

            try:
                document = json.loads(line)

                # Metadata proses import
                document["imported_at"] = datetime.now(timezone.utc)
                document["import_source_file"] = INPUT_FILE.name

                batch.append(document)

            except Exception as e:
                total_failed += 1

                error_file.write(json.dumps({
                    "line": total_read,
                    "error": str(e)
                }) + "\n")

                continue

            # Import setiap 1000 dokumen
            if len(batch) >= BATCH_SIZE:

                try:
                    result = collection.insert_many(
                        batch,
                        ordered=False
                    )

                    total_inserted += len(result.inserted_ids)

                except BulkWriteError as e:

                    total_inserted += e.details.get("nInserted", 0)

                    for error in e.details.get("writeErrors", []):
                        total_failed += 1

                        error_file.write(json.dumps({
                            "source_row_id": batch[error["index"]].get(
                                "source_row_id"
                            ),
                            "error": error["errmsg"]
                        }) + "\n")

                batch = []

        # Import sisa dokumen
        if batch:

            try:
                result = collection.insert_many(
                    batch,
                    ordered=False
                )

                total_inserted += len(result.inserted_ids)

            except BulkWriteError as e:

                total_inserted += e.details.get("nInserted", 0)

                for error in e.details.get("writeErrors", []):
                    total_failed += 1

                    error_file.write(json.dumps({
                        "source_row_id": batch[error["index"]].get(
                            "source_row_id"
                        ),
                        "error": error["errmsg"]
                    }) + "\n")

# =====================================
# 5. LAPORAN IMPORT
# =====================================

total_documents = collection.count_documents({})

print("\n" + "=" * 45)
print("HASIL IMPORT DATA")
print("=" * 45)

print("Total baris dibaca:", total_read)
print("Dokumen berhasil:", total_inserted)
print("Dokumen gagal:", total_failed)
print("Total dokumen di MongoDB:", total_documents)

print("\nImport selesai!")

client.close()

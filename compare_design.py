from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]

embedded = db["tickets_embedded_test"]
referenced = db["tickets_referenced_test"]
tags_collection = db["tags_test"]

# Pilih satu tiket berdasarkan source_row_id
source_id = 1

ticket_embedded = embedded.find_one(
    {"source_row_id": source_id},
    {"_id": 0}
)

ticket_referenced = referenced.find_one(
    {"source_row_id": source_id},
    {"_id": 0}
)

if not ticket_embedded or not ticket_referenced:
    print("Tiket tidak ditemukan.")
    client.close()
    exit()

# Ambil nama tag dari desain embedded
embedded_tags = sorted(ticket_embedded.get("tags", []))

# Ambil ID tag dari desain referenced
tag_ids = ticket_referenced.get("tag_ids", [])

# Cari nama tag berdasarkan ID
referenced_tag_docs = list(
    tags_collection.find(
        {"tag_id": {"$in": tag_ids}},
        {"_id": 0, "name": 1}
    )
)

referenced_tags = sorted(
    tag["name"] for tag in referenced_tag_docs
)

print("=== DESAIN EMBEDDED ===")
print("Source Row ID:", source_id)
print("Subject:", ticket_embedded.get("subject"))
print("Tags:", embedded_tags)

print("\n=== DESAIN REFERENCED ===")
print("Source Row ID:", source_id)
print("Subject:", ticket_referenced.get("subject"))
print("Tag IDs:", tag_ids)
print("Tags setelah lookup:", referenced_tags)

# Bandingkan tag
print("\n=== HASIL PERBANDINGAN ===")

if embedded_tags == referenced_tags:
    print("BERHASIL: Nama tag pada kedua desain sama.")
else:
    print("PERINGATAN: Nama tag pada kedua desain berbeda.")

# Bandingkan field tiket lainnya
fields = [
    "source_dataset",
    "source_row_id",
    "subject",
    "body",
    "answer",
    "type",
    "queue",
    "priority",
    "language",
    "version"
]

differences = []

for field in fields:
    if ticket_embedded.get(field) != ticket_referenced.get(field):
        differences.append(field)

if not differences:
    print("BERHASIL: Seluruh field tiket lainnya sama.")
else:
    print("Field yang berbeda:", differences)

client.close()

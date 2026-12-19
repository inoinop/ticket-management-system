from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]

collections = [
    "tickets_embedded_test",
    "tickets_referenced_test",
    "tags_test"
]

print("=== PERBANDINGAN UKURAN PENYIMPANAN ===")

for name in collections:
    stats = db.command("collStats", name)

    print(f"\nCollection: {name}")
    print("Jumlah dokumen:", stats["count"])
    print("Ukuran data:", round(stats["size"] / 1024, 2), "KB")
    print("Ukuran storage:", round(stats["storageSize"] / 1024, 2), "KB")
    print("Ukuran indeks:", round(stats["totalIndexSize"] / 1024, 2), "KB")

client.close()

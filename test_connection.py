from pymongo import MongoClient

# Membuat koneksi ke MongoDB
client = MongoClient(
    "mongodb://localhost:27017/",
    serverSelectionTimeoutMS=5000
)

try:
    # Menguji koneksi
    client.admin.command("ping")

    print("Koneksi MongoDB berhasil!")

    # Memilih database
    db = client["ticket_management"]

    # Memilih collection
    collection = db["tickets"]

    print("Database:", db.name)
    print("Collection:", collection.name)
    print("Jumlah dokumen:", collection.count_documents({}))

except Exception as e:
    print("Koneksi gagal:", e)

finally:
    client.close()

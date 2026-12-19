from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]

source = db["tickets"]
target = db["tickets_embedded_test"]

# Kosongkan collection pengujian sebelum menyalin
target.delete_many({})

# Salin seluruh dokumen dari collection asli
documents = list(source.find({}, {"_id": 0}))

if documents:
    target.insert_many(documents)

print("Penyalinan desain embedded selesai!")
print("Jumlah data sumber:", source.count_documents({}))
print("Jumlah data hasil salinan:", target.count_documents({}))

client.close()

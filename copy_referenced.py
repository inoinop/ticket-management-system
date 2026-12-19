from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]

source = db["tickets"]
target_tickets = db["tickets_referenced_test"]
target_tags = db["tags_test"]

# Bersihkan collection pengujian
target_tickets.delete_many({})
target_tags.delete_many({})

# Mengambil seluruh dokumen tiket
documents = list(source.find())

# Mengumpulkan seluruh nama tag yang unik
all_tags = set()

for ticket in documents:
    for tag in ticket.get("tags", []):
        all_tags.add(tag)

# Membuat dokumen tag dengan ID
tag_documents = [
    {"tag_id": i + 1, "name": tag}
    for i, tag in enumerate(sorted(all_tags))
]

if tag_documents:
    target_tags.insert_many(tag_documents)

# Membuat pemetaan nama tag ke ID
tag_mapping = {
    tag["name"]: tag["tag_id"]
    for tag in tag_documents
}

# Mengubah tags menjadi tag_ids
referenced_documents = []

for ticket in documents:
    ticket.pop("_id", None)

    tag_ids = [
        tag_mapping[tag]
        for tag in ticket.get("tags", [])
        if tag in tag_mapping
    ]

    ticket.pop("tags", None)
    ticket["tag_ids"] = tag_ids

    referenced_documents.append(ticket)

if referenced_documents:
    target_tickets.insert_many(referenced_documents)

print("Penyalinan desain referenced selesai!")
print("Jumlah tiket sumber:", source.count_documents({}))
print("Jumlah tiket referenced:", target_tickets.count_documents({}))
print("Jumlah tag unik:", target_tags.count_documents({}))

client.close()

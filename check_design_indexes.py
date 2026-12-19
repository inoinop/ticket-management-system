from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]

# Index yang digunakan untuk mencari tiket
db["tickets_embedded_test"].create_index(
    [("source_row_id", 1)],
    name="source_row_id_index"
)

db["tickets_referenced_test"].create_index(
    [("source_row_id", 1)],
    name="source_row_id_index"
)

# Index untuk mencari nama tag berdasarkan tag_id
db["tags_test"].create_index(
    [("tag_id", 1)],
    unique=True,
    name="tag_id_index"
)

print("Index berhasil dibuat.")

client.close()

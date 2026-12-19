from pymongo import MongoClient

# Koneksi MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["ticket_management"]

# Membuat aturan validasi
validator = {
    "$jsonSchema": {
        "bsonType": "object",
        "required": [
            "source_dataset",
            "source_row_id",
            "body",
            "type",
            "queue",
            "priority",
            "language",
            "version",
            "tags"
        ],
        "properties": {
            "source_dataset": {
                "bsonType": "string"
            },
            "source_row_id": {
                "bsonType": "int"
            },
            "subject": {
                "bsonType": ["string", "null"]
            },
            "body": {
                "bsonType": "string"
            },
            "answer": {
                "bsonType": ["string", "null"]
            },
            "type": {
                "bsonType": "string"
            },
            "queue": {
                "bsonType": "string"
            },
            "priority": {
                "bsonType": "string"
            },
            "language": {
                "bsonType": "string"
            },
            "version": {
                "bsonType": ["int", "long"]
            },
            "tags": {
                "bsonType": "array",
                "items": {
                    "bsonType": "string"
                }
            }
        }
    }
}

# Menerapkan validasi pada collection
try:
    db.command({
        "collMod": "tickets",
        "validator": validator,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("Schema validation berhasil diterapkan!")
    print("Collection:", "tickets")

except Exception as e:
    print("Terjadi kesalahan:", e)

finally:
    client.close()

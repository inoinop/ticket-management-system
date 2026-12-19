from pymongo import MongoClient
from bson import ObjectId


client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]
tickets = db["tickets"]


def update_ticket(ticket_id, update_data):
    """
    Mengubah field tertentu pada dokumen tiket.
    """

    allowed_fields = [
        "subject",
        "body",
        "answer",
        "type",
        "queue",
        "priority",
        "language",
        "tags"
    ]

    # Memastikan hanya field yang diizinkan yang diubah
    for field in update_data:
        if field not in allowed_fields:
            return f"Error: Field '{field}' tidak boleh diubah."

    try:
        result = tickets.update_one(
            {"_id": ObjectId(ticket_id)},
            {"$set": update_data}
        )

        if result.matched_count == 0:
            return "Tiket tidak ditemukan."

        if result.modified_count == 0:
            return "Tiket ditemukan, tetapi tidak ada perubahan."

        return "Tiket berhasil diperbarui."

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    # ID dokumen pengujian CREATE
    test_id = "6b22b6a087d03853be539f8d"

    perubahan = {
        "priority": "high",
        "answer": "Masalah telah diperiksa oleh tim IT Support."
    }

    print(update_ticket(test_id, perubahan))

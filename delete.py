from pymongo import MongoClient
from bson import ObjectId


client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]
tickets = db["tickets"]


def delete_ticket(ticket_id):
    """
    Menghapus dokumen tiket pengujian.
    """

    try:
        result = tickets.delete_one({
            "_id": ObjectId(ticket_id),
            "source_dataset": "test_record"
        })

        if result.deleted_count == 1:
            return "Tiket pengujian berhasil dihapus."

        return "Tiket tidak ditemukan atau bukan dokumen pengujian."

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    test_id = "6b22b6a087d03853be539f8d"

    print(delete_ticket(test_id))

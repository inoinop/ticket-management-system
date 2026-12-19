from pymongo import MongoClient
from datetime import datetime, timezone


# Koneksi MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["ticket_management"]
tickets = db["tickets"]


def create_ticket(ticket_data):
    """
    Menambahkan satu dokumen tiket ke MongoDB.
    """

    required_fields = [
        "body",
        "type",
        "queue",
        "priority",
        "language",
        "version"
    ]

    # Validasi input
    for field in required_fields:
        if field not in ticket_data or ticket_data[field] in [None, ""]:
            return f"Error: {field} wajib diisi."

    # Metadata untuk membedakan dokumen pengujian
    ticket_data["record_origin"] = "test"
    ticket_data["created_at"] = datetime.now(timezone.utc)

    try:
        result = tickets.insert_one(ticket_data)

        return {
            "status": "success",
            "message": "Tiket berhasil ditambahkan.",
            "ticket_id": str(result.inserted_id)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }



if __name__ == "__main__":
    contoh_tiket = {
        "source_dataset": "test_record",
        "source_row_id": 1,
        "subject": "Tiket Pengujian CREATE",
        "body": "Dokumen ini hanya digunakan untuk menguji fungsi CREATE.",
        "answer": None,
        "type": "Incident",
        "queue": "IT Support",
        "priority": "medium",
        "language": "en",
        "version": 400,
        "tags": ["testing"]
    }

    hasil = create_ticket(contoh_tiket)
    print(hasil)


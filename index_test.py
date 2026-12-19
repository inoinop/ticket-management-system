from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]
tickets = db["tickets"]

query = {
    "priority": "high",
    "queue": "Technical Support"
}


def test_query(label):
    result = db.command(
    "explain",
    {
        "find": "tickets",
        "filter": query
    },
    verbosity="executionStats"
    )
    stats = result["executionStats"]

    print(f"\n=== {label} ===")
    print("Execution Time:", stats["executionTimeMillis"], "ms")
    print("Documents Examined:", stats["totalDocsExamined"])
    print("Index Keys Examined:", stats["totalKeysExamined"])
    print("Documents Returned:", stats["nReturned"])

    print("Query Plan:")
    pprint(result["queryPlanner"]["winningPlan"])


if __name__ == "__main__":

    # Hapus indeks tambahan agar pengujian awal benar-benar tanpa indeks
    existing_indexes = tickets.index_information()

    if "priority_queue_index" in existing_indexes:
        tickets.drop_index("priority_queue_index")

    # Pengujian tanpa compound index
    test_query("SEBELUM INDEX")

    # Membuat compound index
    tickets.create_index(
        [
            ("priority", 1),
            ("queue", 1)
        ],
        name="priority_queue_index"
    )

    # Pengujian dengan compound index
    test_query("SESUDAH INDEX")

    print("\nPengujian indeks selesai.")
    client.close()

from pymongo import MongoClient
from pprint import pprint
import re

# Koneksi MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]
collection = db["tickets"]


# =====================================
# 1. MENAMPILKAN BEBERAPA TIKET
# =====================================

def show_tickets():
    print("\n=== DAFTAR TIKET ===")

    tickets = collection.find().limit(5)

    for ticket in tickets:
        print("\nSource Row ID:", ticket["source_row_id"])
        print("Subject:", ticket.get("subject"))
        print("Type:", ticket["type"])
        print("Priority:", ticket["priority"])
        print("Queue:", ticket["queue"])
        print("Language:", ticket["language"])
        print("Tags:", ticket["tags"])


# =====================================
# 2. MENCARI TIKET BERDASARKAN ID SUMBER
# =====================================

def find_ticket():
    row_id = int(input("Masukkan Source Row ID: "))

    ticket = collection.find_one({
        "source_row_id": row_id
    })

    if ticket:
        print("\nTiket ditemukan:")
        pprint(ticket)
    else:
        print("Tiket tidak ditemukan.")


# =====================================
# 3. FILTER BERDASARKAN PRIORITAS
# =====================================

def filter_priority():
    priority = input("Masukkan priority (low/medium/high): ").lower()

    tickets = collection.find({
        "priority": priority
    }).limit(5)

    print("\nHasil filter priority:", priority)

    for ticket in tickets:
        print(
            ticket["source_row_id"],
            ticket.get("subject"),
            ticket["priority"]
        )


# =====================================
# 4. FILTER BERDASARKAN JENIS TIKET
# =====================================


def filter_type():
    ticket_type = input(
        "Masukkan type (Incident/Request/Problem/Change): "
    ).strip()

    tickets = collection.find({
        "type": {
            "$regex": "^" + re.escape(ticket_type) + "$",
            "$options": "i"
        }
    }).limit(5)

    print("\nHasil filter type:", ticket_type)

    results = list(tickets)

    if results:
        for ticket in results:
            print(
                ticket["source_row_id"],
                ticket.get("subject"),
                ticket["type"]
            )
    else:
        print("Tiket tidak ditemukan.")



# =====================================
# 5. MENCARI BERDASARKAN KATA KUNCI
# =====================================

def search_keyword():
    keyword = input("Masukkan kata kunci: ")

    pattern = re.escape(keyword)

    query = {
        "$or": [
            {"subject": {"$regex": pattern, "$options": "i"}},
            {"body": {"$regex": pattern, "$options": "i"}}
        ]
    }

    tickets = collection.find(query).limit(5)

    print("\nHasil pencarian:", keyword)

    for ticket in tickets:
        print(
            ticket["source_row_id"],
            ticket.get("subject"),
            ticket["type"]
        )


# =====================================
# 6. MENU PROGRAM
# =====================================

while True:

    print("\n" + "=" * 35)
    print("SISTEM PENCARIAN TIKET")
    print("=" * 35)

    print("1. Tampilkan 5 tiket")
    print("2. Cari berdasarkan Source Row ID")
    print("3. Filter berdasarkan Priority")
    print("4. Filter berdasarkan Type")
    print("5. Cari berdasarkan kata kunci")
    print("0. Keluar")

    choice = input("\nPilih menu: ")

    if choice == "1":
        show_tickets()

    elif choice == "2":
        find_ticket()

    elif choice == "3":
        filter_priority()

    elif choice == "4":
        filter_type()

    elif choice == "5":
        search_keyword()

    elif choice == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")

client.close()

from pymongo import MongoClient
from time import perf_counter
from statistics import mean, median

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]

embedded = db["tickets_embedded_test"]
referenced = db["tickets_referenced_test"]
tags_collection = db["tags_test"]

source_id = 1
repetitions = 100


def test_embedded():
    start = perf_counter()

    ticket = embedded.find_one(
        {"source_row_id": source_id}
    )

    if ticket:
        tag_names = ticket.get("tags", [])
    else:
        tag_names = []

    return (perf_counter() - start) * 1000


def test_referenced():
    start = perf_counter()

    ticket = referenced.find_one(
        {"source_row_id": source_id}
    )

    if ticket:
        tag_ids = ticket.get("tag_ids", [])

        tag_documents = list(
            tags_collection.find(
                {"tag_id": {"$in": tag_ids}}
            )
        )

        tag_names = [tag["name"] for tag in tag_documents]
    else:
        tag_names = []

    return (perf_counter() - start) * 1000


# Warm-up: menjalankan query sebelum pengukuran
for _ in range(10):
    test_embedded()
    test_referenced()


embedded_times = []
referenced_times = []

# Pengujian dengan urutan bergantian
for i in range(repetitions):
    if i % 2 == 0:
        embedded_times.append(test_embedded())
        referenced_times.append(test_referenced())
    else:
        referenced_times.append(test_referenced())
        embedded_times.append(test_embedded())


print("=== HASIL UJI PERFORMA ===")
print("Source row ID:", source_id)
print("Jumlah pengulangan:", repetitions)

print("\nEMBEDDED")
print("Rata-rata:", round(mean(embedded_times), 4), "ms")
print("Median:", round(median(embedded_times), 4), "ms")

print("\nREFERENCED")
print("Rata-rata:", round(mean(referenced_times), 4), "ms")
print("Median:", round(median(referenced_times), 4), "ms")

print("\nPERBANDINGAN")
if mean(embedded_times) < mean(referenced_times):
    print("Embedded lebih cepat pada pengujian ini.")
elif mean(embedded_times) > mean(referenced_times):
    print("Referenced lebih cepat pada pengujian ini.")
else:
    print("Waktu rata-rata keduanya sama.")

client.close()

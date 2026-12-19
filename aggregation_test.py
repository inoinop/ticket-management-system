from pymongo import MongoClient
from pprint import pprint

client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]

tickets = db["tickets"]

# 1. Jumlah tiket berdasarkan priority
priority_pipeline = [
    {
        "$group": {
            "_id": "$priority",
            "total": {"$sum": 1}
        }
    },
    {"$sort": {"total": -1}}
]

# 2. Jumlah tiket berdasarkan type
type_pipeline = [
    {
        "$group": {
            "_id": "$type",
            "total": {"$sum": 1}
        }
    },
    {"$sort": {"total": -1}}
]

# 3. Jumlah tiket berdasarkan support queue
queue_pipeline = [
    {
        "$group": {
            "_id": "$queue",
            "total": {"$sum": 1}
        }
    },
    {"$sort": {"total": -1}}
]

# 4. Sepuluh tag paling sering digunakan
tag_pipeline = [
    {"$unwind": "$tags"},
    {
        "$group": {
            "_id": "$tags",
            "frequency": {"$sum": 1}
        }
    },
    {"$sort": {"frequency": -1}},
    {"$limit": 10}
]

queries = [
    ("1. TIKET BERDASARKAN PRIORITY", priority_pipeline),
    ("2. TIKET BERDASARKAN TYPE", type_pipeline),
    ("3. TIKET BERDASARKAN QUEUE", queue_pipeline),
    ("4. TOP 10 TAG PALING SERING", tag_pipeline)
]

for title, pipeline in queries:
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

    results = list(tickets.aggregate(pipeline))
    pprint(results)

client.close()

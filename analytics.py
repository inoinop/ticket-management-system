from pymongo import MongoClient


client = MongoClient("mongodb://localhost:27017/")
db = client["ticket_management"]
tickets = db["tickets"]


def count_by_priority():
    pipeline = [
        {
            "$group": {
                "_id": "$priority",
                "total": {"$sum": 1}
            }
        },
        {"$sort": {"total": -1}}
    ]
    return list(tickets.aggregate(pipeline))


def count_by_type():
    pipeline = [
        {
            "$group": {
                "_id": "$type",
                "total": {"$sum": 1}
            }
        },
        {"$sort": {"total": -1}}
    ]
    return list(tickets.aggregate(pipeline))


def count_by_queue():
    pipeline = [
        {
            "$group": {
                "_id": "$queue",
                "total": {"$sum": 1}
            }
        },
        {"$sort": {"total": -1}}
    ]
    return list(tickets.aggregate(pipeline))


def count_by_language():
    pipeline = [
        {
            "$group": {
                "_id": "$language",
                "total": {"$sum": 1}
            }
        },
        {"$sort": {"total": -1}}
    ]
    return list(tickets.aggregate(pipeline))


def count_by_tag():
    pipeline = [
        {"$unwind": "$tags"},
        {
            "$group": {
                "_id": "$tags",
                "total": {"$sum": 1}
            }
        },
        {"$sort": {"total": -1}},
        {"$limit": 10}
    ]
    return list(tickets.aggregate(pipeline))


if __name__ == "__main__":
    analyses = {
        "Jumlah tiket berdasarkan prioritas": count_by_priority(),
        "Jumlah tiket berdasarkan jenis": count_by_type(),
        "Jumlah tiket berdasarkan antrean": count_by_queue(),
        "Jumlah tiket berdasarkan bahasa": count_by_language(),
        "10 tag paling sering digunakan": count_by_tag()
    }

    for title, results in analyses.items():
        print(f"\n=== {title} ===")

        for item in results:
            print(f"{item['_id']}: {item['total']}")

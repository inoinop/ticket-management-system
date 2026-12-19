import re
import streamlit as st
from pymongo import MongoClient
import pandas as pd


# ==================================
# KONFIGURASI HALAMAN
# ==================================

st.set_page_config(
    page_title="Ticket Management System",
    page_icon="🎫",
    layout="wide"
)


# ==================================
# KONEKSI DATABASE
# ==================================

@st.cache_resource
def connect_database():
    client = MongoClient(st.secrets["MONGO_URI"])
    db = client["ticket_management"]
    tickets = db["tickets"]
    return db


db = connect_database()
tickets = db["tickets"]


# ==================================
# DESAIN WARNA PENS
# ==================================

st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FA;
    }

    [data-testid="stSidebar"] {
        background-color: #14487B;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    .main-title {
        color: #14487B;
        font-size: 30px;
        font-weight: bold;
    }

    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #F4C903;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)


# ==================================
# SIDEBAR NAVIGASI
# ==================================

st.sidebar.title("🎫 TICKET SYSTEM")
st.sidebar.caption("Document Database Application")

menu = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Ticket Management",
        "Create Ticket",
        "Analytics",
        "Database Information"
    ]
)



# ==================================
# HALAMAN DASHBOARD
# ==================================

if menu == "Dashboard":

    st.markdown(
        '<p class="main-title">Dashboard Overview</p>',
        unsafe_allow_html=True
    )

    st.write("Welcome to Ticket Management System.")

    # Menghitung total tiket
    total_tickets = tickets.count_documents({
        "source_dataset": {"$ne": "test_record"}
    })

    # Menghitung prioritas
    priority_data = list(
        tickets.aggregate([
            {
                "$match": {
                    "source_dataset": {"$ne": "test_record"}
                }
            },
            {
                "$group": {
                    "_id": "$priority",
                    "total": {"$sum": 1}
                }
            }
        ])
    )

    priority = {
        item["_id"]: item["total"]
        for item in priority_data
    }

    # Kartu statistik
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", f"{total_tickets:,}")
    col2.metric("High Priority", f"{priority.get('high', 0):,}")
    col3.metric("Medium Priority", f"{priority.get('medium', 0):,}")
    col4.metric("Low Priority", f"{priority.get('low', 0):,}")

    st.divider()

    # Grafik prioritas
    st.subheader("Ticket Priority Distribution")

    if priority_data:
        df_priority = pd.DataFrame(priority_data)
        df_priority = df_priority.rename(
            columns={"_id": "Priority", "total": "Total"}
        )

        st.bar_chart(
            df_priority,
            x="Priority",
            y="Total"
        )

    else:
        st.info("No ticket data available.")

    st.caption(
        "Data source: Customer IT Support Dataset"
    )


# ==================================
# HALAMAN LAINNYA
# ==================================


elif menu == "Ticket Management":

    st.title("Ticket Management")
    st.caption("Search, filter, and explore customer support tickets.")

    # Mengambil pilihan filter dari database
    include_test = st.checkbox(
    "Show test records",
    value=False
    )

    base_query = {}

    if not include_test:
        base_query["source_dataset"] = {"$ne": "test_record"}

    types = sorted(tickets.distinct("type", base_query))
    priorities = sorted(tickets.distinct("priority", base_query))
    queues = sorted(tickets.distinct("queue", base_query))
    languages = sorted(tickets.distinct("language", base_query))

    all_tags = tickets.distinct("tags", base_query)
    all_tags = sorted([tag for tag in all_tags if tag])

    st.divider()

    # SEARCH
    st.subheader("Search Tickets")

    keyword = st.text_input(
        "Search by subject or ticket content",
        placeholder="Enter a keyword..."
    )

    # FILTER
    st.subheader("Filter Tickets")

    col1, col2 = st.columns(2)

    with col1:
        selected_type = st.multiselect(
            "Ticket Type",
            types
        )

        selected_priority = st.multiselect(
            "Priority",
            priorities
        )

    with col2:
        selected_queue = st.multiselect(
            "Support Queue",
            queues
        )

        selected_language = st.multiselect(
            "Language",
            languages
        )

    selected_tags = st.multiselect(
        "Tags",
        all_tags
    )

    # MEMBANGUN QUERY
    query = base_query.copy()

    if keyword.strip():
        safe_keyword = re.escape(keyword.strip())

        query["$or"] = [
            {"subject": {"$regex": safe_keyword, "$options": "i"}},
            {"body": {"$regex": safe_keyword, "$options": "i"}}
        ]

    if selected_type:
        query["type"] = {"$in": selected_type}

    if selected_priority:
        query["priority"] = {"$in": selected_priority}

    if selected_queue:
        query["queue"] = {"$in": selected_queue}

    if selected_language:
        query["language"] = {"$in": selected_language}

    if selected_tags:
        query["tags"] = {"$in": selected_tags}

    # HASIL PENCARIAN
    total_results = tickets.count_documents(query)

    st.divider()

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Ticket List")

    with col2:
        page_size = st.selectbox(
            "Rows per page",
            [10, 20, 50, 100],
            index=1
        )

    total_pages = max(1, (total_results + page_size - 1) // page_size)

    page = st.number_input(
        "Page",
        min_value=1,
        max_value=total_pages,
        value=1,
        step=1
    )

    skip = (page - 1) * page_size

    st.write(f"Found **{total_results:,}** tickets.")

    results = list(
        tickets.find(query)
        .sort("source_row_id", 1)
        .skip(skip)
        .limit(page_size)
    )

    # MENAMPILKAN TABEL
    if results:

        table_data = []

        for ticket in results:
            table_data.append({
                "Source ID": ticket.get("source_row_id"),
                "Subject": ticket.get("subject") or "(No subject)",
                "Type": ticket.get("type"),
                "Queue": ticket.get("queue"),
                "Priority": ticket.get("priority"),
                "Language": ticket.get("language")
            })

        df = pd.DataFrame(table_data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Showing {skip + 1} - "
            f"{skip + len(results)} of {total_results:,} tickets"
        )

        # DETAIL TIKET
        st.divider()
        st.subheader("Ticket Details")

        
        selected_object_id = st.selectbox(
            "Select a ticket",
            options=[ticket["_id"] for ticket in results],
            format_func=lambda object_id: next(
                (
                    f"{ticket.get('subject') or 'No subject'} "
                    f"(Source ID: {ticket.get('source_row_id')}, "
                    f"{'TEST' if ticket.get('source_dataset') == 'test_record' else 'DATASET'})"
                    for ticket in results
                    if ticket["_id"] == object_id
                ),
                str(object_id)
            )
        )

        selected_ticket = next(
            (
                ticket for ticket in results
                if ticket["_id"] == selected_object_id
            ),
            None
        )


        if selected_ticket:

            st.markdown(
                f"### {selected_ticket.get('subject') or 'No subject'}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Priority",
                selected_ticket.get("priority", "-")
            )

            col2.metric(
                "Type",
                selected_ticket.get("type", "-")
            )

            col3.metric(
                "Language",
                selected_ticket.get("language", "-")
            )

            st.markdown("**Support Queue**")
            st.write(selected_ticket.get("queue", "-"))

            st.markdown("**Ticket Body**")
            body_text = selected_ticket.get("body") or "-"
            st.text(body_text.replace("\\n", "\n"))

            st.markdown("**Answer**")
            answer_text = selected_ticket.get("answer") or "No answer available."
            st.text(answer_text.replace("\\n", "\n"))

            st.markdown("**Tags**")
            tags = selected_ticket.get("tags", [])
            st.write(", ".join(tags) if tags else "No tags")

            with st.expander("Source Information"):
                st.write(
                    "Dataset:",
                    selected_ticket.get("source_dataset")
                )
                st.write(
                    "Source Row ID:",
                    selected_ticket.get("source_row_id")
                )
                st.write(
                    "Version:",
                    selected_ticket.get("version")
                )


            # EDIT DAN DELETE KHUSUS DATA PENGUJIAN
            if selected_ticket.get("source_dataset") == "test_record":

                st.divider()
                st.subheader("Manage Test Ticket")

                with st.expander("Edit Ticket"):

                    with st.form("edit_ticket_form"):

                        edit_subject = st.text_input(
                            "Subject",
                            value=selected_ticket.get("subject") or ""
                        )

                        edit_body = st.text_area(
                            "Description",
                            value=selected_ticket.get("body") or ""
                        )

                        edit_answer = st.text_area(
                            "Answer",
                            value=selected_ticket.get("answer") or ""
                        )

                        edit_priority = st.selectbox(
                            "Priority",
                            ["low", "medium", "high"],
                            index=["low", "medium", "high"].index(
                                selected_ticket.get("priority", "medium")
                            )
                        )

                        edit_queue = st.text_input(
                            "Queue",
                            value=selected_ticket.get("queue", "")
                        )

                        edit_tags = st.text_input(
                            "Tags",
                            value=", ".join(
                                selected_ticket.get("tags", [])
                            )
                        )

                        save_changes = st.form_submit_button(
                            "Save Changes"
                        )

                    if save_changes:

                        if not edit_body.strip() or not edit_queue.strip():
                            st.error("Description dan Queue wajib diisi.")

                        else:
                            updated_data = {
                                "subject": edit_subject.strip() or None,
                                "body": edit_body.strip(),
                                "answer": edit_answer.strip() or None,
                                "priority": edit_priority,
                                "queue": edit_queue.strip(),
                                "tags": [
                                    tag.strip()
                                    for tag in edit_tags.split(",")
                                    if tag.strip()
                                ]
                            }

                            tickets.update_one(
                                {
                                    "_id": selected_ticket["_id"],
                                    "source_dataset": "test_record"
                                },
                                {"$set": updated_data}
                            )

                            st.success("Ticket berhasil diperbarui.")
                            st.rerun()

                st.subheader("Delete Ticket")

                confirm_delete = st.checkbox(
                    "I understand that this test ticket will be permanently deleted."
                )

                if st.button(
                    "Delete Test Ticket",
                    type="primary",
                    disabled=not confirm_delete
                ):

                    tickets.delete_one({
                        "_id": selected_ticket["_id"],
                        "source_dataset": "test_record"
                    })

                    st.success("Test ticket berhasil dihapus.")
                    st.rerun()

            else:
                st.info(
                    "Data asli dataset hanya dapat dilihat. "
                    "Edit dan Delete dinonaktifkan untuk menjaga data sumber."
                )

    else:
        st.warning("No tickets found. Try changing your search or filters.")



elif menu == "Create Ticket":

    st.title("Create New Ticket")
    st.caption("Add a new support ticket to the database.")

    st.divider()

    with st.form("create_ticket_form"):

        st.subheader("Ticket Information")

        subject = st.text_input(
            "Subject",
            placeholder="Enter ticket subject"
        )

        body = st.text_area(
            "Ticket Description",
            placeholder="Describe the issue or request...",
            height=150
        )

        answer = st.text_area(
            "Answer (Optional)",
            placeholder="Enter support response if available..."
        )

        col1, col2 = st.columns(2)

        with col1:
            ticket_type = st.selectbox(
                "Ticket Type",
                ["Incident", "Request", "Problem", "Change"]
            )

            priority = st.selectbox(
                "Priority",
                ["low", "medium", "high"]
            )

        with col2:
            queue = st.selectbox(
                "Support Queue",
                sorted(tickets.distinct("queue"))
            )

            language = st.selectbox(
                "Language",
                ["en", "de"]
            )

        version = st.selectbox(
            "Version",
            [400, 52, 51]
        )

        tags_input = st.text_input(
            "Tags",
            placeholder="Example: Billing, Payment, Account"
        )

        st.caption("Separate multiple tags using commas.")

        submitted = st.form_submit_button(
            "Create Ticket",
            use_container_width=True
        )

    if submitted:

        if not body.strip():
            st.error("Ticket description wajib diisi.")

        else:

            # Mengubah input tags menjadi array
            tags = [
                tag.strip()
                for tag in tags_input.split(",")
                if tag.strip()
            ]

            # Membuat Source Row ID khusus dokumen pengujian
            last_test = tickets.find_one(
                {"source_dataset": "test_record"},
                sort=[("source_row_id", -1)]
            )

            next_id = (
                last_test["source_row_id"] + 1
                if last_test
                else 1
            )

            new_ticket = {
                "source_dataset": "test_record",
                "source_row_id": next_id,
                "subject": subject.strip() or None,
                "body": body.strip(),
                "answer": answer.strip() or None,
                "type": ticket_type,
                "queue": queue,
                "priority": priority,
                "language": language,
                "version": version,
                "tags": tags
            }

            try:
                tickets.insert_one(new_ticket)

                st.success(
                    f"Ticket berhasil ditambahkan! "
                    f"Test ID: {next_id}"
                )

                st.info(
                    "Dokumen ditandai sebagai test_record "
                    "dan tidak termasuk dalam analisis dataset asli."
                )

            except Exception as e:
                st.error(f"Gagal menambahkan tiket: {e}")


elif menu == "Analytics":

    st.title("Analytics & Reports")
    st.caption("Explore insights from customer support ticket data.")

    st.divider()

    # Hanya menggunakan data asli
    match_original = {
        "$match": {
            "source_dataset": {"$ne": "test_record"}
        }
    }

    def run_aggregation(group_field, limit=None):

        pipeline = [
            match_original,
            {
                "$group": {
                    "_id": f"${group_field}",
                    "total": {"$sum": 1}
                }
            },
            {"$sort": {"total": -1}}
        ]

        if limit:
            pipeline.append({"$limit": limit})

        return list(tickets.aggregate(pipeline))

    # Mengambil hasil aggregation
    priority_data = run_aggregation("priority")
    type_data = run_aggregation("type")
    queue_data = run_aggregation("queue")
    language_data = run_aggregation("language")

    # Aggregation khusus tags
    tag_pipeline = [
        match_original,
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

    tag_data = list(tickets.aggregate(tag_pipeline))

    # Total tiket asli
    total_tickets = tickets.count_documents({
        "source_dataset": {"$ne": "test_record"}
    })

    # Kartu statistik
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tickets", f"{total_tickets:,}")

    col2.metric(
        "Ticket Types",
        len(type_data)
    )

    col3.metric(
        "Support Queues",
        len(queue_data)
    )

    st.divider()

    # PRIORITY
    st.subheader("1. Ticket Distribution by Priority")

    df_priority = pd.DataFrame(priority_data)
    df_priority = df_priority.rename(
        columns={"_id": "Priority", "total": "Total"}
    )

    st.bar_chart(
        df_priority,
        x="Priority",
        y="Total"
    )

    # TYPE
    st.subheader("2. Ticket Distribution by Type")

    df_type = pd.DataFrame(type_data)
    df_type = df_type.rename(
        columns={"_id": "Ticket Type", "total": "Total"}
    )

    st.bar_chart(
        df_type,
        x="Ticket Type",
        y="Total"
    )

    # QUEUE
    st.subheader("3. Ticket Distribution by Support Queue")

    df_queue = pd.DataFrame(queue_data)
    df_queue = df_queue.rename(
        columns={"_id": "Support Queue", "total": "Total"}
    )

    st.bar_chart(
        df_queue,
        x="Support Queue",
        y="Total"
    )

    # LANGUAGE
    st.subheader("4. Ticket Distribution by Language")

    df_language = pd.DataFrame(language_data)
    df_language = df_language.rename(
        columns={"_id": "Language", "total": "Total"}
    )

    st.bar_chart(
        df_language,
        x="Language",
        y="Total"
    )

    # TAGS
    st.subheader("5. Top 10 Most Frequently Used Tags")

    df_tags = pd.DataFrame(tag_data)
    df_tags = df_tags.rename(
        columns={"_id": "Tag", "total": "Frequency"}
    )

    st.bar_chart(
        df_tags,
        x="Tag",
        y="Frequency"
    )

    st.divider()

    st.caption(
        "Data source: Customer IT Support Dataset | "
        "Aggregation processed using MongoDB."
    )



elif menu == "Database Information":

    st.title("Database Information")
    st.caption("Overview of the MongoDB database and collection.")

    st.divider()

    # Informasi database
    db_stats = db.command("dbStats")
    collection_stats = db.command("collStats", "tickets")

    total_docs = tickets.count_documents({})
    original_docs = tickets.count_documents({
        "source_dataset": {"$ne": "test_record"}
    })
    test_docs = tickets.count_documents({
        "source_dataset": "test_record"
    })

    index_info = list(tickets.list_indexes())

    col1, col2, col3 = st.columns(3)

    col1.metric("Database", db.name)
    col2.metric("Collection", "tickets")
    col3.metric("Total Documents", f"{total_docs:,}")

    st.divider()

    st.subheader("Document Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Original Dataset", f"{original_docs:,}")
    col2.metric("Test Records", f"{test_docs:,}")
    col3.metric("Total Indexes", len(index_info))

    st.divider()

    st.subheader("Database Details")

    details = {
        "Database Name": db.name,
        "Collection Name": "tickets",
        "Storage Size (MB)": round(
            collection_stats.get("storageSize", 0) / (1024 * 1024), 2
        ),
        "Data Size (MB)": round(
            collection_stats.get("size", 0) / (1024 * 1024), 2
        ),
        "Total Documents": total_docs
    }

    st.table(
        pd.DataFrame(
            details.items(),
            columns=["Information", "Value"]
        )
    )

    st.divider()

    st.subheader("Index Information")

    index_rows = []

    for index in index_info:
        index_rows.append({
            "Index Name": index["name"],
            "Fields": str(index["key"]),
            "Unique": index.get("unique", False)
        })

    st.dataframe(
        pd.DataFrame(index_rows),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Document Structure")

    sample = tickets.find_one({
        "source_dataset": {"$ne": "test_record"}
    }, {"_id": 0})

    if sample:
        st.json(sample)

    st.caption("Database: MongoDB | Collection: tickets")


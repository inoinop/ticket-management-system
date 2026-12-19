# Ticket Management System
### Sistem Pengelolaan Layanan dan Tiket Bantuan Berbasis Document Database

## 1. Deskripsi Proyek

Ticket Management System merupakan aplikasi pengelolaan tiket bantuan pelanggan yang dibangun menggunakan **MongoDB** sebagai basis data NoSQL berbasis dokumen dan **Streamlit** sebagai antarmuka aplikasi.

Aplikasi ini digunakan untuk menyimpan, mencari, mengelola, dan menganalisis data tiket bantuan pelanggan. Data yang digunakan berasal dari dataset publik Kaggle yang berisi tiket dukungan pelanggan dalam berbagai bahasa.

Proyek ini dibuat untuk menerapkan konsep basis data non-relasional, khususnya document database menggunakan MongoDB.

## 2. Tujuan

Tujuan pengembangan aplikasi ini adalah:

- Menerapkan MongoDB sebagai document database.
- Mengelola data tiket menggunakan operasi CRUD (Create, Read, Update, Delete).
- Melakukan pencarian dan penyaringan data tiket.
- Menerapkan schema validation untuk menjaga konsistensi dokumen.
- Menggunakan index untuk meningkatkan efisiensi pencarian.
- Melakukan analisis data menggunakan aggregation pipeline.
- Membandingkan desain penyimpanan Embedded dan Referenced.

## 3. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| MongoDB | Penyimpanan data berbasis dokumen |
| MongoDB Compass | Mengelola dan memeriksa database |
| PyMongo | Menghubungkan Python dengan MongoDB |
| Pandas | Pemeriksaan dan pengolahan dataset |
| Streamlit | Antarmuka aplikasi |
| VS Code | Lingkungan pengembangan |

## 4. Sumber Dataset

Dataset yang digunakan adalah **Multilingual Customer Support Tickets** dari Kaggle.

- Nama dataset: Multilingual Customer Support Tickets
- Sumber: Kaggle
- Pembuat: Tobias Bueck
- Versi: 10
- Format: CSV
- Jumlah data: 28.587 baris
- Jumlah kolom sumber: 16 kolom
- Lisensi: Creative Commons Attribution 4.0 International (CC BY 4.0)

**Tautan dataset:**

https://www.kaggle.com/datasets/tobiasbueck/multilingual-customer-support-tickets/versions/10

**Informasi lisensi:**

https://creativecommons.org/licenses/by/4.0/

### Atribusi

Dataset berasal dari Tobias Bueck melalui Kaggle dengan judul Multilingual Customer Support Tickets, versi 10. Dataset digunakan sesuai ketentuan lisensi Creative Commons Attribution 4.0 International (CC BY 4.0).

### Cara Mengunduh Dataset

1. Buka tautan dataset Kaggle.
2. Masuk ke akun Kaggle.
3. Pilih versi dataset nomor 10.
4. Unduh dataset dalam format ZIP.
5. Ekstrak file hasil unduhan.
6. Letakkan file CSV pada folder `data/` di dalam direktori proyek.

## 5. Struktur Folder Proyek

```text
ticket-management-system/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── dataset-tickets.csv
│   └── cleaned_tickets.jsonl
│
└── scripts/
    ├── inspect_data.py
    ├── check_data.py
    ├── clean_data.py
    ├── test_connection.py
    ├── import_data.py
    ├── set_validation.py
    ├── read_data.py
    ├── create.py
    ├── update.py
    ├── delete.py
    ├── analytics.py
    ├── index_test.py
    ├── aggregation_test.py
    ├── compare_design.py
    ├── compare_performance.py
    ├── compare_storage.py
    ├── copy_embedded.py
    ├── copy_referenced.py
    └── check_design_indexes.py
```

Catatan: Struktur di atas menggambarkan file proyek yang digunakan. Sesuaikan dengan isi folder aktual sebelum dikumpulkan. File dataset tidak wajib dimasukkan ke repositori publik apabila ukurannya terlalu besar; cantumkan tautan sumbernya.

## 6. Persyaratan Sistem

Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:

- Python 3.12 atau versi yang kompatibel.
- MongoDB Community Server.
- MongoDB Compass (opsional, untuk melihat isi database).
- Visual Studio Code atau terminal.
- Koneksi MongoDB lokal pada `mongodb://localhost:27017/`.

## 7. Instalasi dan Konfigurasi

### A. Clone atau Buka Proyek

Buka folder proyek melalui Visual Studio Code.

### B. Membuat Virtual Environment

Jalankan perintah berikut pada terminal:

```powershell
python -m venv venv
```

### C. Mengaktifkan Virtual Environment

Untuk Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### D. Menginstal Dependencies

```powershell
pip install -r requirements.txt
```

Jika file `requirements.txt` belum tersedia atau belum lengkap, pastikan dependensi berikut terpasang:

```powershell
pip install pandas pymongo streamlit
```

### E. Menjalankan MongoDB

Pastikan MongoDB Server sedang berjalan dan dapat diakses melalui:

```text
mongodb://localhost:27017/
```

## 8. Persiapan Database

Database yang digunakan:

- Database name: `ticket_management`
- Collection utama: `tickets`

Collection tambahan untuk pengujian desain:

- `tickets_embedded_test`
- `tickets_referenced_test`
- `tags_test`

Collection `tickets` menyimpan data tiket utama, sedangkan collection tambahan digunakan untuk membandingkan desain penyimpanan Embedded dan Referenced.

### Struktur Dokumen

Setiap dokumen merepresentasikan satu tiket dengan struktur berikut:

```json
{
  "subject": "Account Disruption",
  "body": "Ticket description...",
  "answer": "Support response...",
  "type": "Incident",
  "queue": "Technical Support",
  "priority": "high",
  "language": "en",
  "version": 51,
  "tags": [
    "Account",
    "Disruption",
    "Outage"
  ],
  "source_dataset": "dataset-tickets.csv",
  "source_row_id": 2,
  "imported_at": "ISODate(...)",
  "import_source_file": "cleaned_tickets.jsonl"
}
```

Nilai teks di atas merupakan contoh ilustrasi struktur dokumen.

## 9. Tahapan Pengolahan Data

Proses pengolahan data dilakukan melalui beberapa tahap:

1. **Pemeriksaan dataset:** memeriksa jumlah baris, kolom, tipe data, dan contoh isi dataset.
2. **Pemeriksaan kualitas data:** mengidentifikasi missing values dan data duplikat.
3. **Pembersihan data:** menangani nilai kosong, menggabungkan kolom tag menjadi array, dan menyamarkan pola nomor telepon yang terdeteksi.
4. **Pembentukan dokumen:** mengubah setiap baris dataset menjadi satu dokumen JSON.
5. **Impor data:** memasukkan dokumen yang telah dibersihkan ke collection `tickets`.
6. **Validasi:** menerapkan aturan schema validation pada dokumen MongoDB.

### Hasil Impor Data

| Keterangan | Jumlah |
|---|---:|
| Baris sumber | 28.587 |
| Dokumen berhasil diimpor | 28.587 |
| Dokumen gagal | 0 |
| Duplikasi baris identik | 0 |
| Sel yang mengalami penyamaran | 82 |

Penyamaran dilakukan terhadap pola teks yang terdeteksi menyerupai nomor telepon. Hasil deteksi tersebut tidak berarti seluruhnya telah dipastikan sebagai nomor telepon valid.

## 10. Fitur Aplikasi

Aplikasi memiliki beberapa menu utama:

### A. Dashboard
Menampilkan ringkasan jumlah tiket dan informasi prioritas tiket.

### B. Ticket Management
Digunakan untuk:
- Melihat daftar tiket.
- Mencari tiket berdasarkan subject atau isi tiket.
- Memfilter tiket berdasarkan type, priority, queue, language, dan tags.
- Melihat detail tiket.
- Mengubah dan menghapus tiket uji.

Data asli dari dataset dibuat hanya untuk dibaca melalui aplikasi, sedangkan operasi pengubahan dan penghapusan dibatasi pada data uji.

### C. Create Ticket
Digunakan untuk menambahkan tiket uji baru melalui formulir aplikasi.

### D. Analytics
Menampilkan analisis data tiket melalui aggregation pipeline, meliputi:
- Jumlah tiket berdasarkan priority.
- Jumlah tiket berdasarkan type.
- Jumlah tiket berdasarkan queue.
- Jumlah tiket berdasarkan language.
- Sepuluh tag yang paling sering muncul.

### E. Database Information
Menampilkan informasi database, collection, jumlah dokumen, ukuran penyimpanan, dan daftar index.

## 11. CRUD Operations

Sistem menerapkan empat operasi utama:

| Operasi | Fungsi |
|---|---|
| Create | Menambahkan tiket baru |
| Read | Membaca dan mencari tiket |
| Update | Mengubah informasi tiket uji |
| Delete | Menghapus tiket uji |

Data uji menggunakan nilai `source_dataset` berupa `test_record`, sehingga dapat dibedakan dari data asli yang berasal dari dataset Kaggle.

## 12. Schema Validation dan Indexing

### Schema Validation

Schema validation digunakan untuk memastikan dokumen memenuhi aturan struktur dan tipe data yang ditentukan.

Validasi diterapkan menggunakan:
- `validationLevel: strict`
- `validationAction: error`

Field wajib mencakup `source_dataset`, `source_row_id`, `body`, `type`, `queue`, `priority`, `language`, `version`, dan `tags`.

### Indexing

Collection utama `tickets` menggunakan tiga index:

| Nama Index | Field |
|---|---|
| `_id_` | `_id` |
| `unique_source_row` | `source_dataset`, `source_row_id` |
| `priority_queue_index` | `priority`, `queue` |

Index `unique_source_row` menggunakan kombinasi field unik untuk mencegah duplikasi identitas baris sumber.

Index `priority_queue_index` digunakan untuk mendukung pencarian berdasarkan prioritas dan antrean.

### Hasil Pengujian Index

Pengujian dilakukan menggunakan filter `priority = high` dan `queue = Technical Support`.

| Parameter | Sebelum Index | Sesudah Index |
|---|---:|---:|
| Execution Time | 787 ms | 111 ms |
| Documents Examined | 28.587 | 4.900 |
| Index Keys Examined | 0 | 4.900 |
| Documents Returned | 4.900 | 4.900 |
| Query Plan | COLLSCAN | IXSCAN + FETCH |

Hasil menunjukkan bahwa penggunaan compound index meningkatkan efisiensi pencarian pada skenario pengujian tersebut.

## 13. Perbandingan Desain Embedded dan Referenced

Pengujian dilakukan dengan dua pendekatan penyimpanan tag.

- **Embedded:** informasi tag disimpan langsung dalam dokumen tiket melalui field `tags`.
- **Referenced:** informasi tag disimpan pada collection terpisah dan dihubungkan melalui `tag_ids`.

### Hasil Pengujian Performa

Berdasarkan pengujian 100 kali:

| Parameter | Embedded | Referenced |
|---|---:|---:|
| Rata-rata waktu | 4,302 ms | 9,4407 ms |
| Median waktu | 3,1211 ms | 7,4291 ms |

### Hasil Pengujian Penyimpanan

| Parameter | Embedded | Referenced (gabungan) |
|---|---:|---:|
| Data size | 33.121,29 KB | 32.075,54 KB |
| Storage size | 16.176 KB | 15.856 KB |
| Index size | 300 KB | 320 KB |

Berdasarkan skenario pengujian tersebut, desain Embedded memiliki waktu pengambilan data lebih cepat. Oleh karena itu, desain Embedded digunakan sebagai struktur utama collection tiket.

## 14. Cara Menjalankan Aplikasi

Setelah instalasi dan konfigurasi selesai, jalankan perintah berikut pada terminal:

```powershell
streamlit run app.py
```

Aplikasi akan berjalan pada alamat lokal yang ditampilkan oleh Streamlit, biasanya:

```text
http://localhost:8501
```

Buka alamat tersebut melalui browser untuk menggunakan aplikasi.

Untuk menghentikan aplikasi, tekan `Ctrl + C` pada terminal.

## 15. Pengujian Sistem

Pengujian dilakukan untuk memastikan fitur aplikasi dan pengelolaan database berjalan sesuai kebutuhan.

Pengujian mencakup:

- Pemeriksaan koneksi MongoDB.
- Pemeriksaan hasil impor data.
- Pengujian operasi CRUD menggunakan data uji.
- Pengujian pencarian dan penyaringan tiket.
- Pengujian aggregation pipeline.
- Pengujian schema validation.
- Pengujian performa sebelum dan sesudah indexing.
- Perbandingan desain Embedded dan Referenced.

Hasil pengujian menunjukkan bahwa 28.587 dokumen berhasil diimpor tanpa kegagalan, operasi CRUD pada data uji berhasil dilakukan, dan fitur analisis dapat menampilkan hasil agregasi dari data tiket.

## 16. Keterbatasan Sistem

Beberapa keterbatasan aplikasi:

1. Dataset bersifat statis dan tidak diperbarui secara otomatis.
2. Data hanya mencakup bahasa yang tersedia dalam dataset, yaitu Inggris dan Jerman.
3. Sistem belum memiliki autentikasi dan pembagian hak akses pengguna.
4. Aplikasi masih berjalan secara lokal.
5. Penyamaran data sensitif bergantung pada pola teks yang terdeteksi.
6. Pengujian performa dilakukan pada lingkungan lokal dengan skenario terbatas.

## 17. Catatan Penggunaan

- Pastikan MongoDB Server aktif sebelum menjalankan aplikasi.
- Pastikan dataset tersedia pada folder `data/` jika ingin menjalankan ulang proses pemeriksaan dan pembersihan.
- Jalankan script sesuai urutan proses pengolahan data.
- Jangan menjalankan ulang script yang menghapus atau mengimpor ulang collection tanpa memahami dampaknya.
- Data asli dari dataset dibedakan dari data uji menggunakan field `source_dataset`.

## 18. Penutup

Proyek ini merupakan implementasi sistem pengelolaan tiket bantuan pelanggan menggunakan MongoDB sebagai document database. Aplikasi menggabungkan pengolahan data, operasi CRUD, pencarian, agregasi, validasi, indexing, dan visualisasi melalui antarmuka Streamlit.

Pengembangan proyek ini diharapkan dapat memberikan pemahaman mengenai penerapan basis data non-relasional dalam pengelolaan data yang memiliki struktur dokumen.

---

**Pengembang:** Nadine Alysha Zahra Wibisono |3325600012 | 2 SDT A

**Mata Kuliah:** Basis Data Non-Relasional

**Tahun:** 2026
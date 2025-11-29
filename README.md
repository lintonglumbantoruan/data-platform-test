PT Multi Power Aditama – Data Platform Engineer Test

Repository ini berisi setup database menggunakan Docker, proses ETL untuk mengimpor data CSV ke PostgreSQL, analisis menggunakan Python + SQL, serta dashboard Metabase (bonus JSON export).

Requirements

Docker & Docker Compose

Python 3.10+

Install dependencies menggunakan:

pip install -r requirements.txt

Struktur Folder

Struktur repo sesuai dengan kebutuhan tes:

data-platform-test/
│
├── docker-compose.yml
├── README.md
├── requirements.txt
│
├── etl/
│   ├── create_tables.py      # membuat struktur tabel
│   ├── load_data.py          # ETL utama untuk load CSV ke PostgreSQL
│   └── verify.py             # opsional, digunakan untuk pengecekan data
│
├── analysis/
│   └── analysis.py           # analisis Part A (SQL + Python)
│
├── csv/
│   ├── interchange.csv
│   ├── inventory.csv
│   ├── sales.csv
│   └── transfers.csv
│
└── dashboard/
    └── dashboard.json        # Bonus: export metabase dashboard

Menjalankan PostgreSQL (Docker)

Pastikan isi docker-compose.yml seperti berikut:

version: '3.1'

services:
  postgres:
    image: postgres:15
    restart: always
    environment:
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: admin
      POSTGRES_DB: multipower
    ports:
      - "5431:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:

Jalankan database:
docker-compose up -d


Database berjalan pada:

Host: localhost

Port: 5431

User: admin

Password: admin

Database: multipower

Menjalankan ETL

Folder etl/ berisi script ETL:

create_tables.py → membuat tabel (opsional, jika dipisahkan)

load_data.py → load semua CSV ke PostgreSQL

verify.py → pengecekan sederhana (opsional)

Jalankan ETL utama:

python etl/load_data.py


Jika berhasil:

All CSV loaded successfully!

Menjalankan Analisis

Analisis ada pada folder /analysis.

Jalankan:

python analysis/analysis.py


Analisis yang dihasilkan:

Top 10 fastest moving parts

Restocking needs (stok < min_stock)

Simple lost sales

Supply chain optimization sederhana

Output ditampilkan langsung di terminal.

Dashboard Metabase (Bonus)
Menjalankan Metabase

Download Metabase jar, lalu jalankan:

java -jar metabase.jar


Akses melalui browser:

http://localhost:3000

Konfigurasi PostgreSQL:

Host: localhost

Port: 5431

Database: multipower

User: admin

Password: admin

Isi dashboard:

Top Selling Parts

Inventory Risk

Lost Sales (simple)

Excess Stock

Export Dashboard JSON (Bonus)

Setelah dashboard selesai dibuat:

Buka dashboard

Klik tombol titik tiga (⋮) kanan atas

Pilih Export to JSON

Simpan ke folder:

dashboard/dashboard.json


File JSON dashboard tersedia sebagai bonus penilaian.

Selesai

Repository ini mencakup:

docker-compose.yml

ETL scripts (Python)

Analysis (Part A)

README.md dengan run instructions

Dashboard JSON (bonus)

Proyek ini sudah lengkap dan siap disubmit.
# Task To Do List

Aplikasi pengelolaan daftar tugas berbasis Python Flask dan SQLite.

## Fitur
- Menampilkan daftar tugas
- Menambahkan tugas
- Mengubah tugas
- Mengubah status tugas
- Menghapus tugas
- REST API menggunakan JSON
- Validasi input
- Implementasi OOP

## Teknologi
- Python
- Flask
- SQLite
- Docker
- Git dan GitHub

## Cara Menjalankan

1. Aktifkan virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

2. Install library:

```powershell
pip install -r requirements.txt
```

3. Jalankan aplikasi:

```powershell
python app.py
```

4. Buka browser:

```text
http://localhost:5000
```

## REST API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /api/tasks | Melihat daftar tugas |
| POST | /api/tasks | Menambah tugas |
| PUT | /api/tasks/id | Memperbarui tugas |
| PATCH | /api/tasks/id | Memperbarui sebagian tugas |
| DELETE | /api/tasks/id | Menghapus tugas |

## Menjalankan Docker

Build image:

```powershell
docker build -t tasktodolist .
```

Jalankan container:

```powershell
docker run -d -p 5000:5000 --name tasktodolist-container tasktodolist
```

Cek container:

```powershell
docker ps
```

## Repository GitHub

https://github.com/lulumiratulazizah24/TASKTODOLIST

## Struktur Proyek

- `app.py` - Menangani Flask dan REST API.
- `database.py` - Mengelola koneksi dan operasi database SQLite.
- `models.py` - Menyimpan model dan class Task.
- `templates/` - Menyimpan halaman HTML.
- `static/` - Menyimpan file CSS dan JavaScript.
- `Dockerfile` - Konfigurasi container Docker.

## Penanganan Error API

API menggunakan kode status HTTP berikut:

- `200` - Permintaan berhasil.
- `201` - Data berhasil dibuat.
- `400` - Data yang dikirim tidak valid.
- `404` - Data task tidak ditemukan.
- `500` - Terjadi kesalahan pada server.

API mengirimkan respons dalam format JSON.

## Docker Deployment

Build Docker image:

```bash
docker build -t tasktodolist .
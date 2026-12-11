# TeraDL - Terabox File Downloader & Video Streaming

<div style="text-align:justify; line-height:1.3;"><b>TeraDL</b> adalah platform untuk streaming video atau mengunduh file Terabox secara gratis dan cepat, yang diciptakan agar pengguna tidak perlu menginstall aplikasi Terabox terlebih dahulu, tapi hanya dengan memasukkan url, kemudian file siap diunduh.<br><a href="/README(EN).md">English Version</a></div>

<p align="left">
    <a href="https://github.com/Dapunta/TeraDL/stargazers"><img src="https://img.shields.io/github/stars/Dapunta/TeraDL?style=for-the-badge&color=ff0000" alt="Stars"></a>
    <a href="https://github.com/Dapunta/TeraDL/network/members"><img src="https://img.shields.io/github/forks/Dapunta/TeraDL?style=for-the-badge&color=9f9f00" alt="Forks"></a>
    <a href="https://github.com/Dapunta/TeraDL/commits"><img src="https://img.shields.io/github/commit-activity/t/Dapunta/TeraDL?style=for-the-badge&color=008800" alt="Commits"></a>
    <a href="https://github.com/Dapunta/TeraDL"><img src="https://api.visitorbadge.io/api/visitors?path=https%3A%2F%2Fgithub.com%2FDapunta%2FTeraDL&label=visitors&countColor=%230055ff" alt="Visitors"></a>
</p>

## 📋 Informasi

| | |
|---|---|
| Version | 2.0.0 |
| Website | [TeraDL](https://teradl.dapuntaratya.com) |
| API | [TeraDL API](https://teradl-api.dapuntaratya.com) |
| API Doc | [Documentation](/api/README.md) |
| Author | [Dapunta Khurayra X](https://www.facebook.com/Dapunta.Khurayra.X) |
| Status | Open Source (Full) |

## 📸 Screenshot

<div align="center">
  <img src="assets/screenshot1.png" alt="TeraDL Screenshot 1" width="30%">
  <img src="assets/screenshot2.png" alt="TeraDL Screenshot 2" width="30%">
  <img src="assets/screenshot3.png" alt="TeraDL Screenshot 3" width="30%">
</div>

## 🛠️ Tech Stack

### Backend
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)

### Frontend
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

## 🚀 Fitur Utama

- ⚡ **Unduh File Terabox** - Unduh file dari Terabox tanpa perlu membuat akun atau menginstal aplikasi
- 🎬 **Streaming Video** - Tonton video langsung dari browser tanpa perlu mengunduh terlebih dahulu
- 📂 **Multi-Format** - Mendukung berbagai format file (video, gambar, dokumen, arsip, dll)
- 🔄 **Multi-Mode** - Beberapa mode pengunduhan untuk memastikan keandalan
- 🌐 **API Publik** - API yang dapat digunakan untuk mengintegrasikan dengan aplikasi lain

## 📝 Changelog

### **Apa Yang Baru Di Versi 2.0?**
- **Optimasi Performa**
  - Implementasi sistem caching untuk mengurangi beban server dan mempercepat respon
  - Peningkatan penanganan error untuk stabilitas yang lebih baik
  - Implementasi connection pooling dan retry strategy untuk koneksi yang lebih andal
  - Penambahan timeout pada request untuk mencegah hanging requests
  - Refactoring kode untuk meningkatkan maintainability

- **Peningkatan Backend**
  - Validasi request yang lebih baik untuk mencegah error
  - Standarisasi format response API
  - Penambahan logging untuk memudahkan debugging
  - Implementasi multithreading untuk menangani request bersamaan

- **Dukungan Format File Tambahan**
  - Video: `.webm`, `.flv` (tambahan)
  - Gambar: `.bmp`, `.tiff` (tambahan)
  - Dokumen: `.doc`, `.xlsx`, `.xls`, `.pptx`, `.ppt`, `.txt` (tambahan)
  - Arsip: `.tar`, `.gz` (tambahan)

### **Apa Yang Baru Di Versi 1.5?**
- Perbaikan bug tidak bisa download & streaming
- Menggunakan service dari [`hnn`](https://terabox.hnn.workers.dev/) untuk mendapatkan url download
- Menggunakan `Terabox Proxy` untuk streaming video
- Tampilan UI baru

### **Apa Yang Baru Di Versi 1.4?**
- Fitur streaming video secara langsung
- Support download berbagai format file
  - Video: `.mp4`, `.mov`, `.mkv`, `.m4v`, `.asf`, `.avi`, `.wmv`, `.m2ts`, `.3g2`
  - Gambar: `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.svg`
  - Lainnya: `.pdf`, `.docx`, `.zip`, `.rar`, `.7z`

### **Apa Yang Baru Di Versi 1.3?**
- Penambahan mode baru *(`get link` dengan `cookies` dari sisi server)* sehingga URL download lebih awet, meminimalisir error, dan proses download menjadi lebih cepat
  - **Mode 1**: Menggunakan cookies dynamic yang didapat dari scrap secara real time
  - **Mode 2**: Menggunakan cookies static dari admin (sesi login akun admin)
- Auto switch mode jika `cookies` dari sisi server invalid

### **Apa Yang Baru Di Versi 1.2?**
- [TeraDL](https://teradl.dapuntaratya.com/) adalah project lanjutan dari [TeraStream](https://terastream.dapuntaratya.com/)
- Perbaikan `get file` yang sebelumnya error
- Perubahan logika pemrograman untuk `get file` dan `get link` sehingga proses loading lebih cepat
- Perubahan tampilan menjadi lebih sederhana dan agar terkesan lebih menarik

## 💻 Instalasi dan Penggunaan

### Persyaratan
- Python 3.6+
- Flask
- Requests

### Instalasi

1. Clone repository
```bash
git clone https://github.com/Dapunta/TeraDL.git
cd TeraDL
```

2. Install dependencies
```bash
pip install -r backend/requirements.txt
```

3. Jalankan aplikasi
```bash
cd backend
python flask_app.py
```

4. Buka `index.html` di browser atau gunakan live-server

## ⚙️ Arsitektur

### Backend
Backend dibangun dengan Flask dan menyediakan 3 endpoint utama:
- `/get_config` - Mendapatkan konfigurasi dan status server
- `/generate_file` - Mendapatkan informasi file dari URL Terabox
- `/generate_link` - Menghasilkan link download dari informasi file

Optimasi backend meliputi:
- Sistem caching untuk mengurangi beban server
- Validasi request untuk mencegah error
- Penanganan error yang komprehensif
- Connection pooling untuk koneksi yang lebih andal

### Frontend
Frontend dibangun dengan HTML, CSS, dan JavaScript vanilla, menyediakan antarmuka yang sederhana dan intuitif untuk mengakses fitur backend.

## ⚠️ Catatan

> [!TIP]  
> Jika ingin menjalankan di local, pastikan `flask_app.py` sudah di-run  
> Lalu jalankan *live-server* atau *localhost* pada `index.html`

> [!WARNING]  
> Platform ini hanya berfungsi untuk link yang berkaitan dengan Terabox  
> Contoh: `1024terabox`, `freeterabox`, `nephobox`, dan lainnya

> [!CAUTION]  
> Jangan abuse, gunakan sewajarnya!  
> Segala tindakan adalah tanggung jawab pengguna

## 📄 Lisensi

Proyek ini bersifat open source dan tersedia untuk digunakan sesuai dengan ketentuan dalam [lisensi MIT](LICENSE).

## 🙏 Kontribusi

Kontribusi selalu diterima! Jika Anda ingin berkontribusi, silakan buat pull request atau buka issue untuk diskusi fitur baru atau perbaikan bug.

<!-- educational-use-disclaimer -->
---

## ⚠️ Disclaimer / Penafian

**Untuk tujuan pendidikan, pembelajaran, dan riset keamanan yang sah.** / *For educational and authorized security research purposes only.*

Proyek ini adalah alat pengunduh. Unduh **hanya** konten yang kamu miliki haknya atau yang diizinkan pemiliknya. Hormati hak cipta dan Ketentuan Layanan platform sumber.

- Penulis tidak bertanggung jawab atas penyalahgunaan, kerusakan, atau pelanggaran hukum yang dilakukan pengguna. Seluruh tanggung jawab penggunaan berada pada pengguna.
- Perangkat lunak disediakan **"sebagaimana adanya" (as-is)**, tanpa jaminan apa pun, tersurat maupun tersirat.
- Dengan menggunakan proyek ini, kamu setuju mematuhi hukum yang berlaku serta Ketentuan Layanan platform terkait.
- Pemilik hak cipta yang keberatan atas konten di repositori ini dapat menghubungi pemilik akun GitHub untuk penghapusan.

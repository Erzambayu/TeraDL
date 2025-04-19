# TeraDL - Terabox File Downloader & Video Streaming

<div style="text-align:justify; line-height:1.3;"><b>TeraDL</b> is a platform for streaming videos or downloading Terabox files for free and quickly, so that users don't need to install Terabox application, but only by entering the URL, then the file is ready to be downloaded.<br><a href="/README.md">Indonesia Version</a></div>

<p align="left">
    <a href="https://github.com/Dapunta/TeraDL/stargazers"><img src="https://img.shields.io/github/stars/Dapunta/TeraDL?style=for-the-badge&color=ff0000" alt="Stars"></a>
    <a href="https://github.com/Dapunta/TeraDL/network/members"><img src="https://img.shields.io/github/forks/Dapunta/TeraDL?style=for-the-badge&color=9f9f00" alt="Forks"></a>
    <a href="https://github.com/Dapunta/TeraDL/commits"><img src="https://img.shields.io/github/commit-activity/t/Dapunta/TeraDL?style=for-the-badge&color=008800" alt="Commits"></a>
    <a href="https://github.com/Dapunta/TeraDL"><img src="https://api.visitorbadge.io/api/visitors?path=https%3A%2F%2Fgithub.com%2FDapunta%2FTeraDL&label=visitors&countColor=%230055ff" alt="Visitors"></a>
</p>

## 📋 Information

| | |
|---|---|
| Version | 2.0.0 |
| Website | [TeraDL](https://teradl.dapuntaratya.com) |
| API | [TeraDL API](https://teradl-api.dapuntaratya.com) |
| API Doc | [Documentation](/api/README(EN).md) |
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

## 🚀 Key Features

- ⚡ **Download Terabox Files** - Download files from Terabox without needing to create an account or install the application
- 🎬 **Video Streaming** - Watch videos directly from your browser without downloading them first
- 📂 **Multi-Format** - Support for various file formats (video, images, documents, archives, etc.)
- 🔄 **Multi-Mode** - Multiple download modes to ensure reliability
- 🌐 **Public API** - API that can be used to integrate with other applications

## 📝 Changelog

### **What's New In Version 2.0?**
- **Performance Optimization**
  - Implementation of caching system to reduce server load and speed up responses
  - Improved error handling for better stability
  - Implementation of connection pooling and retry strategy for more reliable connections
  - Addition of request timeouts to prevent hanging requests
  - Code refactoring to improve maintainability

- **Backend Improvements**
  - Better request validation to prevent errors
  - Standardization of API response format
  - Addition of logging for easier debugging
  - Implementation of multithreading to handle concurrent requests

- **Additional File Format Support**
  - Video: `.webm`, `.flv` (additional)
  - Images: `.bmp`, `.tiff` (additional)
  - Documents: `.doc`, `.xlsx`, `.xls`, `.pptx`, `.ppt`, `.txt` (additional)
  - Archives: `.tar`, `.gz` (additional)

### **What's New In Version 1.5?**
- Bug fixes for download & streaming issues
- Using service from [`hnn`](https://terabox.hnn.workers.dev/) to get download URLs
- Using `Terabox Proxy` for video streaming
- New UI design

### **What's New In Version 1.4?**
- Live video streaming feature
- Support for downloading various file formats
  - Video: `.mp4`, `.mov`, `.mkv`, `.m4v`, `.asf`, `.avi`, `.wmv`, `.m2ts`, `.3g2`
  - Images: `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.svg`
  - Others: `.pdf`, `.docx`, `.zip`, `.rar`, `.7z`

### **What's New in Version 1.3?**
- Added new mode *(`get link` with `cookies` from server side)* so that download URLs are more durable, minimizing errors, and making the download process faster
  - **Mode 1**: Using dynamic cookies obtained from scraping in real time
  - **Mode 2**: Using static cookies from admin (admin account login session)
- Auto switch mode if `cookies` from server side are invalid

### **What's New in Version 1.2?**
- [TeraDL](https://teradl.dapuntaratya.com/) is a continuation project of [TeraStream](https://terastream.dapuntaratya.com/)
- Fixed `get file` which previously had errors
- Changes in programming logic for `get file` and `get link` for faster loading process
- Changes in appearance to be simpler and more attractive

## 💻 Installation and Usage

### Requirements
- Python 3.6+
- Flask
- Requests

### Installation

1. Clone the repository
```bash
git clone https://github.com/Dapunta/TeraDL.git
cd TeraDL
```

2. Install dependencies
```bash
pip install -r backend/requirements.txt
```

3. Run the application
```bash
cd backend
python flask_app.py
```

4. Open `index.html` in your browser or use a live-server

## ⚙️ Architecture

### Backend
The backend is built with Flask and provides 3 main endpoints:
- `/get_config` - Get server configuration and status
- `/generate_file` - Get file information from Terabox URL
- `/generate_link` - Generate download links from file information

Backend optimizations include:
- Caching system to reduce server load
- Request validation to prevent errors
- Comprehensive error handling
- Connection pooling for more reliable connections

### Frontend
The frontend is built with HTML, CSS, and vanilla JavaScript, providing a simple and intuitive interface to access backend features.

## ⚠️ Notes

> [!TIP]  
> If you want to run locally, make sure `flask_app.py` is running  
> Then run *live-server* or *localhost* on `index.html`  

> [!WARNING]  
> This platform only works for links related to Terabox  
> Examples: `1024terabox`, `freeterabox`, `nephobox`, and others  

> [!CAUTION]  
> Do not abuse, use it wisely!  
> All actions are the responsibility of the user  

## 📄 License

This project is open source and available for use under the terms of the [MIT License](LICENSE).

## 🙏 Contribution

Contributions are always welcome! If you want to contribute, please create a pull request or open an issue for discussing new features or bug fixes.
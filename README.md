<div align="center">
  <h1>🔗 URL Shortener</h1>
  <p>
    <img src="https://img.shields.io/badge/Django_4-092E20?style=flat-square&logo=django&logoColor=white" />
    <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
    <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" />
    <img src="https://img.shields.io/badge/QR_Code-FF6F00?style=flat-square&logo=google&logoColor=white" />
  </p>
  <p><i>Simple URL shortening service with QR code generation</i></p>
</div>

---

A clean and simple URL shortening service built with Django. Shorten long URLs and generate QR codes for easy sharing.

## ✨ Features

- ✂️ **URL shortening** — turn long links into short ones
- 📱 **QR code generation** — auto-generated QR for every short link
- 🔢 **Click tracking** — see how many times your links are used
- 🧼 **Clean interface** — simple and functional
- 🐍 **Built with Django** — reliable and maintainable

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| **Framework** | Django 4.2+ |
| **Language** | Python |
| **Database** | SQLite |
| **Libraries** | qrcode, Pillow |

## 🚦 Getting Started

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## 📄 License

MIT

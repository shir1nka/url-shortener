# URL Shortener

A URL shortening service with QR code generation. Built with Django.

## Features

- Shorten long URLs
- QR code generation for each shortened URL
- Click tracking
- Clean and simple interface

## Tech Stack

- **Framework:** Django 4.2+
- **Language:** Python
- **Database:** SQLite
- **Libraries:** qrcode, Pillow

## Getting Started

```bash
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## License

MIT

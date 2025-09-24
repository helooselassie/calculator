# Scientific Calculator Web App 🧮

A Django-powered **scientific calculator** with support for arithmetic, trigonometry, and other math functions.  
It evaluates expressions safely on the backend and keeps a history of recent calculations.

---

## 🚀 Features
- Safe evaluation of math expressions (`+ - * / ^`, `sin`, `cos`, `sqrt`, `pi`, `e`, etc.)
- History of recent calculations stored in the database
- Responsive frontend (AJAX updates without page reloads)
- Admin panel to view stored calculations
- Static file handling via [WhiteNoise](http://whitenoise.evans.io/en/stable/)
- Ready for deployment with **Gunicorn + Nginx**

---

## 📦 Tech Stack
- [Python 3.10+](https://www.python.org/)
- [Django 5.2](https://www.djangoproject.com/)
- [WhiteNoise](https://whitenoise.readthedocs.io/en/stable/) for static files
- [Gunicorn](https://gunicorn.org/) + Nginx (production)
- SQLite (default), easily switchable to PostgreSQL

---

## ⚙️ Installation

Clone the repo and create a virtual environment:

```bash
git clone https://github.com/helooselassie/calcsite.git
cd calcsite

# create & activate virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

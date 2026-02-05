# YourStore - Home Decor E-commerce Website.

A beautiful Django-based e-commerce website for home decor products with Tailwind CSS styling.

## Features

- 🏠 **Product Catalog** - 34 curated home decor products across 11 categories
- 🛒 **Shopping Cart** - Add, update, remove items
- ❤️ **Wishlist** - Save favorite products
- 👤 **User Accounts** - Registration, login, profile management
- 📦 **Order Management** - Checkout and order history
- 🔐 **Admin Panel** - Full dashboard with product, order, and user management

## Categories

Living Room, Bedroom, Kitchen, Dining, Bathroom, Office, Outdoor, Wall Decor, Lighting, Rugs & Textiles, Plants & Planters

---

## 🚀 Quick Setup

### For Windows Users

1. **Install Python 3.10+** from [python.org](https://www.python.org/downloads/)
   - ✅ Check "Add Python to PATH" during installation

2. **Open Command Prompt** and navigate to project folder:
   ```cmd
   cd path\to\yourstore
   ```

3. **Run the setup script:**
   ```cmd
   setup_windows.bat
   ```

4. **Or manual setup:**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py setup_store
   python manage.py runserver
   ```

5. **Open browser:** http://127.0.0.1:8000

---

### For macOS/Linux Users

1. **Open Terminal** and navigate to project folder:
   ```bash
   cd path/to/yourstore
   ```

2. **Run setup:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py setup_store
   python manage.py runserver
   ```

3. **Open browser:** http://127.0.0.1:8000

---

## 📁 What to Share

When sharing this project, **DO NOT include:**
- `venv/` folder (virtual environment is OS-specific)
- `__pycache__/` folders
- `*.pyc` files
- `db.sqlite3` (if you want a fresh database)

**Include everything else!**

---

## 🔑 Admin Access

After running `setup_store`, an admin user is created:
- **URL:** http://127.0.0.1:8000/admin-panel/login/
- **Username:** `admin`
- **Password:** `admin123`

---

## 📱 Pages

| Page | URL |
|------|-----|
| Home | http://127.0.0.1:8000 |
| Products | http://127.0.0.1:8000/products/ |
| About | http://127.0.0.1:8000/about/ |
| Contact | http://127.0.0.1:8000/contact/ |
| Login | http://127.0.0.1:8000/user/login/ |
| Register | http://127.0.0.1:8000/user/register/ |
| Cart | http://127.0.0.1:8000/user/cart/ |
| Admin Panel | http://127.0.0.1:8000/admin-panel/login/ |

---

## 🛠️ Tech Stack

- **Backend:** Django 6.0.2
- **Frontend:** Tailwind CSS (CDN)
- **Icons:** Font Awesome 6.0
- **Fonts:** Playfair Display + Lato (Google Fonts)
- **Database:** SQLite
- **Charts:** Chart.js (Admin Dashboard)

---

## 📦 Requirements

```
Django==6.0.2
Pillow==12.1.0
asgiref==3.11.1
sqlparse==0.5.5
```

---

## 🆘 Troubleshooting

### "Python not found"
- Make sure Python is installed and added to PATH
- Try `python3` instead of `python`

### "Module not found"
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt`

### "Port already in use"
- Use different port: `python manage.py runserver 8001`

---

Enjoy your store! 🏪

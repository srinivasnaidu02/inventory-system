# 📦 Inventory Management System

A full-stack inventory management system built with Django REST Framework and React.js

------------------------------------------------------------------------------------------------------

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Django | Backend Framework |
| Django REST Framework | API Development |
| React.js | Frontend Framework |
| SQLite | Database |
| Axios | HTTP Requests |
| React Router | Navigation |
| CSS3 | Styling |

------------------------------------------------------------------------------------------------------

## ✨ Features

- ✅ Dashboard with real-time statistics
- ✅ Product Management (CRUD)
- ✅ Category Management (CRUD)
- ✅ Stock Movement Tracking (In/Out)
- ✅ Low Stock Alerts
- ✅ Search and Filter Products
- ✅ Export Products to CSV
- ✅ Dark Mode Toggle
- ✅ Responsive Design

------------------------------------------------------------------------------------------------------

## 📁 Project Structure 

inventory-system/
│
├── backend/ # Django Backend
│ ├── backend/
│ │ ├── settings.py
│ │ ├── urls.py
│ │ └── wsgi.py
│ ├── inventory/
│ │ ├── models.py # Database Models
│ │ ├── views.py # API Views
│ │ ├── serializers.py # Data Serializers
│ │ ├── urls.py # API URLs
│ │ └── admin.py # Admin Config
│ └── manage.py
│
├── frontend/ # React Frontend
│ ├── src/
│ │ ├── components/
│ │ │ └── Sidebar.js
│ │ ├── pages/
│ │ │ ├── Dashboard.js
│ │ │ ├── Products.js
│ │ │ ├── Categories.js
│ │ │ ├── StockMovements.js
│ │ │ └── LowStock.js
│ │ ├── services/
│ │ │ └── api.js
│ │ ├── App.js
│ │ └── App.css
│ └── package.json
│
└── README.md 

______________________________________________________________________________________________________

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- npm

---

### 1. Clone the Repository ## Setup Backend (Django)

```bash
git clone https://github.com/srinivasnaidu02/inventory-system.git
cd inventory-system

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Mac/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install django djangorestframework django-cors-headers

# Go to backend folder
cd backend

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Add sample data
python manage.py add_sample_data

# Create admin user
python manage.py createsuperuser

# Start Django server
python manage.py runserver 

____________________________________________________________________________________________

 Setup Frontend (React)

# Open new terminal
# Go to frontend folder
cd inventory-system/frontend

# Install dependencies
npm install

# Start React app
npm start


🌐 Access The Application
Service	URL
React App	http://localhost:3000
Django API	http://127.0.0.1:8000/api/
Django Admin	http://127.0.0.1:8000/admin/

📡 API Endpoints
Method	Endpoint	Description
GET	/api/products/	Get all products
POST	/api/products/	Create product
GET	/api/products/{id}/	Get one product
PUT	/api/products/{id}/	Update product
DELETE	/api/products/{id}/	Delete product
GET	/api/products/low_stock/	Get low stock
GET	/api/products/dashboard_stats/	Get stats
GET	/api/categories/	Get all categories
POST	/api/categories/	Create category
PUT	/api/categories/{id}/	Update category
DELETE	/api/categories/{id}/	Delete category
GET	/api/stock-movements/	Get all movements
POST	/api/stock-movements/	Record movement
👤 Author
Name: Bavireddyvenkatasrinivas
GitHub: https://github.com/srinivasnaidu02


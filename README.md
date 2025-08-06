# Gaming Top-Up Management System

A Django-based backend system for managing gaming top-up services, featuring REST API implementation, validation logic, and analytics dashboard.

## Features

### Level 1 - Easy (Model Setup + Admin)
- Django project `matrixsols_topup_project` with `topup` app
-  Game model with name, game_id, and is_active fields
-  TopUpProduct model with game relationship, name, price, and in_game_currency
-  Django Admin integration with list display and search functionality

### Level 2 - Medium (Top-Up API)
-  Django REST Framework implementation
-  POST `/api/topup/` endpoint
-  Comprehensive validation logic
-  TopUpOrder model with user_email, product, status, and timestamps
-  Game and product validation

### Level 3 - Hard (Analytics Dashboard)
-  Protected dashboard view at `/dashboard/`
-  Top 5 Most Purchased Top-Up Products
-  Daily Revenue (last 7 days) from successful orders
-  Failed Payment Count (current month)
-  Modern, responsive UI with charts and tables

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation

1. **Create and activate virtual environment**
   ```
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # On Windows (Command Prompt):
   venv\Scripts\activate.bat
   
   ```

2. **Install dependencies**
   ```
   pip install -r requirements.txt
   ```

3. **Run migrations**
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create superuser**
   ```
   python manage.py createsuperuser
   ```

5. **Load sample data (optional)**
   ```
   python manage.py load_sample_data
   ```

6. **Run the development server**
   ```
   python manage.py runserver
   ```

## Usage

### Admin Interface
- Access: `http://localhost:8000/admin/`
- Username: `admin` (or your created superuser)
- Password: (set during superuser creation)

### API Endpoints

#### POST /api/topup/
Create a new top-up order.

**Request Body:**
```json
{
  "gamename": "PUBG Mobile",
  "game_id": "pubg123",
  "product_name": "UC Pack 500",
  "product_id": 4,
  "product_price": 399,
  "user_email": "player@example.com",
  "payment_status": "pending"
}
```

**Response:**
```json
{
  "id": 1,
  "user_email": "player@example.com",
  "product": {
    "id": 4,
    "game": {
      "id": 1,
      "name": "PUBG Mobile",
      "game_id": "pubg123",
      "is_active": true
    },
    "name": "UC Pack 500",
    "price": "399.00",
    "in_game_currency": 500
  },
  "status": "pending",
  "created_at": "2025-08-05T17:50:00Z"
}
```

### Dashboard
- Access: `http://localhost:8000/dashboard/`
- Requires login (use admin credentials)
- Shows analytics and insights

## Models

### Game
- `name`: CharField - Game name
- `game_id`: CharField - Unique game identifier
- `is_active`: BooleanField - Game status

### TopUpProduct
- `game`: ForeignKey to Game - Associated game
- `name`: CharField - Product name
- `price`: DecimalField - Product price
- `in_game_currency`: IntegerField - In-game currency amount

### TopUpOrder
- `user_email`: EmailField - Customer email
- `product`: ForeignKey to TopUpProduct - Ordered product
- `status`: CharField - Order status (pending/success/failed)
- `created_at`: DateTimeField - Order creation timestamp

## Validation Rules

1. **Game Validation**: Game must exist and be active
2. **Product Validation**: Product must exist and be associated with the specified game
3. **Price Validation**: Product price must match the request price
4. **Email Validation**: User email must be valid format

## Analytics Features

### Dashboard Metrics
- **Top 5 Most Purchased Products**: Shows products with highest order counts
- **Daily Revenue**: Last 7 days revenue from successful orders
- **Failed Payments**: Current month failed payment count



## Testing

### Sample Data
The system includes sample data for testing:
- 4 games (3 active, 1 inactive)
- 7 top-up products across different games
- 10 sample orders with various statuses

### API Testing
You can test the API using curl or any API client:

```cmd
curl -X POST http://localhost:8000/api/topup/ ^
  -H "Content-Type: application/json" ^
  -d "{\"gamename\": \"PUBG Mobile\", \"game_id\": \"pubg123\", \"product_name\": \"UC Pack 500\", \"product_id\": 1, \"product_price\": 399, \"user_email\": \"test@example.com\", \"payment_status\": \"pending\"}"
```

## Project Structure

```
Django-coding-task/
├── venv/                          # Virtual environment
├── matrixsols_topup_project/      # Main project
│   ├── settings.py                # Project settings
│   ├── urls.py                    # Main URL configuration
│   └── wsgi.py                    # WSGI configuration
├── topup/                         # Topup app
│   ├── models.py                  # Database models
│   ├── views.py                   # API and dashboard views
│   ├── serializers.py             # DRF serializers
│   ├── admin.py                   # Admin configuration
│   ├── urls.py                    # App URL configuration
│   ├── templates/                 # HTML templates
│   │   └── topup/
│   │       └── dashboard.html     # Dashboard template
│   └── management/                # Management commands
│       └── commands/
│           └── load_sample_data.py
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── README.md                      # This file
└── test_api.py                    # API testing script
```



 
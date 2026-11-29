# Order Management API

REST API built with FastAPI, SQLAlchemy, and PostgreSQL for managing customers, products, and orders.

## Setup

1. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate

2. Install dependencies:
   pip install -r requirements.txt

3. Set the database password:
   $env:DB_PASSWORD="your_password"

4. Run the server:
   uvicorn main:app --reload

5. Open http://127.0.0.1:8000/docs
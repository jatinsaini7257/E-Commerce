### Project Name

E-Commerce API


### Short Description


 A RESTful E-Commerce API built using Python, Django REST Framework (DRF). This project provides APIs for user authentication, customer registration, product management, and shopping cart management.


## Setup and Installation


### 1. Clone the Repository

```bash
git clone https://github.com/jatinsaini7257/E-Commerce.git
```

### 2. Navigate to the Project Directory

```bash
cd commerce
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

### 8. Open API Documentation

Once the server starts, open the following URLs:

- **Swagger:** http://127.0.0.1:8000/api/docs/

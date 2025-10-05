# Movie Ticket Booking System

A Django REST API backend for movie ticket booking with seat selection, JWT authentication, and interactive Swagger UI documentation.

---

## Features

- User sign up and login with JWT authentication
- List and browse movies and showtimes
- Book a seat for any show (with seat number)
- View your bookings
- Cancel existing bookings
- Full API documentation available via Swagger UI

---

## 🛠 Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/AnkithRangrej/movie-ticket-booking-system.git
   cd movie-ticket-booking-system
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv env
   # On Windows:
   env\Scripts\Activate
   # On Linux/macOS:
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

---

## 🔑 How to Generate JWT Tokens and Use the APIs

1. **Sign up a new user**
   - `POST /signup/` with JSON: `{ "username": "yourname", "password": "yourpassword" }`
2. **Obtain JWT tokens**
   - `POST /login/` with your credentials to receive `access` and `refresh` tokens.
3. **Authorize API requests**
   - In Swagger (`/swagger/`), click "Authorize" and paste your token:
     ```
     Bearer <your_access_token>
     ```
   - In Postman, add header:
     ```
     Key: Authorization
     Value: Bearer <your_access_token>
     ```

---

## 📋 Common API Endpoints

- **Movie list:** `GET /movies/`
- **Showtimes for movie:** `GET /movies/{id}/shows/`
- **Book a seat:** `POST /shows/{show_id}/book/` (Body: `{ "seat_number": N }`)
- **View your bookings:** `GET /my-bookings/`
- **Cancel booking:** `POST /bookings/{booking_id}/cancel/`

Use `/swagger/` for full interactive docs and all API options.

---

## 📚 API Documentation

Interactive Swagger/OpenAPI docs:
```
http://127.0.0.1:8000/swagger/
```

- Full request/response samples for every endpoint
- "Try it out" experience for local development

---

## 📦 Project Structure

```
movie-ticket-booking-system/
├── bookings/                  # Django app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
├── ticket_booking_system/     # Project config
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
├── manage.py
├── requirements.txt
├── README.md
```

---

## 📝 Notes

- **Python 3.10+** and **Django 5.2+** are recommended.
- Keep your environment variables and secret keys out of version control.
- See `requirements.txt` for all dependencies.

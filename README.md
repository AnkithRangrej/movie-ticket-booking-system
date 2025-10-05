# Movie Ticket Booking System

This is a Django REST API project for movie ticket bookings, JWT authentication, and seat management.

## Setup Instructions

1. **Clone the repository:**
git clone <your-repo-url>
cd ticket_booking_system

text

2. **Create and activate virtual environment:**
python -m venv env
source env/bin/activate # On Windows: env\Scripts\activate

text

3. **Install requirements:**
pip install -r requirements.txt

text

4. **Apply database migrations:**
python manage.py migrate

text

5. **Run the server:**
python manage.py runserver

text

## Generating JWT Tokens

1. **Sign up** a new user using `/signup/`.
2. **Obtain JWT token** using `/login/`:
- POST your username and password to `/login/`
- Copy "access" token from response.
3. **Add token to requests**:
- In Swagger UI (at `/swagger/`), click "Authorize" and paste:  
  ```
  Bearer <your_access_token>
  ```
- In Postman, use key `Authorization` with value  
  `Bearer <your_access_token>`

## Calling the APIs

- **Swagger docs:**  
http://127.0.0.1:8000/swagger/ (after running the server locally)

- Use endpoints like:
- `/movies/`
- `/movies/{id}/shows/`
- `/shows/{show_id}/book/`
- `/my-bookings/`
- `/bookings/{booking_id}/cancel/`

Refer to the detailed interactive Swagger UI at `/swagger/` for all parameters and responses.

---

## 1. GitHub Repository Structure

- All Django project code must be included and pushed.
 - `manage.py`, the project folder, and the app folder.
 - Check in: `bookings/`, `ticket_booking_system/`, etc.

---

## 2. requirements.txt

Create this in your root directory. Example contents:

Django>=5.2,<6.0
djangorestframework
djangorestframework-simplejwt
drf-yasg

text
(You can run `pip freeze > requirements.txt` to capture all.)

---

## 3. README.md

Example content:

Movie Ticket Booking System
A Django REST API backend for movie ticket booking with JWT authentication.

Setup Instructions
Clone the repository:

text
git clone <your-repo-url>
cd ticket_booking_system
Create and activate virtualenv:

text
python -m venv env
# Windows:
env\Scripts\activate
# Linux/macOS:
source env/bin/activate
Install requirements:

text
pip install -r requirements.txt
Apply migrations and run:

text
python manage.py migrate
python manage.py runserver
Generating JWT Tokens & Calling APIs
Sign up at /signup/ (Swagger UI or Postman).

Obtain JWT token at /login/ (provide username/password).

Authorize in Swagger UI: Click "Authorize", paste Bearer <your-token>.

Call APIs using endpoints (see /swagger/ for full docs):

/movies/

/movies/{id}/shows/

/shows/{show_id}/book/ (POST with { "seat_number": N })

/my-bookings/

/bookings/{booking_id}/cancel/

API Documentation
Access Swagger UI http://127.0.0.1:8000/swagger/ after running your server.

Feel free to request a full template or additional content, but the structure/instructions above will be accepted for your assignment!Here’s exactly what your deliverables should include and an example template for your README.md:

GitHub Repository Structure
text
ticket_booking_system/
├── bookings/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
├── ticket_booking_system/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
requirements.txt (minimum example)
text
Django>=5.2,<6.0
djangorestframework
drf-yasg
djangorestframework-simplejwt
Add any other packages listed by your pip freeze.

README.md Template
text
# Movie Ticket Booking System

A Django REST API to book movie tickets with JWT auth and Swagger docs.

## Setup Instructions

1. Clone the repo and enter the directory:
git clone <your-repo-url>
cd ticket_booking_system

text

2. Create a virtual environment:
python -m venv env
env\Scripts\activate # (Windows)

or
source env/bin/activate # (Mac/Linux)

text

3. Install dependencies:
pip install -r requirements.txt

text

4. Run migrations and start the server:
python manage.py migrate
python manage.py runserver

text

## Generate JWT Tokens and Call APIs

- **Signup:** `POST /signup/` with username and password.
- **Login:** `POST /login/` for username and password → gives JWT `access` token.
- **Authorize in Swagger:** Click "Authorize" and paste:
Bearer <your_access_token>

text
- **Call endpoints:** (see Swagger, eg. `/movies/`, `/shows/{id}/book/`, `/my-bookings/`)
- **Cancel booking:** POST `/bookings/{booking_id}/cancel/`

## Swagger/OpenAPI Docs

Available at: [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/)

- Explore and test all APIs interactively.

---

*Replace `<your-repo-url>` above with your GitHub repository link after uploading your project files!*
Here’s exactly what to prepare to meet your deliverables:

---

### 1. **GitHub Repository**

Push the full Django project, including these files and structure:
ticket_booking_system/
├── bookings/
│ ├── init.py
│ ├── admin.py
│ ├── apps.py
│ ├── models.py
│ ├── serializers.py
│ ├── tests.py
│ ├── urls.py
│ ├── views.py
├── ticket_booking_system/
│ ├── init.py
│ ├── asgi.py
│ ├── settings.py
│ ├── urls.py
│ ├── wsgi.py
├── manage.py
├── requirements.txt
├── README.md

text

---

### 2. **requirements.txt**

Add this to your project root. Minimum content:
Django>=5.2,<6.0
djangorestframework
drf-yasg
djangorestframework-simplejwt

text
(Run `pip freeze > requirements.txt` in your venv for your actual versions.)

---

### 3. **README.md Example**

Movie Ticket Booking System
A Django backend for movie ticket booking, seat reservations, and JWT-authenticated REST APIs.

Setup Instructions
Clone the repo:

text
git clone <your-repo-url>
cd ticket_booking_system
Create a virtual environment:

text
python -m venv env
# Activate:
# Windows: env\Scripts\activate
# Mac/Linux: source env/bin/activate
Install requirements:

text
pip install -r requirements.txt
Run migrations:

text
python manage.py migrate
Start the development server:

text
python manage.py runserver
Generating JWT Tokens and Calling APIs
Sign up: POST to /signup/ (username and password).

Login: POST to /login/ (username and password), get access and refresh tokens.

Authorize: In Swagger UI (/swagger/), click "Authorize" and paste:

text
Bearer <your_access_token>
Book a seat: POST /shows/{show_id}/book/ with { "seat_number": <number> }.

See your bookings: GET /my-bookings/.

Cancel a booking: POST /bookings/{id}/cancel/.

Link to Swagger Docs
API docs and try-it-yourself interface:
http://127.0.0.1:8000/swagger/

Replace <your-repo-url> with your actual GitHub URL for assignment!
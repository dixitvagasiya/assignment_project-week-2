# Class Assignment Help (Week 2)

## ચલાવવા માટે (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env
    python manage.py makemigrations accounts
    python manage.py migrate
    python manage.py runserver

Mac/Linux: `source venv/bin/activate` અને `cp .env.example .env`

Browser માં ખોલો: http://127.0.0.1:8000/

`.env` માં SECRET_KEY ની જગ્યાએ તમારી પોતાની લાંબી random key લખો.

## Admin
    python manage.py createsuperuser
પછી http://127.0.0.1:8000/admin/

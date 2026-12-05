# Onah Samuel Iyojeni — Portfolio

A personal portfolio built with Django, HTML, CSS and JavaScript.

## Run locally (Windows PowerShell)

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Add your portrait

Place your photo at:

`portfolio/static/portfolio/images/profile.jpg`

Use your original photo; this starter project does not edit it.

## Before deploying

Set a secure `SECRET_KEY`, set `DEBUG=False`, configure `ALLOWED_HOSTS`,
and follow Render's current Django deployment instructions.

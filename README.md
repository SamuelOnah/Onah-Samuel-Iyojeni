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

Place your original photo at:

`portfolio/static/portfolio/images/profile.jpeg`

## Deployment

This project is prepared for deployment on Render. Production environment variables must be configured before deployment.
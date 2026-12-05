from django.shortcuts import render

def home(request):
    projects = [
        {
            "name": "Campus Ticket AI",
            "description": "An AI-powered tool for analysing and organising campus support tickets.",
            "stack": "Python · FastAPI · AI APIs",
            "url": "https://github.com/SamuelOnah",
        },
        {
            "name": "CLI Projects",
            "description": "Small command-line projects built while strengthening my programming fundamentals.",
            "stack": "Python",
            "url": "https://github.com/SamuelOnah",
        },
    ]
    return render(request, "portfolio/index.html", {"projects": projects})

from django.shortcuts import render
from datetime import datetime

class User:

    def __init__(self,name,age):
        self.name = name
        self.age = age

def home(request):
    context = {
        "name" : "Om Gore",
        "age" : 23,
        "skills" : ["python" , "Django" , "React"],
        "user" : User("Om",23),
        "blog" : {
            "title" : "Django template intro",
            "author": {
                "name" : "Sane Guruji"
                },
            "content" : "<b>This is Bold</b>",
            "created_at" : datetime(2026,12,28,9,30)
        },
        "empty_value" : None,
        

    }
    return render(request , "blog/home.html" , context)


# Create your views here.

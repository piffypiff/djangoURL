from django.http import HttpResponse

def index(request):
    return HttpResponse('<a href="/user/Kolya&Pivo">Мой профиль</a>')

def user_profile(request, username):
    return HttpResponse(f"Профиль пользователя: {username}")

def article_detail(request, id):
    return HttpResponse(f"Вы просматриваете статью с номером {id}")

#http://127.0.0.1:8000/article/5/
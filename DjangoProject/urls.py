

from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from django.http import HttpResponse, Http404

def gugu(request, num):
    context = {
        'num': num,
        'results': [num * i for i in range(1, 10)]
    }
    return render(request, template_name='gugu.html', context)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('gugu/<int:num>/', gugu),
]

"""
movie_list = [
    {'title' : '파묘', 'director':'장재현'},
    {'title' : '듄', 'director':'드니 뵐뇌브'}
]
def index(request):
    return HttpResponse('<h1>Hello World!</h1>')

def book_list(request):
    book_text = ''
    for i in range(0,10):
        book_text += f'Book {i}<br>'
    return HttpResponse(book_text)

def book(request, num):
    book_text = f'book {num}번 페이지입니다.'
    return HttpResponse(book_text)

def language(request, lang):
    return HttpResponse(f'<h1>{lang}언어페이지!!</h1>')

def movies(request):
    movie_title = [movie['title'] for movie in movie_list]
    response_text = ''
    for index, title in enumerate(movie_title):
        response_text += f'<a href="/movie/{index}/">{title}</a><br>'
    return HttpResponse(response_text)
    from django.shortcuts import render
    return render(request, template_name='movies.html', context={'movie_list': movie_list})


def movie_detail(request, index):
    movie = movie_list[index]
    if index > len(movie_list) - 1:
        raise Http404
    response_text = f'<h1>{movie["title"]}</h1> <p>{movie["director"]}</p>'
    return HttpResponse(response_text)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index),
    path('book_list/', book_list),
    path('book_list/<int:num>/', book_list),
    path('language/<str:lang>', language), #특별한 경우가 아니면 str은 안쓴다.
    path('movie/', movies),
    path('movie/<int:index>/', movie_detail),
]
"""
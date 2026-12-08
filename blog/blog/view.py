from pydoc import browse

from django.http import HttpResponse
from django.shortcuts import render


def main_page(request):
    title = "Главная"
    return render(request, "./base.html")


def about_blog(request):
    title = "О блоге"
    return render(request, "./about_blog.html")


def post_page (request):
    title = "Страница поста"
    return render(request, "./post_page.html")

def reviews (request):
    title = "Отзывы"
    return render(request, "./reviews.html")

def thanks (request):
    title = "Отзывы"
    return render(request, "./thanks.html")
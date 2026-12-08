from django.shortcuts import render, redirect
from .models import Reviews

def main_page(request):
    reviews = Reviews.objects.all()
    title = "Главная"
    return render(request, "./base.html")

def reviews(request):
    if request.method == 'POST':
        Reviews.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            text=request.POST.get('text'),
        )
        return redirect('thanks')
    return render(request, 'reviews.html')

def thanks (request):

    title = "Спасибо за отзыв"
    return render(request, "./thanks.html")

from django.urls import path, include
from .views import *

urlpatterns = [
    path('', reviews),
    path('reviews/', reviews),
    path('thanks/', thanks, name='thanks'),
]



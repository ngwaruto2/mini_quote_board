from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_view),
    path('quote/', views.quote_view),
    path('about/', views.about_view),
]

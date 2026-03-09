from django.urls import path
from . import views

urlpatterns = [
path('', views.vote_page, name="vote"),
path('results/', views.results, name="results"),
]
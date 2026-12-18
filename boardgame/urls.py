
from django.urls import path
from . import views

app_name = 'boardgame'

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_event, name='create_event'),
    path('event/<int:pk>/', views.event_detail, name='event_detail'),
    path('weather/', views.weather, name='weather'),
    path('holidays/', views.holidays, name='holidays'),
    path('postal-search/', views.postal_search, name='postal_search'),
]

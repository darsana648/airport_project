from django.urls import path
from . import views

urlpatterns = [
    path('', views.search_view, name='search'),
    path('longest/', views.longest_view, name='longest'),
    path('shortest/', views.shortest_view, name='shortest'),
    path('add/', views.add_route, name='add_route'),
]
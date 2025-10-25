from django.urls import path
from . import views

app_name = 'portal'

urlpatterns = [
    path('', views.home, name='home'),
    path('setup/', views.setup, name='setup'),
    path('generate/', views.generate_miner, name='generate_miner'),
    path('stats/', views.stats, name='stats'),
]


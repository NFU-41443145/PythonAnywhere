# village/urls.py

from django.urls import path
from . import views

app_name = 'village'

urlpatterns = [
    path('', views.home, name='home'),
    path('next/', views.next_step, name='next_step'),
    path('choose-taste/', views.choose_taste, name='choose_taste'),
    path('reset/', views.reset_journey, name='reset'),
    path('debug/', views.debug_session, name='debug_session'),  # 開發用
]
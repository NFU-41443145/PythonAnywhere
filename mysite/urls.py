# mysite/urls.py
from django.contrib import admin
from django.urls import path
# 確保引入 myapp 的 views
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_page, name='home'),
    path('about/', views.about_page, name='about'),
    path('events/', views.events_page, name='events'),
    path('contact/', views.contact_page, name='contact'),
    path('intro/',  views.intro_view, name='intro'),
    path('interested/', views.interested_view, name='interested'),
    path('vegetable/', views.vegetable),
    path('fruit/', views.fruit),

    # ！！！把原本 include('village.urls') 那行刪掉或改成下面這樣！！！
    # 將首頁直接對應到 myapp 的 home 視圖函數
    path('', views.home, name='home'),
    path('events/<int:event_id>/', views.event_detail, name='event_detail'),
    path('usr-courses/', views.usr_courses_page, name='usr_courses'),
]
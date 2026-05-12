# myapp/admin.py
from django.contrib import admin
from .models import VillageService, Event

# 把 VillageService 註冊到後台，這樣你等一下才能在網頁後台新增資料
admin.site.register(VillageService)
admin.site.register(Event)
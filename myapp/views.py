# myapp/views.py
from django.shortcuts import render, get_object_or_404
from .models import VillageService # 記得 import 你的 Model
from .models import Event  # 確保有這行

# ==========================================
# 這是這次作業三需要的：三生共好首頁 (輪播圖與卡片)
# ==========================================
def home(request):
    # 從資料庫抓取勾選為輪播圖的項目
    carousel_items = VillageService.objects.filter(is_carousel=True)
    # 從資料庫抓取所有的項目（用來做下面的卡片）
    card_items = VillageService.objects.all()

    context = {
        'carousel_items': carousel_items,
        'card_items': card_items,
    }
    return render(request, 'index.html', context)

# ==========================================
# 這是你之前的作業留下來的，必須放著，不然 urls.py 會報錯
# ==========================================
def intro_view(request):
    return render(request, 'intro.html')

def interested_view(request):
    return render(request, 'interested.html')

def vegetable(request):
    return render(request, 'vegetable.html', locals())

def fruit(request):
    return render(request, 'fruit.html', locals())


def home_page(request):
    latest_events = Event.objects.all().order_by('-date')[:3]
    return render(request, 'home.html', {'latest_events': latest_events})

def about_page(request):
    return render(request, 'about.html')

def contact_page(request):
    return render(request, 'contact.html')

def events_page(request):
    # 從資料庫把剛剛新增的所有活動撈出來
    events_data = Event.objects.all().order_by('-date') # 依日期新到舊排序
    return render(request, 'events.html', {'all_events': events_data})

def event_detail(request, event_id):
    # 根據網址傳來的 event_id 去資料庫找對應的活動
    # 如果找不到（例如亂打網址），就會很聰明地顯示 404 錯誤網頁，不會當機
    event = get_object_or_404(Event, id=event_id)

    # 找到後，把資料打包成 'event' 送給 event_detail.html
    return render(request, 'event_detail.html', {'event': event})

def usr_courses_page(request):
    return render(request, 'usr_courses.html')
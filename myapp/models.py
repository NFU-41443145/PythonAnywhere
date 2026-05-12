from django.db import models

class VillageService(models.Model):
    # 分類選項：三生
    CATEGORY_CHOICES = [
        ('生產', '生產'),
        ('生態', '生態'),
        ('生活', '生活'),
    ]

    title = models.CharField(max_length=100, verbose_name="服務/景點名稱")
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, verbose_name="三生分類")
    description = models.TextField(verbose_name="設計理念或描述")
    # 為了方便在 PythonAnywhere 操作，圖片建議直接用網路連結(URLField)最不容易出錯
    image_url = models.URLField(max_length=500, verbose_name="圖片網址")

    # 用這個欄位來決定這個項目要不要出現在輪播圖
    is_carousel = models.BooleanField(default=False, verbose_name="顯示於輪播圖")

    def __str__(self):
        return f"[{self.category}] {self.title}"


class Event(models.Model):
    title = models.CharField(max_length=100, verbose_name="活動名稱")
    description = models.TextField(verbose_name="活動描述")
    date = models.DateField(verbose_name="活動日期")
    image_url = models.URLField(max_length=500, verbose_name="圖片網址", blank=True, null=True)

    def __str__(self):
        return self.title
from django.db import models
from django.contrib.auth.models import User

class Document(models.Model):
    # Статусы обработки
    class Status(models.TextChoices):
        UPLOADED = 'uploaded', 'Загружен'
        PROCESSING = 'processing', 'В обработке'
        COMPLETED = 'completed', 'Завершено'
        FAILED = 'failed', 'Ошибка'

    # Юрисдикции
    class Jurisdiction(models.TextChoices):
        KG = 'KG', 'Кыргызстан'
        US = 'US', 'США'
        EU = 'EU', 'ЕС'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='documents')
    file = models.FileField(upload_to='contracts/%Y/%m/%d/')
    file_name = models.CharField(max_length=255)
    jurisdiction = models.CharField(
        max_length=10, 
        choices=Jurisdiction.choices, 
        default=Jurisdiction.KG
    )
    status = models.CharField(
        max_length=20, 
        choices=Status.choices, 
        default=Status.UPLOADED
    )
    
    # Поля для результата парсинга (заполнит AI инженер позже)
    raw_text = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.file_name} ({self.get_status_display()})"
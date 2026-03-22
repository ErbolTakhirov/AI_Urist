from django.db import models
from apps.documents.models import Document

class AnalysisResult(models.Model):
    # Связь "один-к-одному": один документ = один результат анализа
    document = models.OneToOneField(
        Document, 
        on_delete=models.CASCADE, 
        related_name='analysis_result'
    )
    
    summary = models.TextField(verbose_name="Краткое содержание")
    risk_score = models.IntegerField(verbose_name="Общий риск (0-100)", default=0)
    
    # JSONField идеально подходит для списка рисков и правок
    risks = models.JSONField(verbose_name="Список обнаруженных рисков", default=list)
    suggestions = models.JSONField(verbose_name="Предложения по правкам", default=list)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.document.file_name} - Score: {self.risk_score}"
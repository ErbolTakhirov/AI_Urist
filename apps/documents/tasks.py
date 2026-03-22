import time
from celery import shared_task
from .models import Document
from apps.analysis.models import AnalysisResult # Импортируем новую модель
# Импортируем будущий сервис
# from services.ai_service import AIService 

@shared_task
def analyze_document_task(document_id):
    try:
        doc = Document.objects.get(id=document_id)
        doc.status = Document.Status.PROCESSING
        doc.save()

        # 1. ТУТ БУДЕТ ПАРСИНГ (делает AI инженер)
        time.sleep(5) 
        extracted_text = "Пример извлеченного текста..."

        # 2. ТУТ БУДЕТ ВЫЗОВ AI (делает AI инженер)
        # result = AIService.analyze_contract(extracted_text, doc.jurisdiction)
        
        # Имитируем результат от AI
        mock_result = {
            "summary": f"Анализ документа {doc.file_name} завершен успешно.",
            "risk_score": 75,
            "risks": [{"clause": "4.2", "issue": "Слишком строгие штрафы"}],
            "suggestions": ["Снизить пеню с 1% до 0.1%"]
        }

        # 3. СОХРАНЯЕМ В БАЗУ
        AnalysisResult.objects.create(
            document=doc,
            summary=mock_result['summary'],
            risk_score=mock_result['risk_score'],
            risks=mock_result['risks'],
            suggestions=mock_result['suggestions']
        )

        doc.status = Document.Status.COMPLETED
        doc.save()

    except Exception as e:
        print(f"Ошибка при анализе: {e}")
        doc.status = Document.Status.FAILED
        doc.save()
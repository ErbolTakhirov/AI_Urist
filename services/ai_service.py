# services/ai_service.py
class AIService:
    @staticmethod
    def analyze_contract(text, jurisdiction):
        # Здесь он потом напишет вызов OpenAI
        return {
            "summary": "Это тестовое резюме договора...",
            "risk_score": 45,
            "risks": [{"point": "Пункт 1", "risk": "Высокий"}],
            "suggestions": ["Изменить срок уведомления"]
        }
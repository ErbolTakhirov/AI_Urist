from rest_framework import viewsets, parsers
from rest_framework.permissions import IsAuthenticated
from .models import Document
from .serializers import DocumentSerializer
from .tasks import analyze_document_task

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    # Разрешаем доступ только авторизованным пользователям
    permission_classes = [IsAuthenticated]
    # Используем MultiPartParser для загрузки файлов
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]

    def get_queryset(self):
        # Пользователь видит только СВОИ документы
        return self.queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        # 1. Сохраняем документ
        doc = serializer.save(user=self.request.user)
        
        # 2. ЗАПУСКАЕМ ФОНОВУЮ ЗАДАЧУ
        # .delay() говорит Celery: "Закинь в очередь и забудь, не жди выполнения"
        analyze_document_task.delay(doc.id)
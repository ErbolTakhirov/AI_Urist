from rest_framework import serializers
from .models import Document
from apps.analysis.models import AnalysisResult

class AnalysisResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisResult
        fields = ['summary', 'risk_score', 'risks', 'suggestions']

class DocumentSerializer(serializers.ModelSerializer):
    # Эти поля только для чтения (фронтенд их не присылает)
    analysis_result = AnalysisResultSerializer(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Document
        fields = [
            'id', 'file', 'file_name', 'jurisdiction', 
            'status', 'status_display', 'analysis_result', 'created_at'
        ]
        read_only_fields = ['status', 'user']

    def create(self, validated_data):
        # Автоматически берем имя файла, если оно не передано отдельно
        if 'file_name' not in validated_data:
            validated_data['file_name'] = validated_data['file'].name
        return super().create(validated_data)
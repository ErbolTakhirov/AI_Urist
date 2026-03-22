from django.contrib import admin
from .models import Document

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('file_name', 'user', 'status', 'jurisdiction', 'created_at')
    list_filter = ('status', 'jurisdiction')
    search_fields = ('file_name', 'user__username')
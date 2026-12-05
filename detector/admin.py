
from django.contrib import admin
from .models import ScanHistory


@admin.register(ScanHistory)
class ScanHistoryAdmin(admin.ModelAdmin):

    list_display = (
        'url',
        'result',
        'confidence',
        'scanned_at'
    )

    list_filter = ('result', 'scanned_at')
    search_fields = ('url',)
    readonly_fields = ('scanned_at',)

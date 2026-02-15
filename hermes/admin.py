from django.contrib import admin
from .models import EmailCampaign, Recipient


@admin.register(EmailCampaign)
class EmailCampaignAdmin(admin.ModelAdmin):
    list_display = ('name', 'gmail_address', 'status', 'total_recipients', 'emails_sent', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'gmail_address', 'subject')
    readonly_fields = ('id', 'created_at', 'updated_at', 'started_at', 'completed_at')


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = ('email', 'name', 'campaign', 'status', 'sent_at')
    list_filter = ('status', 'campaign')
    search_fields = ('email', 'name')
    readonly_fields = ('sent_at',)

from django.contrib import admin
from .models import EmailCampaign, Recipient


@admin.register(EmailCampaign)
class EmailCampaignAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'gmail_address', 'status', 'total_recipients', 'emails_sent', 'created_at')
    list_filter = ('status', 'created_at', 'user')
    search_fields = ('name', 'gmail_address', 'subject', 'user__username')
    readonly_fields = ('id', 'created_at', 'updated_at', 'started_at', 'completed_at', 'encrypted_password_preview')
    
    def encrypted_password_preview(self, obj):
        """Show that password is encrypted"""
        if obj.gmail_app_password:
            return f"🔒 Encrypted ({len(obj.gmail_app_password)} chars)"
        return "Not set"
    encrypted_password_preview.short_description = "Password Status"


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = ('email', 'name', 'campaign', 'status', 'sent_at')
    list_filter = ('status', 'campaign')
    search_fields = ('email', 'name')
    readonly_fields = ('sent_at',)

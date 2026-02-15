from django.db import models
from django.core.validators import EmailValidator
import uuid


class EmailCampaign(models.Model):
    """Model to store email campaign information"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('sending', 'Sending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200, help_text="Campaign name for your reference")
    
    # Gmail credentials
    gmail_address = models.EmailField(validators=[EmailValidator()])
    gmail_app_password = models.CharField(max_length=200, help_text="Gmail App Password")
    
    # Email content
    subject = models.CharField(max_length=500)
    body = models.TextField()
    
    # Campaign status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Statistics
    total_recipients = models.IntegerField(default=0)
    emails_sent = models.IntegerField(default=0)
    emails_failed = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.status}"


class Recipient(models.Model):
    """Model to store recipient information"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]
    
    campaign = models.ForeignKey(EmailCampaign, on_delete=models.CASCADE, related_name='recipients')
    email = models.EmailField(validators=[EmailValidator()])
    name = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    sent_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(blank=True)
    
    class Meta:
        ordering = ['id']
        unique_together = ['campaign', 'email']
    
    def __str__(self):
        return f"{self.email} - {self.status}"

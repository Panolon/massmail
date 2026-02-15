from django.db import models
from django.core.validators import EmailValidator
from django.contrib.auth.models import User
import uuid
from .encryption import encrypt_password, decrypt_password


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
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='email_campaigns')
    
    # Gmail credentials
    gmail_address = models.EmailField(validators=[EmailValidator()])
    # Increased length to accommodate encrypted data
    gmail_app_password = models.CharField(max_length=500, help_text="Gmail App Password (encrypted)")
    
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
    
    # Flag to track if password needs encryption (for save override)
    _password_needs_encryption = False
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.status}"
    
    def set_gmail_password(self, plaintext_password):
        """
        Set the Gmail password (will be encrypted on save)
        
        Args:
            plaintext_password (str): The plaintext Gmail App Password
        """
        self._plaintext_password = plaintext_password
        self._password_needs_encryption = True
    
    def get_gmail_password(self):
        """
        Get the decrypted Gmail password
        
        Returns:
            str: The decrypted Gmail App Password
        """
        if hasattr(self, '_plaintext_password'):
            return self._plaintext_password
        
        if self.gmail_app_password:
            try:
                return decrypt_password(self.gmail_app_password)
            except Exception as e:
                # If decryption fails, might be unencrypted (legacy data)
                # or corrupted data
                return self.gmail_app_password
        return ''
    
    def save(self, *args, **kwargs):
        """Override save to encrypt password before storing"""
        # Encrypt password if it needs encryption
        if self._password_needs_encryption and hasattr(self, '_plaintext_password'):
            self.gmail_app_password = encrypt_password(self._plaintext_password)
            self._password_needs_encryption = False
        
        super().save(*args, **kwargs)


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

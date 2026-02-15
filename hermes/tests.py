from django.test import TestCase
from .encryption import encrypt_password, decrypt_password
from .models import EmailCampaign


class EncryptionTestCase(TestCase):
    """Test password encryption and decryption"""
    
    def test_encrypt_decrypt_password(self):
        """Test that encryption and decryption work correctly"""
        original = "test_password_123"
        encrypted = encrypt_password(original)
        decrypted = decrypt_password(encrypted)
        
        # Encrypted should be different from original
        self.assertNotEqual(original, encrypted)
        
        # Decrypted should match original
        self.assertEqual(original, decrypted)
    
    def test_empty_password(self):
        """Test handling of empty password"""
        encrypted = encrypt_password("")
        self.assertEqual(encrypted, "")
        
        decrypted = decrypt_password("")
        self.assertEqual(decrypted, "")
    
    def test_model_password_encryption(self):
        """Test that model encrypts passwords correctly"""
        campaign = EmailCampaign(
            name="Test Campaign",
            gmail_address="test@gmail.com",
            subject="Test",
            body="Test body"
        )
        
        plaintext_password = "my_app_password_123"
        campaign.set_gmail_password(plaintext_password)
        campaign.save()
        
        # Reload from database
        saved_campaign = EmailCampaign.objects.get(pk=campaign.pk)
        
        # Retrieved password should match original
        self.assertEqual(saved_campaign.get_gmail_password(), plaintext_password)
        
        # Stored password should be encrypted (different)
        self.assertNotEqual(saved_campaign.gmail_app_password, plaintext_password)

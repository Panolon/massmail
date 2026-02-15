"""
Migration script to encrypt existing Gmail passwords

This script should be run AFTER the migration that increases the 
gmail_app_password field length but BEFORE deploying new code.

Usage:
    python manage.py shell < hermes/migrate_encrypt_passwords.py
"""
from hermes.models import EmailCampaign
from hermes.encryption import encrypt_password

def migrate_passwords():
    """Encrypt all existing plaintext passwords"""
    campaigns = EmailCampaign.objects.all()
    count = 0
    
    for campaign in campaigns:
        # Try to decrypt - if it fails, it's plaintext
        try:
            campaign.get_gmail_password()
            print(f"Campaign {campaign.name} already encrypted")
        except:
            # Password is plaintext, encrypt it
            plaintext = campaign.gmail_app_password
            campaign.set_gmail_password(plaintext)
            campaign.save()
            count += 1
            print(f"Encrypted password for campaign: {campaign.name}")
    
    print(f"\nMigration complete! Encrypted {count} passwords.")

if __name__ == '__main__':
    migrate_passwords()

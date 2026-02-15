import time
import threading
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from .models import EmailCampaign, Recipient
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


# Track active sending threads to limit concurrent users
active_threads = []
MAX_CONCURRENT = 10  # Default value


def send_campaign_emails(campaign_id):
    """
    Send emails for a campaign in a background thread
    Implements rate limiting with delays between emails
    """
    # Check if we've reached the concurrent user limit
    global active_threads
    active_threads = [t for t in active_threads if t.is_alive()]  # Clean up finished threads
    
    max_concurrent = getattr(settings, 'MAX_CONCURRENT_USERS', MAX_CONCURRENT)
    
    if len(active_threads) >= max_concurrent:
        # Update campaign status to failed
        campaign = EmailCampaign.objects.get(pk=campaign_id)
        campaign.status = 'failed'
        campaign.save()
        return
    
    # Start sending in a new thread
    thread = threading.Thread(target=_send_emails_worker, args=(campaign_id,))
    thread.daemon = True
    active_threads.append(thread)
    thread.start()


def _send_emails_worker(campaign_id):
    """Worker function that actually sends the emails"""
    try:
        campaign = EmailCampaign.objects.get(pk=campaign_id)
        campaign.started_at = timezone.now()
        campaign.save()
        
        recipients = campaign.recipients.filter(status='pending')
        
        # Set up SMTP connection
        smtp_server = smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT)
        smtp_server.starttls()
        
        try:
            # Decrypt the password before using it
            decrypted_password = campaign.get_gmail_password()
            smtp_server.login(campaign.gmail_address, decrypted_password)
        except Exception as e:
            campaign.status = 'failed'
            campaign.save()
            return
        
        # Get email send delay from settings
        delay = getattr(settings, 'EMAIL_SEND_DELAY', 5)
        
        # Send emails one by one with delay
        for recipient in recipients:
            try:
                # Create email message
                msg = MIMEMultipart()
                msg['From'] = campaign.gmail_address
                msg['To'] = recipient.email
                msg['Subject'] = campaign.subject
                
                # Personalize body if name is available
                body = campaign.body
                if recipient.name:
                    body = f"Dear {recipient.name},\n\n{body}"
                
                msg.attach(MIMEText(body, 'plain'))
                
                # Send email
                smtp_server.send_message(msg)
                
                # Update recipient status
                recipient.status = 'sent'
                recipient.sent_at = timezone.now()
                recipient.save()
                
                # Update campaign statistics
                campaign.emails_sent += 1
                campaign.save()
                
            except Exception as e:
                # Update recipient as failed
                recipient.status = 'failed'
                recipient.error_message = str(e)
                recipient.save()
                
                # Update campaign statistics
                campaign.emails_failed += 1
                campaign.save()
            
            # Wait before sending next email (rate limiting)
            time.sleep(delay)
        
        # Close SMTP connection
        smtp_server.quit()
        
        # Update campaign status
        campaign.status = 'completed'
        campaign.completed_at = timezone.now()
        campaign.save()
        
    except Exception as e:
        # Handle any unexpected errors
        try:
            campaign = EmailCampaign.objects.get(pk=campaign_id)
            campaign.status = 'failed'
            campaign.save()
        except:
            pass

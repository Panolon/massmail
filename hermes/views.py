from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import EmailCampaign, Recipient
from .forms import EmailCampaignForm, RecipientForm
from .tasks import send_campaign_emails
import csv
import io
from django.db import transaction


def home(request):
    """Home page with list of campaigns"""
    campaigns = EmailCampaign.objects.all()
    return render(request, 'hermes/home.html', {'campaigns': campaigns})


def create_campaign(request):
    """Create a new email campaign"""
    if request.method == 'POST':
        form = EmailCampaignForm(request.POST, request.FILES)
        if form.is_valid():
            campaign = form.save()
            
            # Process CSV file if provided
            csv_file = form.cleaned_data.get('csv_file')
            if csv_file:
                decoded_file = csv_file.read().decode('utf-8')
                reader = csv.DictReader(io.StringIO(decoded_file))
                
                recipients_created = 0
                for row in reader:
                    email = row.get('email', '').strip()
                    name = row.get('name', '').strip()
                    
                    if email:
                        Recipient.objects.get_or_create(
                            campaign=campaign,
                            email=email,
                            defaults={'name': name}
                        )
                        recipients_created += 1
                
                campaign.total_recipients = recipients_created
                campaign.save()
                
                messages.success(request, f'Campaign created with {recipients_created} recipients!')
            else:
                messages.success(request, 'Campaign created! Now add recipients.')
            
            return redirect('campaign_detail', pk=campaign.pk)
    else:
        form = EmailCampaignForm()
    
    return render(request, 'hermes/create_campaign.html', {'form': form})


def campaign_detail(request, pk):
    """View and manage a specific campaign"""
    campaign = get_object_or_404(EmailCampaign, pk=pk)
    recipients = campaign.recipients.all()
    
    # Handle manual recipient addition
    if request.method == 'POST':
        form = RecipientForm(request.POST)
        if form.is_valid():
            recipient = form.save(commit=False)
            recipient.campaign = campaign
            try:
                recipient.save()
                campaign.total_recipients = campaign.recipients.count()
                campaign.save()
                messages.success(request, f'Recipient {recipient.email} added!')
                return redirect('campaign_detail', pk=pk)
            except:
                messages.error(request, 'This recipient already exists in the campaign.')
    else:
        form = RecipientForm()
    
    context = {
        'campaign': campaign,
        'recipients': recipients,
        'form': form,
    }
    return render(request, 'hermes/campaign_detail.html', context)


@require_http_methods(["POST"])
def delete_recipient(request, pk, recipient_id):
    """Delete a recipient from a campaign"""
    campaign = get_object_or_404(EmailCampaign, pk=pk)
    recipient = get_object_or_404(Recipient, pk=recipient_id, campaign=campaign)
    
    recipient.delete()
    campaign.total_recipients = campaign.recipients.count()
    campaign.save()
    
    messages.success(request, 'Recipient deleted!')
    return redirect('campaign_detail', pk=pk)


@require_http_methods(["POST"])
def start_campaign(request, pk):
    """Start sending emails for a campaign"""
    campaign = get_object_or_404(EmailCampaign, pk=pk)
    
    if campaign.status != 'draft':
        messages.error(request, 'Campaign is already running or completed!')
        return redirect('campaign_detail', pk=pk)
    
    if campaign.recipients.count() == 0:
        messages.error(request, 'Please add at least one recipient before starting the campaign!')
        return redirect('campaign_detail', pk=pk)
    
    # Update campaign status
    campaign.status = 'sending'
    campaign.save()
    
    # Start sending emails (this will run asynchronously)
    send_campaign_emails(campaign.id)
    
    messages.success(request, 'Campaign started! Emails are being sent.')
    return redirect('campaign_detail', pk=pk)


@require_http_methods(["GET"])
def campaign_status(request, pk):
    """Get campaign status via AJAX"""
    campaign = get_object_or_404(EmailCampaign, pk=pk)
    
    return JsonResponse({
        'status': campaign.status,
        'total_recipients': campaign.total_recipients,
        'emails_sent': campaign.emails_sent,
        'emails_failed': campaign.emails_failed,
    })


@require_http_methods(["POST"])
def delete_campaign(request, pk):
    """Delete a campaign"""
    campaign = get_object_or_404(EmailCampaign, pk=pk)
    campaign.delete()
    messages.success(request, 'Campaign deleted!')
    return redirect('home')

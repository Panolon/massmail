from django import forms
from .models import EmailCampaign, Recipient
import csv
import io


class EmailCampaignForm(forms.ModelForm):
    """Form for creating email campaigns"""
    csv_file = forms.FileField(
        required=False, 
        help_text="Upload a CSV file with 'email' and optional 'name' columns"
    )
    
    class Meta:
        model = EmailCampaign
        fields = ['name', 'gmail_address', 'gmail_app_password', 'subject', 'body']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Newsletter January 2026'
            }),
            'gmail_address': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your-email@gmail.com'
            }),
            'gmail_app_password': forms.PasswordInput(attrs={
                'class': 'form-control',
                'placeholder': 'Gmail App Password (16 characters)'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email subject line'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Email content...'
            }),
        }
    
    def clean_csv_file(self):
        csv_file = self.cleaned_data.get('csv_file')
        if csv_file:
            # Validate CSV file
            try:
                decoded_file = csv_file.read().decode('utf-8')
                csv_file.seek(0)  # Reset file pointer
                reader = csv.DictReader(io.StringIO(decoded_file))
                
                if 'email' not in reader.fieldnames:
                    raise forms.ValidationError("CSV file must contain an 'email' column")
                
                # Validate at least one row exists
                rows = list(reader)
                if not rows:
                    raise forms.ValidationError("CSV file is empty")
                    
            except csv.Error:
                raise forms.ValidationError("Invalid CSV file format")
            except UnicodeDecodeError:
                raise forms.ValidationError("File must be UTF-8 encoded")
        
        return csv_file


class RecipientForm(forms.ModelForm):
    """Form for manually adding recipients"""
    class Meta:
        model = Recipient
        fields = ['email', 'name']
        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'recipient@example.com'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Recipient Name (optional)'
            }),
        }

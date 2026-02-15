# Generated migration for encrypted password field

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('hermes', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='emailcampaign',
            name='gmail_app_password',
            field=models.CharField(help_text='Gmail App Password (encrypted)', max_length=500),
        ),
    ]

# Generated migration for user authentication

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('hermes', '0002_encrypt_password_field'),
    ]

    operations = [
        migrations.AddField(
            model_name='emailcampaign',
            name='user',
            field=models.ForeignKey(default=1, on_delete=django.db.models.deletion.CASCADE, related_name='email_campaigns', to=settings.AUTH_USER_MODEL),
            preserve_default=False,
        ),
    ]

# 🔐 Environment-Based Configuration

## Overview
Hermes now uses **environment variables** for sensitive configuration, following Django security best practices.

## What Changed

### Security Improvements
- ✅ SECRET_KEY now read from environment variable
- ✅ DEBUG mode configurable via environment
- ✅ ALLOWED_HOSTS configurable via environment
- ✅ No sensitive data hardcoded in settings.py
- ✅ Production-ready configuration system

## Setup Instructions

### For Development

1. **Install python-decouple** (if not already installed):
```bash
pip install -r requirements.txt
```

2. **Create .env file** from template:
```bash
cp .env.example .env
```

3. **Edit .env file** (optional for development):
```env
SECRET_KEY=your-development-secret-key
DEBUG=True
ALLOWED_HOSTS=*
```

4. **Run the application**:
```bash
python manage.py runserver
```

**Note**: If no `.env` file exists, the app will use secure defaults for development.

### For Production

1. **Generate a secure SECRET_KEY**:
```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

2. **Create .env file with production settings**:
```env
SECRET_KEY=<paste-your-generated-key-here>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

3. **Set file permissions** (Linux/Mac):
```bash
chmod 600 .env
```

4. **Never commit .env to git** (already in .gitignore ✅)

## Environment Variables

### Required Variables

| Variable | Description | Default | Example |
|----------|-------------|---------|---------|
| `SECRET_KEY` | Django secret key for cryptographic signing | Development key | See generation command above |
| `DEBUG` | Enable/disable debug mode | `True` | `False` (production) |
| `ALLOWED_HOSTS` | Comma-separated list of allowed hosts | `*` | `example.com,www.example.com` |

### Optional Variables

| Variable | Description | Default | Example |
|----------|-------------|---------|---------|
| `DATABASE_URL` | Database connection string | SQLite | `postgresql://user:pass@localhost/db` |
| `EMAIL_HOST` | SMTP server for emails | `smtp.gmail.com` | `smtp.sendgrid.net` |
| `EMAIL_PORT` | SMTP port | `587` | `465` |
| `MAX_CONCURRENT_USERS` | Max simultaneous campaigns | `10` | `20` |
| `EMAIL_SEND_DELAY` | Seconds between emails | `5` | `3` |

## Configuration Examples

### Development (.env)
```env
SECRET_KEY=dev-secret-key-not-for-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Staging (.env)
```env
SECRET_KEY=staging-unique-secret-key-change-me
DEBUG=True
ALLOWED_HOSTS=staging.yourdomain.com
```

### Production (.env)
```env
SECRET_KEY=production-super-secret-key-very-long-and-random
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

## How It Works

### Python-Decouple Integration

The app uses `python-decouple` to read environment variables:

```python
from decouple import config, Csv

# String variable with default
SECRET_KEY = config('SECRET_KEY', default='dev-key')

# Boolean variable
DEBUG = config('DEBUG', default=True, cast=bool)

# CSV list variable
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='*', cast=Csv())
```

### Loading Priority

1. **Environment variables** (highest priority)
2. **.env file** in project root
3. **Default values** in settings.py (development fallback)

### Example Loading

```bash
# Set via environment variable (highest priority)
export SECRET_KEY="my-secret-key"

# Or via .env file
echo "SECRET_KEY=my-secret-key" >> .env

# Or use default in settings.py (development only)
```

## Security Best Practices

### ✅ DO:
- Generate unique SECRET_KEY for each environment
- Set DEBUG=False in production
- Restrict ALLOWED_HOSTS in production
- Keep .env file permissions to 600 (owner read/write only)
- Use different SECRET_KEY for dev/staging/prod
- Back up your production .env separately from code
- Use strong, random SECRET_KEYs (50+ characters)

### ❌ DON'T:
- Commit .env to version control (✅ already in .gitignore)
- Share SECRET_KEY between environments
- Use simple or short SECRET_KEYs
- Keep DEBUG=True in production
- Use ALLOWED_HOSTS=* in production
- Store .env in publicly accessible directories

## Deployment Platforms

### Heroku
```bash
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set DEBUG=False
heroku config:set ALLOWED_HOSTS=yourapp.herokuapp.com
```

### Docker
```bash
docker run -e SECRET_KEY="your-secret-key" \
           -e DEBUG=False \
           -e ALLOWED_HOSTS=yourdomain.com \
           hermes-app
```

### Docker Compose (docker-compose.yml)
```yaml
services:
  web:
    env_file:
      - .env
    environment:
      - SECRET_KEY=${SECRET_KEY}
      - DEBUG=${DEBUG}
```

### Railway/Render/DigitalOcean
Add environment variables through their web dashboard or CLI.

### Traditional Server
```bash
# Add to ~/.bashrc or /etc/environment
export SECRET_KEY="your-secret-key"
export DEBUG=False
export ALLOWED_HOSTS=yourdomain.com
```

## Troubleshooting

### "SECRET_KEY not found"
**Solution**: Create `.env` file or set environment variable
```bash
cp .env.example .env
# Edit .env with your values
```

### "Invalid value for DEBUG"
**Solution**: Use True/False (case-insensitive) or 1/0
```env
DEBUG=False  # Correct
DEBUG=false  # Also works
DEBUG=0      # Also works
```

### ".env file not being read"
**Solution**: Ensure .env is in project root (same directory as manage.py)
```bash
ls -la .env
# Should be at /path/to/massmail/.env
```

### "ALLOWED_HOSTS validation failed"
**Solution**: Use comma-separated values, no spaces
```env
ALLOWED_HOSTS=domain1.com,domain2.com  # Correct
ALLOWED_HOSTS=domain1.com, domain2.com # Wrong (has space)
```

## Migration from Hardcoded Settings

If you're upgrading from hardcoded settings:

1. **Install python-decouple**:
```bash
pip install python-decouple
```

2. **Create .env file**:
```bash
cp .env.example .env
```

3. **Copy your old SECRET_KEY to .env**:
```env
SECRET_KEY=your-old-secret-key-from-settings-py
```

4. **Test the application**:
```bash
python manage.py check
python manage.py runserver
```

5. **Verify encryption still works** (since encryption key is derived from SECRET_KEY):
```bash
python manage.py shell
>>> from hermes.models import EmailCampaign
>>> campaign = EmailCampaign.objects.first()
>>> campaign.get_gmail_password()  # Should work without errors
```

## Important Notes

### ⚠️ SECRET_KEY Changes

**WARNING**: If you change SECRET_KEY, encrypted Gmail passwords will become unreadable!

**Safe SECRET_KEY Change Process**:
1. Back up database
2. Export all campaigns with decrypted passwords
3. Change SECRET_KEY
4. Re-encrypt all passwords with new key
5. Test thoroughly

**Or**: Keep the same SECRET_KEY and only change other settings.

### Encryption Key Dependency

Since Gmail passwords are encrypted using SECRET_KEY:
- **Same SECRET_KEY** = Passwords remain accessible
- **Different SECRET_KEY** = Passwords become unreadable
- **Solution**: Keep SECRET_KEY consistent or re-encrypt data

## Testing Environment Variables

### Test Loading
```python
# test_env.py
from decouple import config

print(f"SECRET_KEY length: {len(config('SECRET_KEY'))}")
print(f"DEBUG: {config('DEBUG', cast=bool)}")
print(f"ALLOWED_HOSTS: {config('ALLOWED_HOSTS', cast=Csv())}")
```

```bash
python test_env.py
```

### Test Django Settings
```bash
python manage.py shell
>>> from django.conf import settings
>>> len(settings.SECRET_KEY) > 40  # Should be True
>>> settings.DEBUG  # Should match your .env
>>> settings.ALLOWED_HOSTS  # Should be a list
```

## Production Checklist

Before deploying to production:

- [ ] Generate new SECRET_KEY for production
- [ ] Set DEBUG=False
- [ ] Configure specific ALLOWED_HOSTS
- [ ] Set appropriate file permissions (chmod 600 .env)
- [ ] Test all functionality works with new settings
- [ ] Verify encrypted passwords still decrypt
- [ ] Set up monitoring and logging
- [ ] Configure HTTPS/SSL
- [ ] Review all security settings
- [ ] Back up .env file separately

## Additional Resources

- [Python-Decouple Documentation](https://github.com/henriquebastos/python-decouple)
- [Django Security Settings](https://docs.djangoproject.com/en/stable/topics/security/)
- [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)

---

**Status**: ✅ Environment-based configuration fully implemented!

**Security Level**: 🟢 **High** - No sensitive data in source code

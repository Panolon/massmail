# 🔐 Environment Configuration - Quick Reference

## Quick Setup

### Development
```bash
# No .env file needed! Defaults work for development
python manage.py runserver
```

### Production
```bash
# 1. Generate SECRET_KEY
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'

# 2. Create .env file
cp .env.example .env

# 3. Edit .env with production values
SECRET_KEY=<your-generated-key>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com

# 4. Secure the file
chmod 600 .env

# 5. Deploy!
```

## Environment Variables

| Variable | Dev Default | Production Example |
|----------|-------------|-------------------|
| `SECRET_KEY` | Auto-generated | `uk7n...` (50+ chars) |
| `DEBUG` | `True` | `False` |
| `ALLOWED_HOSTS` | `*` | `example.com,www.example.com` |
| `MAX_CONCURRENT_USERS` | `10` | `20` |
| `EMAIL_SEND_DELAY` | `5` | `3` |

## Common Tasks

### Generate New SECRET_KEY
```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

### Test Configuration
```bash
python manage.py check --deploy
```

### View Current Settings
```bash
python manage.py shell
>>> from django.conf import settings
>>> len(settings.SECRET_KEY)
>>> settings.DEBUG
>>> settings.ALLOWED_HOSTS
```

## Files Structure

```
massmail/
├── .env                    # Your config (NEVER commit!)
├── .env.example           # Template (commit this)
├── .gitignore             # Includes .env
└── hermes_project/
    └── settings.py        # Reads from .env
```

## Security Checklist

- [ ] SECRET_KEY is 50+ characters
- [ ] DEBUG=False in production
- [ ] ALLOWED_HOSTS configured
- [ ] .env file has chmod 600
- [ ] .env is NOT in git
- [ ] Unique SECRET_KEY per environment

## Troubleshooting

**"SECRET_KEY not found"**
```bash
cp .env.example .env
# App will use defaults if no .env exists
```

**"Import Error: No module named decouple"**
```bash
pip install -r requirements.txt
```

**"ALLOWED_HOSTS validation failed"**
```env
# Correct: no spaces
ALLOWED_HOSTS=domain1.com,domain2.com

# Wrong: has space
ALLOWED_HOSTS=domain1.com, domain2.com
```

## See Also

- [ENVIRONMENT_CONFIG.md](ENVIRONMENT_CONFIG.md) - Full documentation
- [README.md](README.md) - General setup
- [.env.example](.env.example) - Configuration template

---

**Quick Start**: Just run `python manage.py runserver` for dev!  
**Production**: Copy `.env.example` to `.env` and configure.

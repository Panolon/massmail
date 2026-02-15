#!/bin/bash
# Production Deployment Setup Script for Hermes

echo "🚀 Hermes Production Setup"
echo "=========================="
echo ""

# Check if .env exists
if [ -f .env ]; then
    echo "⚠️  .env file already exists!"
    read -p "Do you want to overwrite it? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Exiting without changes."
        exit 0
    fi
fi

# Generate SECRET_KEY
echo "🔑 Generating SECRET_KEY..."
SECRET_KEY=$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')

# Get domain name
read -p "Enter your domain name (e.g., example.com): " DOMAIN

# Create .env file
cat > .env << EOF
# Hermes Production Configuration
# Generated on $(date)

# SECURITY WARNING: Keep this file secure and never commit to version control!
SECRET_KEY=$SECRET_KEY

# Production settings
DEBUG=False
ALLOWED_HOSTS=$DOMAIN,www.$DOMAIN

# Rate limiting (adjust as needed)
MAX_CONCURRENT_USERS=10
EMAIL_SEND_DELAY=5

# Database (uncomment and configure if using PostgreSQL)
# DATABASE_URL=postgresql://user:password@localhost/hermes_db

# Email settings (optional)
# EMAIL_HOST=smtp.gmail.com
# EMAIL_PORT=587
# EMAIL_USE_TLS=True
EOF

# Set file permissions
chmod 600 .env

echo ""
echo "✅ Production .env file created!"
echo ""
echo "📋 Next steps:"
echo "1. Review and edit .env if needed"
echo "2. Run: python manage.py collectstatic"
echo "3. Run: python manage.py migrate"
echo "4. Run: python manage.py createsuperuser"
echo "5. Configure your web server (nginx/apache)"
echo "6. Set up SSL/HTTPS (use certbot)"
echo "7. Configure firewall"
echo ""
echo "⚠️  IMPORTANT:"
echo "- Back up your .env file separately"
echo "- Never commit .env to version control"
echo "- Keep your SECRET_KEY safe"
echo ""
echo "📖 See ENVIRONMENT_CONFIG.md for detailed setup guide"

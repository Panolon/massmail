# 📧 Hermes - Mass Gmail Application

![Hermes Logo](https://img.shields.io/badge/Hermes-Mail-black?style=for-the-badge&logo=gmail)

**Hermes** is a free and open-source mass email application built with Django. Named after the Greek messenger god, it allows you to send bulk emails through Gmail with ease and efficiency.

## ✨ Features

- 🎨 **Clean Black & White Interface** - Modern, minimalist design inspired by Hermes, the messenger god
- 📬 **Mass Email Sending** - Send personalized emails to multiple recipients
- 📊 **Campaign Management** - Create, track, and manage email campaigns
- 📁 **CSV Import** - Easily import recipients from CSV files
- ✋ **Manual Addition** - Add recipients individually when needed
- ⚡ **Rate Limiting** - 5-second delay between emails to avoid spam filters
- 👥 **Concurrent Users** - Support for up to 10 simultaneous campaigns
- 📈 **Real-time Progress** - Live tracking of email sending status
- 🔒 **Secure** - Uses Gmail App Passwords for authentication

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Gmail account with App Password enabled

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Panolon/massmail.git
   cd massmail
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (optional, for admin access)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open your browser and go to: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## 📖 Usage Guide

### Setting Up Gmail App Password

1. Go to your [Google Account Settings](https://myaccount.google.com/)
2. Navigate to **Security** → **2-Step Verification** (enable if not already)
3. Scroll down to **App passwords**
4. Select **Mail** and **Other (Custom name)**
5. Name it "Hermes" and generate
6. Copy the 16-character password (you'll need this in Hermes)

### Creating Your First Campaign

1. **Click "Create New Campaign"**
2. **Fill in the form:**
   - **Campaign Name**: Give your campaign a memorable name
   - **Gmail Address**: Your Gmail email address
   - **Gmail App Password**: The 16-character password from above
   - **Subject**: Email subject line
   - **Message Body**: Your email content
   - **CSV File** (optional): Upload a CSV with recipients

3. **Add Recipients:**
   - Upload a CSV file with columns: `email`, `name` (optional)
   - Or add recipients manually one by one

4. **Start Campaign:**
   - Review your campaign details
   - Click "Start Campaign" to begin sending
   - Watch real-time progress updates

### CSV File Format

Create a CSV file with the following format:

```csv
email,name
john@example.com,John Doe
jane@example.com,Jane Smith
bob@example.com,Bob Johnson
```

If you include a `name` column, emails will start with "Dear [Name],"

## ⚙️ Configuration

Edit `hermes_project/settings.py` to customize:

```python
# Maximum number of concurrent campaigns
MAX_CONCURRENT_USERS = 10

# Delay between emails (in seconds)
EMAIL_SEND_DELAY = 5

# Email settings
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
```

## 🎨 Design Philosophy

The interface is inspired by:
- **Hermes**, the Greek god of messages and speed
- **Minimalism** - Black and white color scheme
- **Simplicity** - Easy to use, even for non-technical users
- **Open Source** - Free for everyone to use and modify

## 📋 Project Structure

```
massmail/
├── hermes/                 # Main Django app
│   ├── models.py          # EmailCampaign and Recipient models
│   ├── views.py           # View functions
│   ├── forms.py           # Form definitions
│   ├── tasks.py           # Email sending logic
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin interface
│   └── templatetags/      # Custom template filters
├── hermes_project/        # Django project settings
│   ├── settings.py        # Configuration
│   └── urls.py            # Root URL config
├── templates/             # HTML templates
│   ├── base.html
│   └── hermes/
├── static/                # CSS, JS, images
│   └── css/
│       └── style.css
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## 🔐 Security Notes

- **Never commit your Gmail App Password** to version control
- Use environment variables for sensitive data in production
- The App Password is stored in the database - secure your database!
- Consider using Django's encryption for storing passwords
- This is designed for personal/small-scale use

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

- This tool is for legitimate mass emailing purposes only
- Respect email privacy and anti-spam laws (CAN-SPAM, GDPR, etc.)
- Always get consent before sending bulk emails
- Use responsibly and ethically

## 🙏 Acknowledgments

- Built with [Django](https://www.djangoproject.com/)
- Icons from [Bootstrap Icons](https://icons.getbootstrap.com/)
- Inspired by the messenger god Hermes ⚡

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check existing documentation
- Review the code comments

---

**Made with ❤️ and Django** | Delivering messages swiftly, like the messenger god himself!
 

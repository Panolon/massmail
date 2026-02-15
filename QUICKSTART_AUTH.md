# 🚀 Quick Start Guide - Authentication Setup

## Required Steps

### 0. Install Dependencies (if not already done)
```bash
pip install -r requirements.txt
```

### 1. (Optional) Configure Environment
```bash
# Copy example .env file
cp .env.example .env

# Edit if you want custom settings (optional for development)
# For development, defaults work fine without .env file
```

### 2. Create Database Migrations
```bash
python manage.py makemigrations
```

### 3. Apply Migrations
```bash
python manage.py migrate
```

### 4. Create Admin User (Optional but Recommended)
```bash
python manage.py createsuperuser
# Follow prompts to create admin account
```

### 5. Start the Server
```bash
python manage.py runserver
```

### 6. Register Your First User
Visit: http://127.0.0.1:8000/register/

- Choose a username
- Create a strong password
- Click "Create Account"
- You'll be automatically logged in!

## Usage

### Login
- URL: http://127.0.0.1:8000/login/
- Enter username and password
- Redirects to home page

### Create Campaigns
- Only accessible when logged in
- Your campaigns are private (other users can't see them)
- Follow the usual campaign creation flow

### Logout
- Click "Logout" button in navigation bar
- Session terminated securely

## What Changed?

### User Experience
- **Login required** for all campaign features
- Each user sees only their own campaigns
- Beautiful login/register pages with Hermes branding
- Navigation shows username when logged in

### Security Improvements
- ✅ Protected routes (login required)
- ✅ Campaign ownership enforcement
- ✅ User isolation (can't access others' data)
- ✅ Session-based authentication
- ✅ Password hashing (PBKDF2)
- ✅ Encrypted Gmail passwords (from previous update)

## Testing

### Create Test Users
```bash
# User 1
username: alice
password: alicepass123

# User 2  
username: bob
password: bobpass123
```

### Verify Isolation
1. Login as Alice
2. Create a campaign
3. Logout
4. Login as Bob
5. Verify Bob cannot see Alice's campaign ✅

## Admin Panel

Access: http://127.0.0.1:8000/admin/

Admin users can:
- View all users
- View all campaigns (with owner info)
- Manage user accounts
- Monitor system activity

## Troubleshooting

### "CSRF verification failed"
- Clear cookies and try again
- Ensure cookies are enabled

### Can't create migrations
```bash
# Delete existing migrations (except __init__.py)
rm hermes/migrations/0002_*.py
rm hermes/migrations/0003_*.py

# Recreate
python manage.py makemigrations
python manage.py migrate
```

### "User matching query does not exist"
```bash
# Create a user first
python manage.py createsuperuser

# Or register via web interface
```

## Next Steps

Your Hermes app now has:
1. ✅ User authentication
2. ✅ Password encryption
3. ✅ Campaign ownership
4. ✅ Multi-user support
5. ✅ Environment-based configuration

Ready for deployment! 🚀

For production deployment, see production security checklist in main README.

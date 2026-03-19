# COMPLETE SETUP GUIDE - Interactive Story Builder

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [Database Setup](#database-setup)
4. [Running the Application](#running-the-application)
5. [Testing the Features](#testing-the-features)
6. [Common Issues](#common-issues)
7. [Production Deployment](#production-deployment)

---

## System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8, 3.9, 3.10, 3.11, or 3.12
- **RAM**: 2GB minimum (4GB recommended)
- **Disk Space**: 500MB for project + dependencies
- **Internet**: Required for downloading packages

### Browser Support
- ✅ Chrome/Chromium 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

---

## Installation Steps (Complete)

### Step 1: Check Python Installation

**Windows:**
```bash
python --version
pip --version
```

**macOS/Linux:**
```bash
python3 --version
pip3 --version
```

If Python is not installed, download from [python.org](https://www.python.org/downloads/)

---

### Step 2: Navigate to Project Directory

```bash
# Windows
cd C:\Users\YourUsername\OneDrive\Desktop\interactive\storybuilder

# macOS/Linux
cd ~/Desktop/interactive/storybuilder
```

---

### Step 3: Create Virtual Environment

**Why Virtual Environment?**
- Isolates project dependencies
- Prevents conflicts with system packages
- Makes project portable

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` at the start of your command line.

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt.

**Deactivate virtual environment (when done):**
```bash
deactivate
```

---

### Step 4: Upgrade pip

```bash
# Windows
python -m pip install --upgrade pip

# macOS/Linux
pip3 install --upgrade pip
```

---

### Step 5: Install Dependencies

```bash
# Windows
pip install -r requirements.txt

# macOS/Linux
pip3 install -r requirements.txt
```

**Expected Output:**
```
Successfully installed Django-4.2.0 Pillow-10.0.0 django-extensions-3.2.3 python-decouple-3.8
```

**Verify Installation:**
```bash
pip list
```

---

### Step 6: Database Setup

**Create Database Tables:**
```bash
# Windows
python manage.py makemigrations

# macOS/Linux
python3 manage.py makemigrations
```

**Expected Output:**
```
Migrations for 'stories':
  stories\migrations\0001_initial.py
    - Create model Story
    - Create model StoryPart
    - Create model Vote
    - Create model Comment
```

**Apply Migrations:**
```bash
# Windows
python manage.py migrate

# macOS/Linux
python3 manage.py migrate
```

**Expected Output:**
```
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying stories.0001_initial... OK
  ...
```

---

### Step 7: Create Admin Account

```bash
# Windows
python manage.py createsuperuser

# macOS/Linux
python3 manage.py createsuperuser
```

**Follow the prompts:**
```
Username: admin
Email address: admin@example.com
Password: (create secure password)
Password (again): (confirm password)
Superuser created successfully.
```

---

### Step 8: Collect Static Files

```bash
# Windows
python manage.py collectstatic --noinput

# macOS/Linux
python3 manage.py collectstatic --noinput
```

---

## Running the Application

### Start Development Server

**Windows:**
```bash
python manage.py runserver
```

**macOS/Linux:**
```bash
python3 manage.py runserver
```

**Expected Output:**
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
January 1, 2026 - 12:00:00
Django version 4.2.0
Running on http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Access the Application

Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

### Access Admin Panel

```
http://127.0.0.1:8000/admin/
```

Login with your superuser credentials (username: admin)

### Stop the Server

Press `CTRL + C` to stop the development server

---

## Testing the Features

### Test 1: User Registration

1. Navigate to **Home** page
2. Click **Register** button
3. Fill in the form:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `secure_password_123`
   - Confirm Password: `secure_password_123`
4. Click **Create Account**
5. You should be logged in and redirected to home

**Expected Result:**
- ✅ User appears in Django admin
- ✅ Account can be used to login

---

### Test 2: Create a Story

1. Login to your account (or stay logged in)
2. Click **📝 New Story** button in navbar
3. Fill the form:
   - **Title**: "The Lost Kingdom"
   - **Category**: Fantasy
   - **Story Beginning**: Write 200+ words about an adventure
4. Click **🚀 Launch Story**

**Expected Result:**
- ✅ Story page loads
- ✅ Story appears on home page
- ✅ View count shows 1

---

### Test 3: Continue a Story

1. On story detail page, click **➕ Continue Story** button
2. A form shows the previous part for reference
3. Write your continuation (200+ words)
4. Click **Share Story** button

**Expected Result:**
- ✅ New branch appears in "Story Branches" section
- ✅ Branch shows your username and word count
- ✅ Can click to expand and continue that branch

---

### Test 4: Vote on Continuations

1. On story detail page, scroll to "Story Branches" section
2. Click **👍** button on any continuation
3. Heart icon appears and count increases
4. Click again to remove vote

**Expected Result:**
- ✅ Vote count updates
- ✅ Vote appears in database
- ✅ Story trending score updates

---

### Test 5: Browse Trending Stories

1. Click **Trending** link in navbar
2. View stories sorted by votes
3. Use filters:
   - Select a **Category**
   - Use **Search** box
   - Change **Sort By** option
4. Click on any story to view

**Expected Result:**
- ✅ Stories displayed with correct sort order
- ✅ Filters work as expected
- ✅ Story details load correctly

---

### Test 6: User Profile

1. Click username in navbar dropdown
2. Select **Profile**
3. View your stats and created stories

**Expected Result:**
- ✅ Shows correct story count
- ✅ Shows votes and comments received
- ✅ Lists all your stories

---

### Test 7: Dashboard

1. Click username in navbar dropdown
2. Select **Dashboard**
3. View personal statistics

**Expected Result:**
- ✅ Shows total views, continuations, votes
- ✅ Lists stories in table format
- ✅ Can navigate to stories from dashboard

---

## Common Issues & Solutions

### Issue 1: "Python is not recognized"

**Solution:**
- Install Python from [python.org](https://python.org)
- During installation, **CHECK** "Add Python to PATH"
- Restart command prompt/terminal
- Run `python --version` again

---

### Issue 2: "No module named django"

**Solution:**
```bash
# Make sure virtual environment is activated
# On Windows: venv\Scripts\activate
# On macOS/Linux: source venv/bin/activate

# Then install again
pip install -r requirements.txt
```

---

### Issue 3: "Port 8000 is already in use"

**Solution:**
```bash
# Run on different port
python manage.py runserver 8001

# Or find and close the process using port 8000
# Windows: netstat -ano | findstr :8000
# macOS/Linux: lsof -i :8000
```

---

### Issue 4: Database migration errors

**Solution:**
```bash
# Delete db.sqlite3 and start fresh
del db.sqlite3

# Recreate migrations
python manage.py migrate

# Create new superuser
python manage.py createsuperuser
```

---

### Issue 5: Static files not loading (CSS/JS)

**Solution:**
```bash
# Collect static files
python manage.py collectstatic --noinput

# Clear browser cache (Ctrl + Shift + Delete)
```

---

### Issue 6: Form submission not working

**Solution:**
- Check for JavaScript errors in browser console (F12)
- Verify CSRF token is present in form
- Check Django debug messages in terminal
- Ensure form method is POST

---

## Production Deployment

### Not Recommended for Production
SQLite is NOT suitable for production. For production, migrate to PostgreSQL:

```bash
pip install psycopg2-binary
```

Then update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'storybuilder',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Security Settings for Production

1. Set `DEBUG = False` in settings.py
2. Generate strong `SECRET_KEY`
3. Set `ALLOWED_HOSTS` with your domain
4. Use environment variables for sensitive data
5. Enable HTTPS/SSL
6. Set up regular backups

### Recommended Hosting Platforms
- Heroku (easy, beginner-friendly)
- DigitalOcean (affordable, flexible)
- AWS (enterprise-grade)
- PythonAnywhere (Python-specific)
- Railway (modern, easy)

---

## Troubleshooting Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] All dependencies installed (`pip list`)
- [ ] Database migrations applied (`python manage.py migrate`)
- [ ] Static files collected
- [ ] Superuser created
- [ ] Server runs without errors
- [ ] Browser shows home page
- [ ] Login works
- [ ] Can create story
- [ ] Voting works
- [ ] Trending displays
- [ ] Search works

---

## Quick Reference Commands

```bash
# Activate virtual environment
Windows: venv\Scripts\activate
macOS/Linux: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create database
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Access application
http://127.0.0.1:8000/

# Access admin
http://127.0.0.1:8000/admin/

# Shell (test code)
python manage.py shell

# Make migrations
python manage.py makemigrations

# See migration status
python manage.py showmigrations

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic

# Create dump of database
python manage.py dumpdata > data.json

# Load data from dump
python manage.py loaddata data.json
```

---

## Performance Tips

1. **Enable Debug=False** in production (improves speed)
2. **Use PostgreSQL** instead of SQLite
3. **Add caching** with Redis
4. **Enable gzip compression** in web server
5. **Use CDN** for static files
6. **Optimize images** before uploading
7. **Add database indexes** on frequently queried fields
8. **Use connection pooling** for database

---

## Success Checklist

✅ Python installed and working
✅ Virtual environment created and activated
✅ All packages installed
✅ Database migrated
✅ Admin user created
✅ Development server running
✅ Can access home page
✅ Can register as user
✅ Can create story
✅ Can continue story
✅ Can vote on stories
✅ Can search and filter
✅ Admin panel works
✅ Static files loading
✅ Features testing passed

**Congratulations!** Your Interactive Story Builder is ready! 🎉

For any questions, refer to the Django documentation or project README.md.

# ⚡ QUICK START GUIDE - 5 Minutes to Running

## For the Impatient 🏃

Copy & paste these commands to get your project running in 5 minutes.

---

## ✨ Step 1: Open PowerShell/Terminal

Press `Win + R`, type `powershell`, and hit Enter.

---

## 🚀 Step 2: Copy & Paste These Commands

### Navigate to Project (Copy the path for your system)

```powershell
cd "C:\Users\acer\OneDrive\Desktop\interactive\storybuilder"
```

---

### Create Virtual Environment

```powershell
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal.

---

### Install All Dependencies

```powershell
pip install -r requirements.txt
```

Wait for it to finish.

---

### Setup Database

```powershell
python manage.py makemigrations
python manage.py migrate
```

---

### Create Admin Account

```powershell
python manage.py createsuperuser
```

Enter:
- Username: `admin`
- Email: `admin@example.com`
- Password: `admin123` (any password)
- Confirm: `admin123`

---

### Run Development Server

```powershell
python manage.py runserver
```

You'll see:
```
Quit the server with CTRL-BREAK.
Starting development server at http://127.0.0.1:8000/
```

---

## 🌐 Step 3: Open Browser

**Copy and paste this URL into your browser address bar:**

```
http://127.0.0.1:8000/
```

---

## ✅ You're Done!

Your application is now running! 

**Home Page**: http://127.0.0.1:8000/
**Admin Panel**: http://127.0.0.1:8000/admin/

---

## 🎯 Try These Immediately

### 1. Register a New User
1. Click **Register** button
2. Create an account
3. Login

### 2. Create Your First Story
1. Click **📝 New Story** in navbar
2. Fill the form:
   - Title: "My First Adventure"
   - Category: Fantasy
   - Story Opening: (write 200+ words)
3. Click **🚀 Launch Story**

### 3. Continue a Story
1. On your story page, click **➕ Continue Story**
2. Write your continuation
3. Click **Share Continuation**

### 4. Vote on Stories
1. Scroll down to see branches
2. Click **👍** on any continuation
3. Watch the vote count increase

### 5. Explore Features
- **Home**: See trending stories
- **Trending**: Browse all stories sorted by popularity
- **Search**: Find specific stories
- **Dashboard**: View your personal statistics
- **Profile**: See your public profile

---

## 🛑 To Stop the Server

Press `CTRL + C` in the terminal.

---

## 🔄 To Restart the Server

```powershell
# Activate virtual environment again (if not already)
venv\Scripts\activate

# Run the server
python manage.py runserver
```

---

## 🆘 Common Issues (Quick Fixes)

### Problem: "Port 8000 already in use"

**Solution**:
```powershell
python manage.py runserver 8001
```

Then access: `http://127.0.0.1:8001/`

---

### Problem: "ModuleNotFoundError: No module named 'django'"

**Solution**:
```powershell
# Make sure you see (venv) in terminal
# If not: venv\Scripts\activate
# Then:
pip install -r requirements.txt
```

---

### Problem: "python is not recognized"

**Solution**: 
Download Python from [python.org](https://python.org) and reinstall with "Add Python to PATH" checked.

---

## 🎓 What to Explore First

### For Story Writers
1. Create a story in your favorite genre
2. Read other users' stories
3. Add continuations
4. Vote on best branches

### For Developers
1. Check `storybuilder/stories/models.py` - See 5 database models
2. Check `storybuilder/stories/views.py` - See 15 view functions
3. Check `storybuilder/stories/templates/base.html` - Master template
4. Check `storybuilder/stories/static/css/style.css` - Custom styling
5. Check `storybuilder/stories/static/js/main.js` - JavaScript functions

### For Learners
1. Read `PROJECT_OVERVIEW.md` - Understand the architecture
2. Read `ARCHITECTURE.md` - Deep dive into technical design
3. Read `SETUP_GUIDE.md` - Detailed installation steps
4. Examine database models and relationships
5. Trace one feature from database → view → template

---

## 📊 Project at a Glance

| Statistic | Value |
|-----------|-------|
| Total Files | 37 |
| Python Code | 900+ lines |
| HTML Templates | 14 |
| Database Models | 5 |
| Features | 14+ |
| CSS Custom | 600 lines |
| JavaScript | 400 lines |

---

## 🎯 Next Steps After Running

1. **Customize Colors** - Edit `stories/static/css/style.css`
2. **Add More Features** - Extend `stories/models.py` and `views.py`
3. **Deploy** - Read `SETUP_GUIDE.md` for production deployment
4. **Expand** - Add mobile app, API docs, real-time features

---

## 📚 Documentation

If you need more details:
- **Problems?** → Read `SETUP_GUIDE.md`
- **Confused?** → Read `PROJECT_OVERVIEW.md`
- **Learning?** → Read `ARCHITECTURE.md`
- **Features?** → Read `README.md`
- **Complete?** → Read `PROJECT_SUMMARY.md`

---

## 🎉 Have Fun!

Your collaborative storytelling platform is ready to use.

**Happy storytelling!** 📖✨

---

## 💡 Pro Tips

✨ **Hot Reload**: Django automatically reloads when you edit files
✨ **Database Shell**: `python manage.py shell` to query directly
✨ **Admin Power**: Create/edit content at http://127.0.0.1:8000/admin/
✨ **Debug Mode**: Errors show helpful details in development
✨ **Static Files**: CSS/JS changes require browser refresh (Ctrl+R)

---

## 📱 Test on Mobile

1. Find your computer's IP: `ipconfig` (look for IPv4 Address, e.g., 192.168.1.100)
2. On phone, open: `http://192.168.1.100:8000/`
3. App is fully responsive!

---

**Questions?** Refer to the documentation files in the project folder.

**Ready?** Start writing! 🚀

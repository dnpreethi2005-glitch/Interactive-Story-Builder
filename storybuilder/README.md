# Interactive Story Builder – Collaborative Fiction Platform

## 🎭 Project Description

**Interactive Story Builder** is a full-stack collaborative fiction platform where users can:
- Create original stories with engaging openings
- Continue others' stories, creating branching narratives
- Vote on best continuations to build the "canonical" path
- Engage with a community of writers and readers
- Track story evolution through multiple narrative paths

This project demonstrates modern web development with Django, Bootstrap, and JavaScript.

---

## 🚀 Features Implemented

1. **User Authentication** ✅
   - User registration with email validation
   - Secure login/logout
   - Session management
   - User profiles

2. **Story Management** ✅
   - Create new stories with title, category, and content
   - Read stories with branching structure visualization
   - Track view counts and participation

3. **Branching Narratives** ✅
   - Multiple users can continue from any story point
   - Creating story tree structures
   - Visual representation of branches

4. **Voting System** ✅
   - Like/dislike continuations
   - Vote counting and tracking
   - Trending algorithm based on recent votes

5. **Community Features** ✅
   - Comments on story parts
   - User profiles with statistics
   - Author profiles showing created stories

6. **Discovery** ✅
   - Trending stories (last 7 days)
   - Recent stories
   - Most-continued stories
   - Search and filtering

7. **Admin Dashboard** ✅
   - Django admin for content management
   - User and story moderation
   - Vote tracking

8. **Responsive Design** ✅
   - Mobile-friendly interface
   - Bootstrap 5 integration
   - Smooth animations and transitions

---

## 🛠️ Technologies Used

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with gradients and animations
- **JavaScript (ES6+)** - Interactivity and client-side logic
- **Bootstrap 5** - Responsive UI framework
- **Font Awesome** - Icon library

### Backend
- **Django 4.2** - Python web framework
- **Django ORM** - Database abstraction
- **Django Admin** - Content management

### Database
- **SQLite** - Lightweight, file-based SQL database

### Additional Libraries
- **Pillow** - Image processing
- **python-decouple** - Environment configuration

---

## 📊 Database Schema

### Models

```
User (Django Built-in)
├── id (PK)
├── username (unique)
├── email
├── password (hashed)
└── date_joined

Story
├── id (PK)
├── title (unique)
├── category (choice: fantasy, scifi, romance, mystery, thriller, horror, comedy, drama, adventure, other)
├── description (text)
├── created_by (FK → User)
├── created_date (auto_now_add)
├── updated_date (auto_now)
├── total_votes (int)
├── view_count (int)
└── is_active (bool)

StoryPart
├── id (PK)
├── story (FK → Story)
├── parent_part (FK → StoryPart, nullable - for branching)
├── content (text)
├── author (FK → User)
├── created_date (auto_now_add)
├── total_votes (int)
├── is_featured (bool - canonical branch)
└── word_count (int)

Vote
├── id (PK)
├── user (FK → User)
├── story_part (FK → StoryPart)
├── vote_type (choice: like, dislike)
├── created_date (auto_now_add)
└── Unique: (user, story_part)

Comment
├── id (PK)
├── story_part (FK → StoryPart)
├── user (FK → User)
├── content (text, max 2000)
├── created_date (auto_now_add)
└── updated_date (auto_now)
```

---

## 📁 Project Structure

```
storybuilder/
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── storybuilder/
│   ├── __init__.py
│   ├── settings.py          # Django configuration
│   ├── urls.py              # Main URL router
│   └── wsgi.py              # WSGI application
│
├── stories/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   │
│   ├── templates/
│   │   ├── base.html                # Base template
│   │   ├── home.html                # Home page
│   │   ├── login.html               # Login form
│   │   ├── register.html            # Registration form
│   │   ├── create_story.html        # Story creation
│   │   ├── story_detail.html        # Story viewer
│   │   ├── add_continuation.html    # Continue story
│   │   ├── trending.html            # Trending stories
│   │   ├── search.html              # Search page
│   │   ├── profile.html             # User profile
│   │   └── dashboard.html           # User dashboard
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css            # Custom styling
│   │   └── js/
│   │       └── main.js              # JavaScript logic
│   │
│   ├── __init__.py
│   ├── models.py                    # Database models
│   ├── views.py                     # View functions
│   ├── urls.py                      # App URL patterns
│   ├── forms.py                     # Django forms
│   ├── admin.py                     # Admin configuration
│   └── apps.py                      # App configuration
```

---

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

### Step 1: Clone or Setup Project

```bash
# Navigate to project directory
cd storybuilder
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Database Migration

```bash
# Create database tables
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Admin)

```bash
python manage.py createsuperuser

# Follow prompts:
# Username: admin
# Email: admin@example.com
# Password: (create secure password)
```

### Step 6: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 7: Run Development Server

```bash
python manage.py runserver

# Or specify port:
python manage.py runserver 0.0.0.0:8000
```

Access the application at: **http://127.0.0.1:8000/**

---

## 📖 How to Use

### For Users

1. **Register** - Create account with email and password
2. **Create Story** - Write an engaging story opening
3. **Browse** - Explore trending and recent stories
4. **Continue** - Add continuations to existing stories
5. **Vote** - Like your favorite story continuations
6. **Profile** - View your stats and created stories

### For Administrators

1. Access admin panel: `http://127.0.0.1:8000/admin/`
2. Login with superuser credentials
3. Manage:
   - Users
   - Stories
   - Story Parts
   - Votes
   - Comments

---

## 🎨 Frontend Pages

### 1. **Home Page**
- Featured stories (trending, recent, most-continued)
- Call-to-action buttons
- Quick navigation links

### 2. **Login/Register**
- User authentication
- Form validation
- Secure password handling

### 3. **Create Story**
- Story title input
- Category selection
- Rich text editor for content
- Writing tips sidebar

### 4. **Story Detail**
- Display story content
- Show all continuations (branches)
- Voting interface
- Continue story button
- User information sidebar

### 5. **Add Continuation**
- Previous part preview
- Text editor for continuation
- Word count display
- Writing guidelines

### 6. **Trending Page**
- Filter stories by category
- Sort by votes, recent, popular
- Search functionality
- Story statistics

### 7. **User Profile**
- User statistics (stories, votes, comments)
- List of created stories
- Member since date
- Profile information

### 8. **Dashboard**
- Personal story statistics
- Action-friendly story table
- Quick story creation
- Performance metrics

---

## 🎯 Key Workflows

### Creating a Story
```
1. User clicks "New Story" → 2. Fills form with title, category, content 
→ 3. System creates Story + initial StoryPart 
→ 4. Redirect to story detail page
```

### Continuing a Story
```
1. User reads story → 2. Clicks "Continue" button on any part
→ 3. System loads that part for reference
→ 4. User writes continuation
→ 5. System creates new StoryPart with parent_part reference
→ 6. Creates branching narrative
```

### Voting System
```
1. User sees continuation → 2. Clicks Like/Dislike button
→ 3. System records Vote entry
→ 4. Checks for duplicate vote (unique constraint)
→ 5. Updates vote_count on StoryPart
→ 6. Recalculates Story total_votes
→ 7. Updates trending algorithms
```

### Discovering Stories
```
1. User wants to find stories → 2. Uses search/filter/browse
→ 3. System retrieves stories based on recent votes (7 days)
→ 4. Sorts by trending/recent/popular
→ 5. Displays with metadata (author, votes, views, branches)
```

---

## 🚀 Advanced Features

### Trending Algorithm
- Counts votes from last 7 days only
- Annotates story with `recent_votes` count
- Orders by highest votes first
- Updates in real-time

### Branch Visualization
- REST API endpoint returns story tree
- Can be extended with D3.js visualization
- Shows parent-child relationships

### Search Functionality
- Searches title, description, author username
- Filters by category
- Supports sorting options

### Responsive Design
- Mobile-first Bootstrap grid
- Flexbox layouts
- Touch-friendly buttons
- Readable on all screen sizes

---

## 🔒 Security Features

✅ **Password Security**
- Django password hashing (PBKDF2)
- Password strength validators
- Secure password fields

✅ **Input Validation**
- CSRF protection on all forms
- SQL injection prevention (ORM)
- XSS protection (Django templates)

✅ **Authentication**
- Login required decorators
- Session management
- User ownership verification

✅ **Data Integrity**
- Unique constraints (email, username)
- Foreign key relationships
- Atomic transactions

---

## 📊 Performance Optimization

- **Database Indexing** on frequently filtered fields
- **Pagination** for large datasets
- **Query Optimization** with select_related, prefetch_related
- **Static file caching** with CDN links (Bootstrap, Font Awesome)
- **Lazy loading** images and content

---

## 🔄 API Endpoints

```
GET  /                              # Home page
GET  /register/                     # Register form
POST /register/                     # Submit registration

GET  /login/                        # Login form
POST /login/                        # Submit login
GET  /logout/                       # Logout user

GET  /create-story/                 # Create story form
POST /create-story/                 # Submit story

GET  /story/<id>/                   # View story
GET  /story/<id>/continue/          # Continue form
POST /story/<id>/continue/          # Submit continuation

POST /api/vote/<part_id>/           # Vote on part
POST /story-part/<part_id>/comment/ # Add comment

GET  /trending/                     # Trending stories
GET  /search/                       # Search stories

GET  /profile/<username>/           # User profile
GET  /dashboard/                    # User dashboard

GET  /api/story-branch/<part_id>/   # Story tree data
```

---

## 🧪 Testing the Application

### Test User Registration
1. Navigate to `/register/`
2. Fill in form with unique username/email
3. Create password
4. Verify account created

### Test Story Creation
1. Register/login
2. Click "New Story"
3. Fill all fields
4. Submit story
5. Verify story appears on home page

### Test Branching
1. View any story
2. Click "Continue" on any part
3. Write continuation
4. Submit and verify branch created

### Test Voting
1. View story with continuations
2. Click like button
3. Verify vote count increases
4. Verify story appears in trending

### Test Search
1. Go to search page
2. By title: search existing story
3. By category: filter by genre
4. By sort: change sort order
5. Verify results

---

## 💡 Future Enhancements

- [ ] Notifications for story continuations
- [ ] User following/followers system
- [ ] Story collaborators
- [ ] Advanced search with tags
- [ ] Story ratings/reviews
- [ ] GraphQL API
- [ ] Real-time notifications (WebSockets)
- [ ] Mobile app (React Native)
- [ ] Story publication/monetization
- [ ] Scheduled story events
- [ ] AI-powered story suggestions
- [ ] Collaboration sessions (live editing)

---

## 📝 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact: support@storybuilder.example.com

---

## 👨‍💻 Authors

**Interactive Story Builder Team**
- Full-stack development: Django + Bootstrap + JavaScript
- Created: 2026

---

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [JavaScript MDN Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/)
- [SQL Design Patterns](https://www.w3schools.com/sql/)

---

Enjoy building collaborative stories! 🚀📖✨

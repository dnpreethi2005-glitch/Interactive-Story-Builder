# Interactive Story Builder – Collaborative Fiction Platform

## Table of Contents
1. [Problem Statement](#problem-statement)
2. [Project Overview](#project-overview)
3. [Features](#features)
4. [System Architecture](#system-architecture)
5. [Database Schema](#database-schema)
6. [Workflow](#workflow)
7. [How to Run](#how-to-run)

---

## Problem Statement

### Why Do We Need Collaborative Storytelling Platforms?

**Traditional storytelling limitations:**
- Stories are created by a single author with limited audience participation
- Readers are passive consumers, not creators
- No mechanism for communities to build narratives together
- No structured way to vote on story directions
- Stories follow a linear path, missing opportunities for branching narratives

**Solution:**
The "Interactive Story Builder" solves these problems by:
- ✅ Allowing **multiple users to co-create stories** in real-time
- ✅ Enabling **branching narratives** where different continuations create story paths
- ✅ Implementing a **voting system** to determine which continuation becomes canon
- ✅ Building **community engagement** through commenting and discussions
- ✅ **Trending stories** algorithmically rank based on community engagement
- ✅ **Decentralized creativity** where anyone can continue any story

---

## Project Overview

### What is Interactive Story Builder?

A web platform where:
1. Users create initial stories with setup and premise
2. Other users can continue the story from its current ending
3. Multiple continuations create branches (think Netflix's "Black Mirror: Bandersnatch")
4. Community votes decide which branch becomes the "canonical" continuation
5. Stories evolve into complex, multi-path narratives
6. Users can explore trending stories and popular authors

### Workflow (Simple Steps)

```
1. USER REGISTRATION
   User signs up with email/password

2. STORY CREATION
   Authenticated user creates new story with:
   - Title
   - Category (Fantasy, Sci-Fi, Romance, etc.)
   - Initial content
   - Tags

3. STORY CONTINUATION
   Other users can continue the story:
   - Read current story
   - Write continuation (200-2000 words)
   - Submit as new branch

4. VOTING & RANKING
   Community votes on continuations:
   - Like best continuations
   - Dislike inferior ones
   - High-voted branches become featured

5. BROWSING & DISCOVERY
   Users browse stories by:
   - Category
   - Trending (votes)
   - Most Continued
   - Most Active

6. SOCIAL INTERACTION
   - Comment on story parts
   - Follow authors
   - Share stories
```

---

## Features (8+ Essential Features)

### Core Features:
1. **User Authentication** - Registration, login, logout, profile management
2. **Story Creation** - Create new stories with title, category, content
3. **Story Continuation** - Add branches to existing stories
4. **Branching System** - Visualize story paths and relationships
5. **Voting System** - Like/dislike story continuations
6. **Trending Stories** - Algorithm-based story ranking by popularity
7. **Comment System** - Discuss story parts with other users
8. **User Profiles** - View user stats, authored stories, favorites

### Extended Features:
9. **Search & Filter** - Find stories by title, category, author
10. **Story Categories** - Organize by genre (Fantasy, Sci-Fi, Romance, etc.)
11. **User Dashboard** - Personal story analytics and management
12. **Story History** - Track how many users continued your story
13. **Responsive Design** - Mobile-friendly interface

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                        WEB BROWSER                              │
│                   (HTML, CSS, JavaScript)                       │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │            Frontend Pages & Components                  │  │
│  │  - Home Page        - Login/Register                    │  │
│  │  - Story Reader     - Create Story                      │  │
│  │  - User Profile     - Trending Page                     │  │
│  └─────────────────────────────────────────────────────────┘  │
│                            ↓↑                                   │
│                    HTTP Requests/Responses                      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                            ↓↑
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│              DJANGO WEB SERVER (Backend)                        │
│                   (Python + Django)                             │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │              Django URLs Routing                        │  │
│  │  (/api/stories/, /auth/, /votes/, etc.)                │  │
│  └─────────────────────────────────────────────────────────┘  │
│                            ↓                                    │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │            Django Views/Controllers                     │  │
│  │  - StoryView     - UserView    - VoteView              │  │
│  │  - CommentView   - AuthView    - TrendingView          │  │
│  └─────────────────────────────────────────────────────────┘  │
│                            ↓                                    │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │         Django Models & Business Logic                 │  │
│  │  - User, Story, StoryPart, Vote, Comment               │  │
│  │  - Trending algorithm, branch tracking                 │  │
│  └─────────────────────────────────────────────────────────┘  │
│                            ↓↑                                   │
│                  ORM Query Generation                           │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                            ↓↑
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                  SQLite DATABASE                                │
│                   (db.sqlite3)                                  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  Tables:                                                 │ │
│  │  - auth_user        (Django built-in)                   │ │
│  │  - stories_story    (Story objects)                     │ │
│  │  - stories_storypart (Continuations/Branches)           │ │
│  │  - stories_vote     (Like/Dislike votes)                │ │
│  │  - stories_comment  (Comments on parts)                 │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Database Schema

### 1. User Model (Django Built-in)
```
Fields:
- id (Primary Key)
- username
- email
- password (hashed)
- date_joined
- is_active
```

### 2. Story Model
```
Fields:
- id (Primary Key)
- title (String, unique)
- category (Choice: Fantasy, Sci-Fi, Romance, Mystery, Thriller)
- description (Text)
- created_by (ForeignKey → User)
- created_date (DateTime, auto_now_add)
- updated_date (DateTime, auto_now)
- total_votes (Integer, default=0)
- view_count (Integer, default=0)
- is_active (Boolean, default=True)
```

### 3. StoryPart Model
```
Fields:
- id (Primary Key)
- story (ForeignKey → Story)
- parent_part (ForeignKey → StoryPart, nullable - null for initial part)
- content (Text)
- author (ForeignKey → User)
- created_date (DateTime, auto_now_add)
- total_votes (Integer, default=0)
- is_featured (Boolean, default=False - if this becomes canonical)
- word_count (Integer)
```

### 4. Vote Model
```
Fields:
- id (Primary Key)
- user (ForeignKey → User)
- story_part (ForeignKey → StoryPart)
- vote_type (Choice: 'like' or 'dislike')
- created_date (DateTime)
- Constraint: Unique(user, story_part) - one vote per user per part
```

### 5. Comment Model
```
Fields:
- id (Primary Key)
- story_part (ForeignKey → StoryPart)
- user (ForeignKey → User)
- content (Text)
- created_date (DateTime, auto_now_add)
- updated_date (DateTime, auto_now)
```

---

## Django Project Structure

```
storybuilder/
├── manage.py
├── db.sqlite3
├── README.md
│
├── storybuilder/                  # Project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py                    # Main URL router
│   └── wsgi.py
│
├── stories/                       # Main Django app
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── create_story.html
│   │   ├── story_detail.html
│   │   ├── add_continuation.html
│   │   ├── trending.html
│   │   ├── profile.html
│   │   └── search.html
│   ├── static/
│   │   ├── css/
│   │   │   ├── style.css
│   │   │   └── bootstrap.min.css
│   │   └── js/
│   │       ├── main.js
│   │       ├── story.js
│   │       └── voting.js
│   ├── __init__.py
│   ├── models.py                  # Database models
│   ├── views.py                   # View logic
│   ├── urls.py                    # App URL patterns
│   ├── admin.py                   # Admin registration
│   ├── forms.py                   # Django forms
│   └── apps.py
```

---

## Complete Workflow

```mermaid
graph TD
    A[User Visits App] --> B{Authenticated?}
    B -->|No| C[Register/Login]
    B -->|Yes| D[Home Page - Browse Stories]
    C --> E[Dashboard]
    D --> F{Choose Action}
    F -->|Create Story| G[Create Story Form]
    F -->|Read Story| H[Story Detail Page]
    F -->|Trending| I[Trending Stories]
    G --> J[Story Created]
    H --> K{Continue Story?}
    K -->|Yes| L[Add Continuation Form]
    K -->|No| M[Vote on Continuations]
    L --> N[New Branch Created]
    M --> O[Vote Recorded]
    N --> P[Story Updated]
    O --> Q[Trending Recalculated]
    P --> Q
    J --> Q
    Q --> R[User Dashboard]
```

---

## Key Technologies

| Layer     | Technology      | Purpose                      |
|-----------|----------------|------------------------------|
| Frontend  | HTML5          | Structure                    |
| Frontend  | CSS3           | Styling                      |
| Frontend  | JavaScript     | Interactivity                |
| Frontend  | Bootstrap      | Responsive UI Framework      |
| Backend   | Django         | Python web framework         |
| Backend   | Python         | Server logic                 |
| Database  | SQLite         | Relational database          |
| Server    | Development    | Django development server    |

---

## Performance Metrics

- **Trending Calculation**: Based on votes in last 7 days
- **Page Load**: Optimized with database indexing
- **Concurrent Users**: SQLite supports up to 100+ concurrent connections
- **Scalability**: Can migrate to PostgreSQL for production

---

## Security Features

- ✅ Password hashing (Django's built-in)
- ✅ CSRF protection
- ✅ SQL injection prevention (ORM)
- ✅ User authentication required for submissions
- ✅ Vote verification (one vote per user per part)


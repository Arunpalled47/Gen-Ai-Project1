# Portfolio Web Application

A modern, full-stack personal portfolio web application built with **Python**, **Flask**, **SQLite**, and vanilla **HTML5/CSS3/JavaScript**. The application follows the **Model-View-Controller (MVC)** architectural pattern and features a REST API to receive and store contact form submissions in an SQLite database.

---

## 🚀 Features

- **MVC Architecture**: Decoupled design separating data models, view templates, and route controllers.
- **7 Website Pages**:
  1. **HOME**: Hero section, profile card, action buttons, core skill badges, and feature highlights.
  2. **About**: Developer background, technical philosophy, and stack highlights.
  3. **Projects**: Detailed showcase of featured software projects and tech stack tags.
  4. **Certification**: Verified credentials, certificates, and issuing organizations.
  5. **Skills**: Categorized technical skills across Frontend, Backend, and Database tools.
  6. **Achievements**: Key career milestones and achievements timeline.
  7. **Contact Form**: Interactive contact form powered by a REST API and SQLite database.
- **RESTful API**: `/api/contact` endpoint for creating and retrieving contact form submissions using AJAX `fetch()`.
- **SQLite Database**: Lightweight, zero-configuration embedded database auto-initialized at startup.
- **Dark / Light Theme Switcher**: Toggleable theme preference stored in browser `localStorage`.
- **Responsive & Modern Design**: Built with vanilla CSS using glassmorphic UI elements, custom color palettes, and fluid layouts.

---

## 📁 Project Structure

```text
website/
├── app/                        # Backend Application Package (MVC)
│   ├── __init__.py             # Flask App Factory initialization
│   ├── models.py               # Model: SQLite database schemas & queries
│   └── routes.py               # Controller: Page routes & REST API handlers
├── frontend/                   # Frontend Assets
│   ├── css/
│   │   └── styles.css          # Custom CSS (Glassmorphism, animations, media queries)
│   ├── js/
│   │   └── main.js            # JavaScript (Theme switcher, REST API AJAX handler)
│   └── images/
│       └── profile.jpg         # Profile image asset
├── templates/                  # Views (Jinja2 Templates)
│   ├── layout.html             # Master layout template (Navigation & Footer)
│   ├── home.html               # Home page view
│   ├── about.html              # About Me page view
│   ├── projects.html           # Projects page view
│   ├── certification.html      # Certification page view
│   ├── skills.html             # Skills page view
│   ├── achievements.html       # Achievements page view
│   └── contact.html            # Contact Form page view & live submission list
├── instance/                   # Database Storage Directory
│   └── portfolio.db            # SQLite database file (auto-generated)
├── app.py                      # Application entry point script
├── requirements.txt            # Python dependencies (Flask)
├── verify_app.py               # Automated route & API testing script
├── .gitignore                  # Git ignore rule specifications
└── README.md                   # Project documentation
```

---

## 🛠️ Tech Stack

- **Frontend**: HTML5, Vanilla CSS3, JavaScript (ES6+)
- **Backend**: Python 3, Flask (App Factory & Blueprints)
- **Database**: SQLite3 (`contacts` table)
- **Package Manager**: `uv` / `pip`
- **Environment**: Python Virtual Environment (`.venv`)

---

## 💻 Installation & Setup

### Prerequisites
- Python 3.10 or higher
- [`uv`](https://github.com/astral-sh/uv) fast Python package installer (or standard `pip`)

### 1. Clone or Open Project
```bash
cd d:\website
```

### 2. Create & Activate Virtual Environment using `uv`
```bash
# Create virtual environment
uv venv .venv

# Activate environment (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Activate environment (Linux/macOS)
source .venv/bin/activate
```

### 3. Install Dependencies using `uv`
```bash
uv pip install -r requirements.txt --python .venv
```

---

## ⚡ Running the Application

Start the Flask development server:
```bash
python app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 📡 REST API Endpoint Documentation

### `POST /api/contact`
Submits a message from the contact form and stores it in SQLite.

- **Request Headers**: `Content-Type: application/json`
- **Request Body**:
  ```json
  {
    "name": "John Doe",
    "email": "john@example.com",
    "subject": "Project Inquiry",
    "message": "I would like to collaborate on a project."
  }
  ```
- **Response** (`200 OK`):
  ```json
  {
    "success": true,
    "message": "Thank you! Your message has been sent successfully.",
    "contact": {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "subject": "Project Inquiry",
      "message": "I would like to collaborate on a project."
    }
  }
  ```

### `GET /api/contact`
Retrieves recent submissions from the SQLite database.

- **Response** (`200 OK`):
  ```json
  {
    "success": true,
    "contacts": [
      {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "subject": "Project Inquiry",
        "message": "I would like to collaborate on a project.",
        "created_at": "2026-08-03T06:40:00"
      }
    ]
  }
  ```

---

## 🧪 Verification & Testing

To verify all page routes and the REST API endpoint automatically:
```bash
.venv\Scripts\python verify_app.py
```

Expected output:
```text
/ 200
/about 200
/projects 200
/certification 200
/skills 200
/achievements 200
/contact 200
/api/contact 200 {'contact': {...}, 'message': 'Thank you!...', 'success': True}
```

---

## 🌐 Deployment on Render

This project is configured for seamless deployment on [Render](https://render.com).

### Option 1: Automatic Blueprint Deployment (Recommended)
1. Push your code to a Git repository (GitHub / GitLab).
2. Log in to [Render Dashboard](https://dashboard.render.com).
3. Click **New +** and select **Blueprint**.
4. Connect your repository. Render will automatically detect `render.yaml` and configure the web service.
5. Click **Apply**. Render will build and deploy your app.

### Option 2: Manual Web Service Setup
1. Log in to [Render Dashboard](https://dashboard.render.com).
2. Click **New +** -> **Web Service**.
3. Connect your repository.
4. Set the following details:
   - **Name**: `portfolio-website` (or your preferred name)
   - **Environment / Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Click **Create Web Service**.

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).


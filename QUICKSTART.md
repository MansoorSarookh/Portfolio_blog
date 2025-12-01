# ⚡ Quick Start Guide

Get your portfolio up and running in **5 minutes**!

---

## 📦 Complete File Structure

```
portfolio/
├── app.py                          # ⭐ Main app - START HERE
├── requirements.txt                # Python packages
├── README.md                       # Full documentation
├── QUICKSTART.md                   # This file
├── .gitignore                      # Git exclusions
│
├── .streamlit/
│   └── config.toml                 # Streamlit settings
│
├── components/
│   ├── __init__.py
│   ├── ui.py                       # 🎨 UI components
│   └── ai_demos.py                 # 🤖 AI demos
│
├── content/
│   ├── blogs/
│   │   ├── 2025-01-01-welcome-to-my-blog.md
│   │   └── 2025-01-15-python-pandas-guide.md
│   └── projects.json               # Your projects
│
├── data/
│   ├── sample.csv                  # Demo data
│   ├── subscribers.csv             # Email list
│   └── message_log.txt             # Contact messages (auto-created)
│
├── static/
│   └── images/
│       ├── profile_avatar.jpg      # Your photo
│       ├── blog_welcome.jpg        # Blog thumbnails
│       └── ... (add more)
│
└── docs/
    └── deployment_instructions.md  # Detailed deployment guide
```

---

## 🚀 Setup (30 seconds)

### 1. Download Files
Download or clone this repository:
```bash
git clone https://github.com/yourusername/portfolio.git
cd portfolio
```

### 2. Install Python Packages
```bash
pip install -r requirements.txt
```

### 3. Run Locally
```bash
streamlit run app.py
```

**That's it!** 🎉 Your app opens at `http://localhost:8501`

---

## ✏️ Customize (2 minutes)

### Edit Your Profile
Open `app.py` and find lines ~100:

```python
PROFILE_NAME = "Your Name Here"
PROFILE_TITLE = "Your Job Title"
PROFILE_INTRO = "Short intro about you"
```

### Add Social Links
Same file, look for:
```python
SOCIAL_LINKS = {
    "LinkedIn": "https://linkedin.com/in/yourprofile",
    "GitHub": "https://github.com/yourusername",
    # ... add more
}
```

### Update Skills
Still in `app.py`:
```python
SKILLS = {
    "Python": {"proficiency": 90, "items": ["Pandas", "Flask"]},
    # ... add your skills
}
```

### Add Your Photo
1. Add your image to `static/images/`
2. Update in `app.py`:
```python
PROFILE_AVATAR = "static/images/your_photo.jpg"
```

---

## 📝 Add Content

### Add a Blog Post

**Create file:** `content/blogs/2025-02-01-my-post.md`

```markdown
---
title: "My Blog Title"
date: "2025-02-01"
author: "Your Name"
categories: ["Python", "AI"]
tags: ["tutorial"]
summary: "One-line summary"
thumbnail: "static/images/blog_thumbnail.jpg"
---

# Your Blog Title

Your content here in **Markdown**...

## Code Example
```python
def hello():
    print("Hello, world!")
```

More text...
```

### Add a Project

Edit `content/projects.json`, add:

```json
{
  "id": "proj-123",
  "title": "My Project Name",
  "description": "What this project does...",
  "tech": ["Python", "Streamlit", "Pandas"],
  "github": "https://github.com/yourusername/project",
  "live_demo": "https://project-name.streamlit.app",
  "thumbnail": "static/images/project.jpg"
}
```

---

## 🌐 Deploy (5 minutes)

### Option A: Streamlit Cloud (Easiest)

1. Push code to GitHub:
```bash
git add .
git commit -m "My portfolio"
git push origin main
```

2. Go to [share.streamlit.io](https://share.streamlit.io)

3. Click "New app" → Select your repo → Deploy ✅

**Your app is live!** 🎉

### Option B: Hugging Face Spaces

1. Create space at [huggingface.co/spaces](https://huggingface.co/spaces)
2. Select "Streamlit" as SDK
3. Push code via Git or upload files

**Done!** 🎉

See `docs/deployment_instructions.md` for detailed steps.

---

## 📚 File Purposes

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit app with all pages |
| `components/ui.py` | Reusable UI elements (cards, nav, theme) |
| `components/ai_demos.py` | AI chatbot, data viz, ML prediction demos |
| `requirements.txt` | Python package list |
| `.streamlit/config.toml` | Streamlit configuration |
| `content/blogs/` | Markdown blog posts |
| `content/projects.json` | Project showcase data |
| `data/subscribers.csv` | Email subscriber list |
| `data/sample.csv` | Demo visualization data |
| `static/images/` | Profile photo & thumbnails |

---

## 🎯 Common Tasks

### Change Blog Category

In `app.py` line ~850, update:
```python
all_categories = set()
for blog in blogs:
    all_categories.update([c.strip() for c in blog.get("categories", [])])
```

Create blog posts with your categories:
```yaml
categories: ["YourCategory1", "YourCategory2"]
```

### Add New Demo

1. Create function in `components/ai_demos.py`:
```python
def render_my_demo():
    st.write("My awesome demo!")
```

2. Add tab in `app.py` `page_ai_lab()`:
```python
tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Chatbot",
    "📊 Data Viz",
    "🧠 ML Predictor",
    "✨ My Demo"  # NEW
])

with tab4:
    render_my_demo()
```

### Save Subscribers to Google Sheets

Install:
```bash
pip install gspread google-auth-httplib2 google-auth-oauthlib
```

Use in `app.py`:
```python
import gspread

def save_to_sheets(name, email):
    gc = gspread.authorize(...)  # Setup auth
    sheet = gc.open("subscribers").sheet1
    sheet.append_row([name, email, datetime.now()])
```

---

## 🐛 Quick Troubleshooting

**Blog posts not showing?**
- Check file format: `content/blogs/YYYY-MM-DD-title.md`
- Verify YAML front matter between `---` markers
- Restart: Press `R` in Streamlit or rerun `streamlit run app.py`

**Images not loading?**
- Add to `static/images/`
- Use relative paths: `static/images/photo.jpg`
- No spaces in filenames

**Deployment fails?**
- Run locally first: `streamlit run app.py`
- Check `requirements.txt` has all packages
- Review logs on hosting dashboard

**Secrets not working?**
- Add secrets through platform dashboard (not in code!)
- Restart app after adding
- Use exact key names: `st.secrets["section"]["key"]`

---

## 📚 Learn More

| Topic | Resource |
|-------|----------|
| Streamlit | [docs.streamlit.io](https://docs.streamlit.io/) |
| Deployment | See `docs/deployment_instructions.md` |
| Markdown | [markdownguide.org](https://www.markdownguide.org/) |
| Python | [python.org](https://www.python.org/) |

---

## 🎯 Next Steps

1. ✅ Customize profile information
2. ✅ Add your photo
3. ✅ Write first blog post
4. ✅ Add your projects
5. ✅ Deploy to Streamlit Cloud
6. ✅ Share your portfolio URL!

---

## 💬 Need Help?

- 📖 Read full README.md
- 📚 Check deployment guide
- 💻 Review example blog posts
- 🐙 Check GitHub community

---

**Your portfolio is ready! Ship it! 🚀**
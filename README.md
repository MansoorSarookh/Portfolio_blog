# 🚀 Personal Portfolio + Technical Blog + AI & Data Science Lab

A **complete, production-ready Streamlit application** serving as a personal portfolio, technical blog platform, and interactive AI/ML demo hub. Runs 100% free on [Streamlit Community Cloud](https://streamlit.io/cloud) and is easily extendable to [Hugging Face Spaces](https://huggingface.co/spaces).

**🎯 Live Demo:** [View on Streamlit Cloud](https://your-portfolio.streamlit.app) *(replace with your URL)*

---

## 📋 Features

### 🏠 **Home Page**
- Hero section with personal branding
- Featured blog posts and projects
- Email newsletter subscription
- Social media links

### 👤 **About Page**
- Personal story and background
- Vision, mission, and learning journey
- Career goals and milestones
- Professional photo and intro

### ⭐ **Skills Page**
- Visual proficiency bars for different skill categories
- Detailed breakdown of expertise (Python, AI/ML, Data Science, etc.)
- Tech stack overview

### 🛠️ **Projects Showcase**
- Dynamic project cards from `content/projects.json`
- Technology stack badges
- GitHub links and live demo buttons
- Filterable by technology

### 📚 **Technical Blog**
- Dynamic blog system reading from Markdown files in `content/blogs/`
- YAML front matter support (title, date, categories, tags)
- Automatic reading time calculation
- Category and tag filtering
- Single post view with syntax highlighting

### 🤖 **AI & Data Science Lab**
- **Chatbot Demo**: Rule-based chatbot with expandable intents
- **Data Visualization**: Interactive Plotly charts with sample data
- **ML Predictor**: Scikit-learn model demo (Iris dataset) with predictions

### 📖 **Resources Page**
- Curated free learning resources
- Recommended tools and frameworks
- Career guidance links

### 📧 **Contact & Newsletter**
- Contact form with message logging
- Email subscription system
- Social media links

### 🌙 **Theme Support**
- Dark and light theme toggle
- Persistent theme in session state
- Modern gradient design

---

## 🛠️ Technology Stack

| Category | Tools |
|----------|-------|
| **Framework** | Streamlit |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Plotly, Altair |
| **ML/AI** | Scikit-learn, Transformers (optional) |
| **Content** | Markdown, YAML |
| **Deployment** | Streamlit Cloud, Hugging Face Spaces |

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.11+ ([Download](https://www.python.org/))
- Git ([Download](https://git-scm.com/))
- GitHub account (for deployment)

### Local Development

#### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/portfolio.git
cd portfolio
```

#### 2. Create Virtual Environment
```bash
# macOS/Linux
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
# python -m venv st_dev
venv\Scripts\activate
# st_dev\Scripts\activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Run Locally
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

#### 5. Test Different Pages
- Click through sidebar navigation
- Try the demo: different blog posts, projects, AI lab features
- Subscribe to newsletter (saves to `data/subscribers.csv`)

---

## 🚀 Deployment

### **Option 1: Streamlit Community Cloud** (Recommended - 100% Free)

#### Prerequisites
- GitHub account with your repository
- Streamlit account (free)

#### Steps

**Step 1: Push to GitHub**
```bash
git add .
git commit -m "Initial portfolio commit"
git push origin main
```

**Step 2: Connect to Streamlit Cloud**
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "New app"
3. Select your GitHub repo, branch, and `app.py` file
4. Click "Deploy"

**Step 3: Configure (Optional)**
- Go to "Advanced settings" for additional configuration
- Set environment variables if needed (API keys, etc.)

**Step 4: Share Your Link**
Your app is now live at `https://your-username-app-name.streamlit.app`

#### Add Environment Variables / Secrets
If using external APIs (Hugging Face, OpenAI, SMTP):

1. Create `.streamlit/secrets.toml` locally:
```toml
[hugging_face]
api_key = "your_hf_api_key"

[smtp]
sender_email = "your-email@gmail.com"
sender_password = "your-app-password"

[openai]
api_key = "sk-..."
```

2. In Streamlit Cloud dashboard → App settings → Secrets → Paste content from `secrets.toml`

---

### **Option 2: Hugging Face Spaces**

#### Steps

**Step 1: Create a New Space**
1. Go to [huggingface.co/spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Select "Streamlit" as the SDK
4. Choose privacy (public/private)

**Step 2: Upload Your Code**
```bash
# Option A: Git push (if you set up HF as remote)
git push huggingface main

# Option B: Upload manually via web interface
```

**Step 3: Add `requirements.txt`**
Hugging Face will automatically install dependencies listed in `requirements.txt`

**Step 4: Launch**
Your app is now live at `https://huggingface.co/spaces/your-username/portfolio`

---

## 📝 How to Customize

### 1. Update Your Profile

Edit `app.py` lines ~90-130:

```python
PROFILE_NAME = "Your Name"
PROFILE_TITLE = "Your Title"
PROFILE_INTRO = "Your intro text"
SOCIAL_LINKS = {
    "LinkedIn": "https://linkedin.com/in/yourusername",
    "GitHub": "https://github.com/yourusername",
    # ... add your links
}
```

### 2. Add Blog Posts

Create new Markdown files in `content/blogs/`:

**File:** `content/blogs/2025-02-01-your-blog-title.md`

```markdown
---
title: "Your Blog Title"
date: "2025-02-01"
author: "Your Name"
categories: ["Python", "AI"]
tags: ["tutorial", "guide"]
summary: "One-line summary for card display"
thumbnail: "static/images/your_thumbnail.jpg"
---

# Your Blog Title

Your content here in Markdown...

## Subheadings work too

```python
# Code blocks with syntax highlighting
```

More content...
```

### 3. Add Projects

Edit `content/projects.json`:

```json
{
  "id": "proj-unique-id",
  "title": "Your Project Title",
  "description": "Detailed description...",
  "tech": ["Python", "Streamlit", "Pandas"],
  "github": "https://github.com/yourusername/project-name",
  "live_demo": "https://live-demo-url.streamlit.app",
  "thumbnail": "static/images/project_thumbnail.jpg"
}
```

### 4. Update Skills

Edit `app.py` lines ~130-140:

```python
SKILLS = {
    "Your Skill": {
        "proficiency": 85,
        "items": ["Sub-skill 1", "Sub-skill 2"]
    },
    # ... add more skills
}
```

### 5. Add/Modify AI Demos

Edit `components/ai_demos.py`:

**Add new demo tab in `page_ai_lab()` in `app.py`:**

```python
tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Chatbot",
    "📊 Data Viz",
    "🧠 ML Predictor",
    "🎨 Your New Demo"  # NEW
])

with tab4:
    render_your_demo()
```

**Create demo function in `components/ai_demos.py`:**

```python
def render_your_demo():
    st.subheader("Your Demo Title")
    # Your demo code here
    st.write("Demo content")
```

---

## 📷 Static Images

The portfolio references images in `static/images/`. To add your own:

1. Create folders if needed:
```bash
mkdir -p static/images
```

2. Add your images (JPG, PNG, WebP):
```
static/images/
├── profile_avatar.jpg       # Your profile photo
├── blog_welcome.jpg
├── blog_pandas.jpg
├── proj_career.jpg
├── proj_stocks.jpg
├── proj_data.jpg
└── ... (add more)
```

3. Update paths in code or JSON files

---

## 🔌 Advanced Integration

### Connect Email Collection to Google Sheets

**Step 1: Set up Google Sheets API**

```bash
pip install gspread oauth2client
```

**Step 2: Use `secrets.toml`**

```toml
[google_sheets]
service_account_json = """
{
  "type": "service_account",
  "project_id": "...",
  ...
}
"""
```

**Step 3: Add integration code** (in `app.py` or separate module):

```python
import gspread
from oauth2client.service_account import ServiceAccountCredentials

def save_subscriber_to_sheets(name, email):
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_dict(
        st.secrets["google_sheets"]["service_account_json"], scope
    )
    client = gspread.authorize(creds)
    sheet = client.open("Portfolio Subscribers").sheet1
    sheet.append_row([name, email, datetime.now().strftime("%Y-%m-%d")])
```

### Connect Newsletter to Mailchimp / ConvertKit

**Use their API** (replace manual CSV saving):

```python
import requests

def subscribe_mailchimp(email, name):
    """Subscribe user to Mailchimp list"""
    mailchimp_server = "us1"  # Replace with your server
    mailchimp_list_id = "abc123def456"
    api_key = st.secrets["mailchimp"]["api_key"]
    
    url = f"https://{mailchimp_server}.api.mailchimp.com/3.0/lists/{mailchimp_list_id}/members"
    
    data = {
        "email_address": email,
        "status": "subscribed",
        "merge_fields": {"FNAME": name}
    }
    
    response = requests.post(
        url,
        auth=("anystring", api_key),
        json=data
    )
    return response.status_code == 200
```

### Set Up SMTP for Email Sending

```python
import smtplib
from email.mime.text import MIMEText

def send_welcome_email(email, name):
    """Send welcome email to new subscriber"""
    sender_email = st.secrets["smtp"]["sender_email"]
    sender_password = st.secrets["smtp"]["sender_password"]
    
    message = MIMEText(f"Welcome {name}! Thanks for subscribing.")
    message["Subject"] = "Welcome to My Newsletter"
    message["From"] = sender_email
    message["To"] = email
    
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, email, message.as_string())
```

### Add Google Analytics / Plausible Analytics

Add to your `apply_custom_css()` function:

```python
def apply_custom_css(theme):
    # ... existing CSS ...
    
    # Google Analytics
    ga_script = """
    
    
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());
      gtag('config', 'GA_MEASUREMENT_ID');
    
    """
    
    st.markdown(ga_script, unsafe_allow_html=True)
```

---

## 📈 Monetization Roadmap

### Tier 1: Expand Content (Foundation)
- ✅ Blog with 20+ articles
- ✅ 5+ finished projects
- ✅ Active newsletter (500+ subscribers)

### Tier 2: Add Premium Features
- Add **gated content** (Stripe payment)
- Create **premium course**
- Add **Patreon** for supporters

### Tier 3: Scale Audience
- SEO optimization
- Multi-language support
- RSS feed generation
- Social media integration

### Tier 4: Partnerships
- Sponsorships from tools/companies
- Affiliate links to courses/tools
- Consulting services

---

## 🔧 Troubleshooting

### **Issue: "ModuleNotFoundError"**
```bash
# Install missing dependencies
pip install -r requirements.txt

# Or update pip
pip install --upgrade pip
```

### **Issue: Blog posts not showing**
1. Check file location: `content/blogs/your-file.md`
2. Verify YAML front matter formatting (must be between `---` markers)
3. Restart Streamlit: `streamlit run app.py`

### **Issue: Subscribers not saving**
1. Check `data/` directory exists
2. Ensure write permissions
3. Check `data/subscribers.csv` header: `email,name,date,source,notes`

### **Issue: Images not loading**
1. Add images to `static/images/`
2. Update file path in JSON/code
3. Use relative paths: `static/images/image.jpg`

---

## 📚 Learning Resources

### Streamlit
- [Official Docs](https://docs.streamlit.io/)
- [Streamlit Blog](https://blog.streamlit.io/)
- [Components Gallery](https://streamlit.io/components)

### Data Science & Python
- [Real Python](https://realpython.com/)
- [Kaggle](https://www.kaggle.com/)
- [Fast.ai](https://www.fast.ai/)

### Deployment
- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-cloud)
- [Hugging Face Spaces Docs](https://huggingface.co/docs/hub/spaces)

---

## 📝 Project Structure

```
portfolio/
├── app.py                          # Main Streamlit app
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── Procfile                        # Heroku config (if needed)
│
├── .streamlit/
│   └── config.toml                 # Streamlit configuration
│
├── components/
│   ├── __init__.py
│   ├── ui.py                       # UI helper functions
│   └── ai_demos.py                 # AI demo components
│
├── content/
│   ├── blogs/
│   │   ├── 2025-01-01-welcome-to-my-blog.md
│   │   └── 2025-01-15-python-pandas-guide.md
│   └── projects.json               # Project showcase data
│
├── data/
│   ├── sample.csv                  # Sample data for viz demo
│   ├── subscribers.csv             # Email subscribers
│   └── message_log.txt             # Contact messages (auto-created)
│
├── static/
│   └── images/
│       ├── profile_avatar.jpg
│       ├── blog_welcome.jpg
│       └── ... (add more images)
│
└── docs/
    └── deployment_instructions.md  # Detailed deployment guide
```

---

## 🤝 Contributing

Got ideas for improvements? Found a bug? Here's how to contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🎯 Quick Reference

### Run Locally
```bash
streamlit run app.py
```

### Deploy to Streamlit Cloud
```bash
git push origin main
# Then connect via dashboard
```

### Deploy to Hugging Face
```bash
git push huggingface main
```

### Add Blog Post
Create `content/blogs/YYYY-MM-DD-title.md` with YAML front matter

### Add Project
Edit `content/projects.json` and add new project object

### Update Profile
Edit `PROFILE_NAME`, `PROFILE_TITLE`, etc. in `app.py`

---

## 📞 Support & Questions

- 📧 **Email:** your-email@example.com
- 🐙 **GitHub Issues:** [Create an issue](https://github.com/yourusername/portfolio/issues)
- 💼 **LinkedIn:** [Your LinkedIn](https://linkedin.com/in/yourusername)
- 🐦 **Twitter:** [@yourhandle](https://x.com/yourhandle)

---

**Made with ❤️ by Mansoor Sarookh**

*Last Updated: January 2025*
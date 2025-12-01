# 🚀 Deployment Instructions

Complete step-by-step guide to deploy your personal portfolio to Streamlit Community Cloud or Hugging Face Spaces.

---

## 🎯 Choose Your Platform

| Platform | Cost | Setup Time | Best For |
|----------|------|-----------|----------|
| **Streamlit Cloud** | Free | 5 min | Recommended - simple & fast |
| **Hugging Face Spaces** | Free | 10 min | ML-heavy projects |
| **Heroku** | $7+/mo | 15 min | More control, but paid |

---

## 📋 Prerequisites (All Methods)

- ✅ GitHub account (free)
- ✅ Code pushed to GitHub repository
- ✅ `requirements.txt` with all dependencies
- ✅ `app.py` as main entry point
- ✅ `.streamlit/config.toml` configured

---

## ⚡ Method 1: Streamlit Community Cloud (Recommended)

Streamlit's own hosting platform - **100% free, no credit card needed**.

### Step 1: Prepare Your Repository

```bash
# 1a. Initialize git (if not already done)
git init

# 1b. Add all files
git add .

# 1c. Commit
git commit -m "Initial portfolio commit"

# 1d. Add remote (replace with your GitHub URL)
git remote add origin https://github.com/yourusername/portfolio.git

# 1e. Create main branch and push
git branch -M main
git push -u origin main
```

### Step 2: Create Streamlit Cloud Account

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"Sign in with GitHub"**
3. Authorize Streamlit to access your GitHub
4. You're now logged in! ✅

### Step 3: Deploy Your App

1. Click **"Create app"** button
2. Select your **GitHub repo** from dropdown
3. Select **branch**: `main`
4. Enter **file path**: `app.py`
5. Click **"Deploy"** 🚀

**Wait 2-3 minutes...**

Your app is now live! 🎉

### Step 4: Get Your URL

Your app will be available at:
```
https://yourusername-portfolio.streamlit.app
```

(Streamlit generates the URL automatically)

### Step 5: Share Your URL

Update your GitHub README and social media with your new portfolio link!

---

## 🤖 Method 2: Hugging Face Spaces

**Best for:** ML projects, integration with Hugging Face models

### Step 1: Create Hugging Face Account

1. Go to [huggingface.co](https://huggingface.co)
2. Click **"Sign Up"**
3. Complete registration
4. Go to [huggingface.co/spaces](https://huggingface.co/spaces)

### Step 2: Create New Space

1. Click **"Create new Space"** button
2. Fill in details:
   - **Space name:** `portfolio` (or your preferred name)
   - **License:** Choose one (MIT recommended)
   - **Space SDK:** Select **"Streamlit"** ⭐
   - **Visibility:** Public or Private
3. Click **"Create space"**

### Step 3: Upload Code via Git

**Option A: Using Git Commands**

```bash
# 1. Add Hugging Face as remote
git remote add huggingface https://huggingface.co/spaces/yourusername/portfolio

# 2. Push your code
git push huggingface main
```

**Option B: Upload via Web Interface**

1. In your Space page, click **"Files"**
2. Click **"Add file"** → **"Upload files"**
3. Drag & drop or select:
   - `app.py`
   - `requirements.txt`
   - `.streamlit/config.toml`
   - `components/` folder
   - `content/` folder
   - `data/` folder
   - `static/` folder

### Step 4: Wait for Build

Hugging Face automatically:
- Detects `requirements.txt`
- Installs dependencies
- Runs `app.py`
- Deploys to public URL

(Takes 2-5 minutes first time)

### Step 5: Access Your Space

Your app is live at:
```
https://huggingface.co/spaces/yourusername/portfolio
```

---

## 🛠️ Adding Secrets (Environment Variables)

If your app uses API keys or sensitive data:

### For Streamlit Cloud:

1. Go to [share.streamlit.io/admin/secrets](https://share.streamlit.io/admin/secrets)
2. Select your app
3. Click **"Secrets"**
4. Paste your `secrets.toml` content:

```toml
[hugging_face]
api_key = "hf_xxxxxxxxxxxxx"

[openai]
api_key = "sk-xxxxxxxxxxxxx"

[gmail]
email = "your-email@gmail.com"
password = "your-app-password"
```

### For Hugging Face Spaces:

1. Go to your Space page
2. Click **"Settings"** (top right)
3. Scroll to **"Repository secrets"**
4. Click **"Add a secret"**
5. Add each secret individually:
   - **Key:** `HF_API_KEY`
   - **Value:** `hf_xxxxxxxxxxxxx`

---

## 📝 Environment Variables Reference

### Common Secrets Your App Might Need

```toml
# Hugging Face (for LLM integration)
[hugging_face]
api_key = "hf_xxxxxxxx"

# OpenAI (ChatGPT integration)
[openai]
api_key = "sk-xxxxxxxx"

# Gmail (Email sending)
[gmail]
email = "your-email@gmail.com"
password = "your-app-password"

# Google Sheets
[google_sheets]
service_account_json = """
{
  "type": "service_account",
  ...
}
"""

# Mailchimp (Newsletter)
[mailchimp]
api_key = "xxxxx-us1"
list_id = "abc123"

# Stripe (Payments - for future monetization)
[stripe]
api_key = "sk_live_xxxxxxxx"
publishable_key = "pk_live_xxxxxxxx"
```

### How to Use Secrets in Your Code

```python
import streamlit as st

# Access secrets
hf_api_key = st.secrets["hugging_face"]["api_key"]
gmail_password = st.secrets["gmail"]["password"]
```

---

## ✅ Deployment Checklist

- [ ] All files pushed to GitHub
- [ ] `requirements.txt` includes all dependencies
- [ ] `app.py` runs without errors locally (`streamlit run app.py`)
- [ ] No hardcoded API keys in code
- [ ] `.streamlit/config.toml` configured
- [ ] `content/blogs/` has at least one blog post
- [ ] `content/projects.json` has projects
- [ ] `data/` directory exists
- [ ] Profile information updated in `app.py`
- [ ] Social links configured
- [ ] Images added to `static/images/`
- [ ] Secrets added to hosting platform (if needed)

---

## 🐛 Troubleshooting Deployments

### ❌ "Error: requirements.txt not found"

**Solution:**
```bash
# Ensure requirements.txt is in root directory
ls requirements.txt  # Should show the file

# If not, create it:
pip freeze > requirements.txt
```

### ❌ "ModuleNotFoundError: No module named 'XXX'"

**Solution:** Add missing package to `requirements.txt`

```bash
# 1. Find the package
pip search streamlit

# 2. Add to requirements.txt manually:
# streamlit>=1.28.0

# 3. Reinstall locally to test
pip install -r requirements.txt
```

### ❌ "Web page doesn't load"

**Solution:**
1. Check Streamlit Cloud logs (click "Manage app" → "Logs")
2. Look for errors in the output
3. Fix locally and push again:
   ```bash
   git push origin main
   ```
4. Wait for auto-redeploy (1-2 min)

### ❌ "Blog posts not appearing"

**Solution:**
1. Check file structure:
   ```bash
   ls content/blogs/  # Should list .md files
   ```
2. Verify YAML front matter:
   - Must start with `---`
   - Must end with `---`
   - Format: `key: "value"`

3. Restart app (redeploy from dashboard)

### ❌ "Images not loading"

**Solution:**
1. Add images to `static/images/`:
   ```bash
   cp your_image.jpg static/images/
   ```

2. Update paths in code:
   ```python
   # Use relative paths
   PROFILE_AVATAR = "static/images/profile.jpg"
   ```

3. In `content/projects.json`:
   ```json
   "thumbnail": "static/images/project.jpg"
   ```

4. Push changes and redeploy

### ❌ "Secrets not working"

**Solution:**
1. Make sure secret key matches in code and dashboard
2. Use exact syntax in secrets:
   ```python
   api_key = st.secrets["section"]["key"]  # Matches [section] [key]
   ```

3. Restart app after adding secrets

---

## 🔄 Updating Your App

### After making changes locally:

```bash
# 1. Make your changes (edit files)

# 2. Commit changes
git add .
git commit -m "Update: description of changes"

# 3. Push to GitHub
git push origin main

# 4. Streamlit Cloud automatically redeploys!
# Check: share.streamlit.io/admin/apps → Click your app → View logs
```

**Updates usually live within 1-3 minutes!**

---

## 🚀 Performance Tips

### For Faster Loading:

1. **Use `@st.cache_data` for data loading:**
   ```python
   @st.cache_data
   def load_data():
       return pd.read_csv('data.csv')
   ```

2. **Lazy load images:**
   ```python
   # Only load when displayed
   st.image("static/images/image.jpg")  # Auto-optimized
   ```

3. **Limit blog post preview:**
   ```python
   # Only show last 5 posts on homepage
   for blog in blogs[:5]:
       render_blog_card(...)
   ```

4. **Use lightweight dependencies:**
   - Prefer `plotly` over `matplotlib` for interactivity
   - Use `pandas` instead of loading full datasets

---

## 🎯 Custom Domain (Optional)

### For Streamlit Cloud:

1. Buy domain (Namecheap, GoDaddy, etc.)
2. Go to [share.streamlit.io/admin/settings](https://share.streamlit.io/admin/settings)
3. Click "Custom domain"
4. Add DNS records as shown
5. Wait 24 hours for propagation

---

## 📊 Analytics Setup

### Add Google Analytics:

1. Create Google Analytics account at [analytics.google.com](https://analytics.google.com)
2. Get your **Measurement ID** (G-XXXXXXXXXX)
3. Add to `apply_custom_css()` in `components/ui.py`:

```python
ga_script = """


  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');

"""
st.markdown(ga_script, unsafe_allow_html=True)
```

---

## 📞 Support

**Stuck?** Check these resources:

- 📖 [Streamlit Docs](https://docs.streamlit.io/)
- 🤖 [Hugging Face Docs](https://huggingface.co/docs/hub/spaces)
- ❓ [Stack Overflow](https://stackoverflow.com/questions/tagged/streamlit)
- 💬 [Streamlit Community Forum](https://discuss.streamlit.io/)

---

## 🎉 Congratulations!

Your portfolio is now live to the world! 🚀

**Next steps:**
- Share your URL on LinkedIn, GitHub, Twitter
- Add more blog posts
- Build more projects
- Collect subscribers
- Monetize (course, sponsors, consulting)

---

**Happy deploying! 🎊**
"""
Personal Portfolio + Technical Blog + AI & Data Science Demo Hub
Built with Streamlit | Runs 100% free on Streamlit Community Cloud

Author: Mansoor Sarookh
Version: 1.0.0
"""

import streamlit as st
import pandas as pd
import os
from datetime import datetime
import json
from pathlib import Path

# Import custom components
from components.ui import (
    render_sidebar_nav,
    render_hero,
    render_project_card,
    render_blog_card,
    render_skill_bar,
    apply_custom_css,
    toggle_theme,
)
from components.ai_demos import (
    render_chatbot_demo,
    render_data_viz_demo,
    render_ml_prediction_demo,
)

# ============================================================================
# PAGE CONFIGURATION & INITIALIZATION
# ============================================================================

st.set_page_config(
    page_title="Mansoor Sarookh | Portfolio & AI Lab",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state for theme persistence
if "theme" not in st.session_state:
    st.session_state.theme = "light"

if "current_page" not in st.session_state:
    st.session_state.current_page = "home"

# Apply custom CSS based on theme
apply_custom_css(st.session_state.theme)

# ============================================================================
# PROFILE CONFIGURATION (EDIT THESE)
# ============================================================================

PROFILE_NAME = "Mansoor Sarookh"
PROFILE_TITLE = "BSCS Student • Future AI & Data Science Engineer"
PROFILE_INTRO = (
    "Building intelligent applications with Python, AI, and Data Science. "
    "Passionate about solving real-world problems with technology."
)
PROFILE_AVATAR = "static/images/profile_avatar.jpg"  # Update with your image path

ABOUT_TEXT = """
**Who I Am**

I'm a BSCS student from Pakistan passionate about artificial intelligence, data science, and building scalable applications.
I love exploring cutting-edge AI techniques and translating them into practical solutions.

**My Vision**

To become a proficient AI & Data Science engineer who bridges the gap between research and real-world impact.

**My Learning Journey**

- Started with Python basics and gradually moved to data structures, algorithms, and ML
- Built multiple projects in web automation, data analysis, and AI applications
- Active in open-source and community learning
- Continuously experimenting with new frameworks: Streamlit, FastAPI, Hugging Face

**Long-term Goals**

✨ Master advanced ML/DL techniques
✨ Contribute to open-source AI projects
✨ Build products that solve meaningful problems
✨ Establish a personal brand in AI & Data Science community
"""

SOCIAL_LINKS = {
    "LinkedIn": "https://linkedin.com/in/mansoorsarookh",
    "GitHub": "https://github.com/MansoorSarookh",
    "X (Twitter)": "https://x.com/mansoorsarookh",
    "Instagram": "https://instagram.com/mansoor-sarookh",
}

SKILLS = {
    "Programming": {"proficiency": 85, "items": ["Python", "JavaScript", "SQL"]},
    "Python": {"proficiency": 90, "items": ["Data Analysis", "Automation", "Web Dev"]},
    "Data Science": {"proficiency": 75, "items": ["Pandas", "NumPy", "Scikit-learn"]},
    "AI/ML": {"proficiency": 70, "items": ["Classification", "NLP", "Computer Vision"]},
    "Streamlit": {"proficiency": 85, "items": ["Web Apps", "Dashboards", "Data Viz"]},
    "Prompt Engineering": {"proficiency": 80, "items": ["LLM APIs", "Chain-of-thought", "Fine-tuning"]},
}

# ============================================================================
# DATA LOADING FUNCTIONS
# ============================================================================


def load_projects():
    """Load projects from JSON file"""
    try:
        with open("content/projects.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        st.warning("Projects file not found. Check content/projects.json")
        return []


def load_blogs():
    """Load all blog posts from markdown files in content/blogs/"""
    blogs = []
    blogs_dir = Path("content/blogs")
    
    if not blogs_dir.exists():
        st.warning("Blog directory not found. Check content/blogs/")
        return []
    
    for blog_file in sorted(blogs_dir.glob("*.md"), reverse=True):
        try:
            with open(blog_file, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Parse YAML front matter manually
            if content.startswith("---"):
                parts = content.split("---", 2)
                if len(parts) >= 3:
                    front_matter = parts[1]
                    body = parts[2].strip()
                    
                    # Simple YAML parsing for blog metadata
                    metadata = {}
                    for line in front_matter.strip().split("\n"):
                        if ":" in line:
                            key, value = line.split(":", 1)
                            metadata[key.strip()] = value.strip().strip('"\'')
                    
                    # Calculate reading time (rough estimate: 200 words/minute)
                    word_count = len(body.split())
                    reading_time = max(1, word_count // 200)
                    
                    blogs.append({
                        "file": blog_file.name,
                        "title": metadata.get("title", "Untitled"),
                        "date": metadata.get("date", ""),
                        "author": metadata.get("author", PROFILE_NAME),
                        "categories": metadata.get("categories", "").strip("[]").split(",") if metadata.get("categories") else [],
                        "tags": metadata.get("tags", "").strip("[]").split(",") if metadata.get("tags") else [],
                        "summary": metadata.get("summary", ""),
                        "thumbnail": metadata.get("thumbnail", ""),
                        "body": body,
                        "reading_time": reading_time,
                    })
        except Exception as e:
            st.error(f"Error loading {blog_file.name}: {e}")
    
    return blogs


def save_subscriber(name, email):
    """Save email subscriber to CSV"""
    csv_path = "data/subscribers.csv"
    
    try:
        if os.path.exists(csv_path):
            df = pd.read_csv(csv_path)
        else:
            df = pd.DataFrame(columns=["email", "name", "date", "source", "notes"])
        
        new_entry = pd.DataFrame({
            "email": [email],
            "name": [name],
            "date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
            "source": ["website_subscribe_box"],
            "notes": [""],
        })
        
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_csv(csv_path, index=False)
        return True
    except Exception as e:
        st.error(f"Error saving subscriber: {e}")
        return False


# ============================================================================
# PAGE: HOME
# ============================================================================

def page_home():
    """Home page with hero, featured content, and CTA"""
    
    # Hero Section
    render_hero(PROFILE_NAME, PROFILE_TITLE, PROFILE_INTRO)
    
    st.markdown("---")
    
    # CTA Buttons (3-column layout)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📚 Read Blogs", use_container_width=True, key="hero_blogs"):
            st.session_state.current_page = "blog"
            st.rerun()
    
    with col2:
        if st.button("🛠️ View Projects", use_container_width=True, key="hero_projects"):
            st.session_state.current_page = "projects"
            st.rerun()
    
    with col3:
        if st.button("🤖 Explore AI Demos", use_container_width=True, key="hero_demos"):
            st.session_state.current_page = "ai_lab"
            st.rerun()
    
    st.markdown("---")
    
    # Featured Blogs
    st.header("📖 Latest Blog Posts")
    blogs = load_blogs()
    
    if blogs:
        cols = st.columns(2)
        for idx, blog in enumerate(blogs[:4]):
            with cols[idx % 2]:
                render_blog_card(
                    title=blog["title"],
                    date=blog["date"],
                    summary=blog["summary"],
                    categories=blog["categories"],
                    reading_time=blog["reading_time"],
                    on_click=lambda b=blog: st.session_state.update({"current_page": "blog", "selected_blog": b}),
                )
    else:
        st.info("No blog posts yet. Check back soon!")
    
    st.markdown("---")
    
    # Featured Projects
    st.header("🚀 Featured Projects")
    projects = load_projects()
    
    if projects:
        cols = st.columns(2)
        for idx, project in enumerate(projects[:4]):
            with cols[idx % 2]:
                render_project_card(
                    title=project["title"],
                    description=project["description"],
                    tech=project.get("tech", []),
                    github=project.get("github", ""),
                    live_demo=project.get("live_demo", ""),
                )
    else:
        st.info("No projects yet. Check back soon!")
    
    st.markdown("---")
    
    # Newsletter Subscription
    st.header("📬 Stay Updated")
    st.markdown("Subscribe to my newsletter for AI, Python, and Data Science insights.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        email = st.text_input("Enter your email", key="newsletter_email", placeholder="your@email.com")
    
    with col2:
        if st.button("Subscribe", use_container_width=True, key="newsletter_btn"):
            if email and "@" in email:
                if save_subscriber("Newsletter Subscriber", email):
                    st.success("✅ Thanks — you're on the list!")
                    st.balloons()
            else:
                st.error("Please enter a valid email.")
    
    st.markdown("---")
    
    # Social Links Footer
    st.header("🌐 Connect With Me")
    cols = st.columns(len(SOCIAL_LINKS))
    for col, (platform, url) in zip(cols, SOCIAL_LINKS.items()):
        with col:
            st.markdown(f"[**{platform}**]({url})", unsafe_allow_html=True)


# ============================================================================
# PAGE: ABOUT
# ============================================================================

def page_about():
    """About page with personal story and background"""
    st.header("About Me")
    st.markdown(ABOUT_TEXT)
    
    st.markdown("---")
    
    # Timeline of key milestones (optional visual)
    st.subheader("📍 Key Milestones")
    
    timeline_data = {
        "2023": "Started my BSCS journey",
        "2024": "Built first AI projects, explored Streamlit",
        "2025": "Launching personal brand & AI lab",
        "Future": "Contributing to open-source, building scalable AI products",
    }
    
    for year, milestone in timeline_data.items():
        st.markdown(f"**{year}**: {milestone}")


# ============================================================================
# PAGE: SKILLS
# ============================================================================

def page_skills():
    """Skills page with proficiency bars and details"""
    st.header("Skills & Expertise")
    
    for skill_category, details in SKILLS.items():
        proficiency = details["proficiency"]
        items = details["items"]
        
        st.subheader(f"{skill_category} — {proficiency}%")
        render_skill_bar(proficiency)
        st.caption(", ".join(items))
        st.markdown("")


# ============================================================================
# PAGE: PROJECTS
# ============================================================================

def page_projects():
    """Projects page with full project showcase"""
    st.header("My Projects")
    
    projects = load_projects()
    
    if not projects:
        st.info("No projects yet. Check back soon!")
        return
    
    # Optional: Filter by tech stack
    all_tech = set()
    for proj in projects:
        all_tech.update(proj.get("tech", []))
    all_tech = sorted(list(all_tech))
    
    selected_filter = st.multiselect(
        "Filter by technology:",
        options=all_tech,
        default=[],
        key="project_filter",
    )
    
    if selected_filter:
        filtered_projects = [
            p for p in projects
            if any(tech in selected_filter for tech in p.get("tech", []))
        ]
    else:
        filtered_projects = projects
    
    if filtered_projects:
        cols = st.columns(2)
        for idx, project in enumerate(filtered_projects):
            with cols[idx % 2]:
                render_project_card(
                    title=project["title"],
                    description=project["description"],
                    tech=project.get("tech", []),
                    github=project.get("github", ""),
                    live_demo=project.get("live_demo", ""),
                )
    else:
        st.warning("No projects match your filter.")


# ============================================================================
# PAGE: BLOG
# ============================================================================

def page_blog():
    """Blog page with list view and single post view"""
    st.header("📚 Technical Blog")
    
    blogs = load_blogs()
    
    if not blogs:
        st.info("No blog posts yet. Check back soon!")
        return
    
    # Check if a specific blog is selected
    if "selected_blog" in st.session_state and st.session_state.selected_blog:
        blog = st.session_state.selected_blog
        
        # Back button
        if st.button("← Back to Blog List", key="back_to_blog_list"):
            st.session_state.selected_blog = None
            st.rerun()
        
        st.title(blog["title"])
        col1, col2, col3 = st.columns(3)
        with col1:
            st.caption(f"📅 {blog['date']}")
        with col2:
            st.caption(f"⏱️ {blog['reading_time']} min read")
        with col3:
            st.caption(f"✍️ {blog['author']}")
        
        # Categories badges
        if blog["categories"]:
            categories_str = " • ".join([c.strip() for c in blog["categories"]])
            st.caption(f"🏷️ {categories_str}")
        
        st.markdown("---")
        
        # Render markdown body
        st.markdown(blog["body"])
        
        st.markdown("---")
        st.info("💡 Have thoughts? Feel free to reach out via the Contact page!")
        
    else:
        # Blog list view
        st.markdown("### Filter & Browse")
        
        # Category filter
        all_categories = set()
        for blog in blogs:
            all_categories.update([c.strip() for c in blog.get("categories", [])])
        all_categories = sorted(list(all_categories))
        
        selected_category = st.selectbox(
            "Filter by category:",
            options=["All"] + all_categories,
            key="blog_category_filter",
        )
        
        # Filter blogs
        if selected_category == "All":
            filtered_blogs = blogs
        else:
            filtered_blogs = [
                b for b in blogs
                if any(selected_category in c for c in b.get("categories", []))
            ]
        
        if filtered_blogs:
            for blog in filtered_blogs:
                render_blog_card(
                    title=blog["title"],
                    date=blog["date"],
                    summary=blog["summary"],
                    categories=blog["categories"],
                    reading_time=blog["reading_time"],
                    on_click=lambda b=blog: (
                        st.session_state.update({"selected_blog": b}),
                        st.rerun(),
                    ),
                )
        else:
            st.warning(f"No posts in '{selected_category}' category.")


# ============================================================================
# PAGE: AI & DATA SCIENCE LAB
# ============================================================================

def page_ai_lab():
    """AI & Data Science demo hub"""
    st.header("🤖 AI & Data Science Lab")
    
    st.markdown(
        """
        Welcome to my AI & Data Science playground! Below are interactive demos
        showcasing various machine learning, data visualization, and AI techniques.
        """
    )
    
    st.markdown("---")
    
    # Demo selection tabs
    tab1, tab2, tab3 = st.tabs(["💬 AI Chatbot", "📊 Data Visualization", "🧠 ML Predictor"])
    
    with tab1:
        st.subheader("Rule-based AI Chatbot")
        render_chatbot_demo()
    
    with tab2:
        st.subheader("Interactive Data Visualization")
        render_data_viz_demo()
    
    with tab3:
        st.subheader("Machine Learning Prediction Demo")
        render_ml_prediction_demo()


# ============================================================================
# PAGE: RESOURCES
# ============================================================================

def page_resources():
    """Resources page with curated links and tools"""
    st.header("📚 Resources & Tools")
    
    st.markdown(
        """
        ## Free Learning Resources
        
        ### Python & Programming
        - [Real Python](https://realpython.com/) - Comprehensive Python tutorials
        - [LeetCode](https://leetcode.com/) - Coding interview practice
        - [Codewars](https://www.codewars.com/) - Coding challenges
        
        ### Data Science & ML
        - [Kaggle](https://www.kaggle.com/) - Datasets, competitions, notebooks
        - [Fast.ai](https://www.fast.ai/) - Free deep learning courses
        - [Coursera](https://www.coursera.org/) - ML specializations
        
        ### AI & LLMs
        - [Hugging Face](https://huggingface.co/) - Models, datasets, spaces
        - [Papers with Code](https://paperswithcode.com/) - Research papers + code
        - [OpenAI Documentation](https://platform.openai.com/docs/) - API & best practices
        
        ### Tools I Use
        - **Streamlit** - Build ML web apps ([docs](https://docs.streamlit.io/))
        - **Pandas** - Data manipulation ([docs](https://pandas.pydata.org/))
        - **Scikit-learn** - ML algorithms ([docs](https://scikit-learn.org/))
        - **Plotly** - Interactive visualizations ([docs](https://plotly.com/))
        - **VS Code** - Code editor ([download](https://code.visualstudio.com/))
        
        ### Career Resources
        - [Roadmap.sh](https://roadmap.sh/) - Learning paths for developers
        - [Dev.to](https://dev.to/) - Developer blog community
        - [GitHub](https://github.com/) - Portfolio & collaboration
        
        ### Communities
        - [r/MachineLearning](https://reddit.com/r/MachineLearning/)
        - [r/Python](https://reddit.com/r/Python/)
        - [Hacker News](https://news.ycombinator.com/) - Tech discussions
        """
    )


# ============================================================================
# PAGE: CONTACT & NEWSLETTER
# ============================================================================

def page_contact():
    """Contact page with form and newsletter signup"""
    st.header("📧 Get In Touch")
    
    st.markdown(
        """
        Have a question, project idea, or just want to chat about AI & Python?
        I'd love to hear from you!
        """
    )
    
    st.markdown("---")
    
    # Contact Form
    st.subheader("Contact Form")
    
    with st.form("contact_form", clear_on_submit=True):
        name = st.text_input("Your Name", placeholder="John Doe")
        email = st.text_input("Your Email", placeholder="john@example.com")
        message = st.text_area("Your Message", placeholder="Tell me what's on your mind...", height=150)
        
        submitted = st.form_submit_button("Send Message", use_container_width=True)
        
        if submitted:
            if name and email and message:
                # Save message locally (optional: integrate with SMTP or email service)
                # For now, just save to a log file
                try:
                    log_entry = f"{datetime.now()} | {name} | {email} | {message}\n"
                    with open("data/message_log.txt", "a", encoding="utf-8") as f:
                        f.write(log_entry)
                    st.success("✅ Message sent! I'll get back to you soon.")
                except Exception as e:
                    st.error(f"Error saving message: {e}")
            else:
                st.error("Please fill in all fields.")
    
    st.markdown("---")
    
    # Newsletter Section
    st.subheader("📬 Join My Newsletter")
    st.markdown("Weekly insights on Python, AI, and Data Science.")
    
    with st.form("newsletter_contact", clear_on_submit=True):
        sub_name = st.text_input("Your Name", placeholder="John Doe", key="sub_name_contact")
        sub_email = st.text_input("Your Email", placeholder="john@example.com", key="sub_email_contact")
        
        sub_submitted = st.form_submit_button("Subscribe", use_container_width=True)
        
        if sub_submitted:
            if sub_name and sub_email:
                if save_subscriber(sub_name, sub_email):
                    st.success("✅ Subscribed! Check your inbox for a welcome email.")
            else:
                st.error("Please enter your name and email.")
    
    st.markdown("---")
    
    # Social Links
    st.subheader("🌐 Follow Me")
    cols = st.columns(len(SOCIAL_LINKS))
    for col, (platform, url) in zip(cols, SOCIAL_LINKS.items()):
        with col:
            st.markdown(f"[**{platform}**]({url})")


# ============================================================================
# MAIN APP LOGIC
# ============================================================================

def main():
    """Main app router"""
    
    # Sidebar navigation
    current_page = render_sidebar_nav()
    st.session_state.current_page = current_page
    
    # Theme toggle in sidebar
    toggle_theme()
    
    # Route to appropriate page
    if current_page == "home":
        page_home()
    elif current_page == "about":
        page_about()
    elif current_page == "skills":
        page_skills()
    elif current_page == "projects":
        page_projects()
    elif current_page == "blog":
        page_blog()
    elif current_page == "ai_lab":
        page_ai_lab()
    elif current_page == "resources":
        page_resources()
    elif current_page == "contact":
        page_contact()
    
    # Footer
    st.markdown("---")
    st.markdown(
        f"""
        <div style='text-align: center; color: gray; font-size: 0.85rem;'>
        © 2025 {PROFILE_NAME}. Built with Streamlit 🚀
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
"""
UI Component Library for Personal Portfolio
Contains reusable UI elements: sidebar, cards, skill bars, themes, etc.
"""

import streamlit as st


# ============================================================================
# CUSTOM CSS & THEME
# ============================================================================

def apply_custom_css(theme: str = "light"):
    """
    Apply custom CSS for modern, clean design with dark/light theme support.
    
    Args:
        theme: "light" or "dark"
    """
    
    if theme == "dark":
        primary_color = "#00D9FF"  # Cyan
        secondary_color = "#6C63FF"  # Indigo
        bg_color = "#0F0F0F"
        text_color = "#E0E0E0"
        card_bg = "#1A1A1A"
        accent = "#FF006E"  # Hot pink
    else:
        primary_color = "#0066CC"  # Blue
        secondary_color = "#6C63FF"  # Indigo
        bg_color = "#FFFFFF"
        text_color = "#1A1A1A"
        card_bg = "#F5F5F5"
        accent = "#FF006E"  # Hot pink
    
    css = f"""
    <style>
        /* Global Styles */
        :root {{
            --primary: {primary_color};
            --secondary: {secondary_color};
            --accent: {accent};
            --bg: {bg_color};
            --text: {text_color};
            --card-bg: {card_bg};
        }}
        
        * {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }}
        
        body {{
            background-color: var(--bg);
            color: var(--text);
        }}
        
        /* Headings */
        h1, h2, h3 {{
            color: var(--text);
            font-weight: 700;
            margin-top: 1.5rem;
        }}
        
        h1 {{
            font-size: 2.5rem;
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        
        /* Cards */
        .st-emotion-cache-1v0mbqq, [data-testid="stVerticalBlock"] > .st-emotion-cache-1jicfl2 {{
            background-color: var(--card-bg);
            border-radius: 12px;
            padding: 1.5rem;
            border: 1px solid rgba(102, 195, 255, 0.1);
            transition: all 0.3s ease;
        }}
        
        /* Buttons */
        .st-emotion-cache-d1d2z8 button {{
            background: linear-gradient(135deg, var(--primary), var(--secondary)) !important;
            color: white !important;
            border: none !important;
            border-radius: 8px !important;
            font-weight: 600;
            padding: 0.75rem 1.5rem !important;
            transition: all 0.3s ease;
        }}
        
        .st-emotion-cache-d1d2z8 button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 16px rgba(102, 195, 255, 0.3);
        }}
        
        /* Inputs */
        input, textarea, select {{
            background-color: var(--card-bg) !important;
            color: var(--text) !important;
            border: 2px solid rgba(102, 195, 255, 0.2) !important;
            border-radius: 8px !important;
        }}
        
        input:focus, textarea:focus, select:focus {{
            border-color: var(--primary) !important;
            box-shadow: 0 0 8px rgba(102, 195, 255, 0.3) !important;
        }}
        
        /* Links */
        a {{
            color: var(--primary);
            text-decoration: none;
            font-weight: 500;
            transition: color 0.2s;
        }}
        
        a:hover {{
            color: var(--secondary);
            text-decoration: underline;
        }}
        
        /* Sidebar */
        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, {card_bg} 0%, rgba(102, 195, 255, 0.05) 100%);
        }}
        
        /* Skill Bars */
        .skill-bar-container {{
            background-color: rgba(102, 195, 255, 0.1);
            height: 8px;
            border-radius: 4px;
            overflow: hidden;
            margin: 0.5rem 0;
        }}
        
        .skill-bar-fill {{
            background: linear-gradient(90deg, var(--primary), var(--secondary));
            height: 100%;
            border-radius: 4px;
            transition: width 0.4s ease;
        }}
        
        /* Success/Error Messages */
        .st-success, .st-error, .st-warning {{
            border-radius: 8px;
            padding: 1rem;
        }}
        
        /* Animations */
        @keyframes fadeIn {{
            from {{
                opacity: 0;
                transform: translateY(10px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        @keyframes slideInLeft {{
            from {{
                opacity: 0;
                transform: translateX(-20px);
            }}
            to {{
                opacity: 1;
                transform: translateX(0);
            }}
        }}
        
        .fade-in {{
            animation: fadeIn 0.5s ease;
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            h1 {{
                font-size: 1.8rem;
            }}
            .st-emotion-cache-d1d2z8 button {{
                width: 100%;
                margin: 0.5rem 0;
            }}
        }}
    </style>
    """
    
    st.markdown(css, unsafe_allow_html=True)


# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

def render_sidebar_nav() -> str:
    """
    Render sidebar navigation with logo, sections, and profile info.
    Returns the current selected page name.
    """
    
    with st.sidebar:
        # Logo / Title
        st.markdown(
            """
            <div style='text-align: center; margin-bottom: 2rem;'>
                <h2 style='margin: 0; font-size: 1.5rem;'>🚀 Portfolio</h2>
            </div>
            """,
            unsafe_allow_html=True,
        )
        
        # Navigation Menu
        st.markdown("### Navigation")
        
        pages = [
            ("🏠 Home", "home"),
            ("👤 About", "about"),
            ("⭐ Skills", "skills"),
            ("🛠️ Projects", "projects"),
            ("📚 Blog", "blog"),
            ("🤖 AI Lab", "ai_lab"),
            ("📖 Resources", "resources"),
            ("📧 Contact", "contact"),
        ]
        
        # Store current page in session
        if "current_page" not in st.session_state:
            st.session_state.current_page = "home"
        
        # Create buttons for each page
        current_page = st.session_state.current_page
        
        for label, page_name in pages:
            if st.button(label, use_container_width=True, key=f"nav_{page_name}"):
                st.session_state.current_page = page_name
                st.rerun()
        
        st.markdown("---")
        
        # Footer info
        st.markdown(
            """
            <div style='text-align: center; font-size: 0.85rem; color: gray;'>
                <p><b>Mansoor Sarookh</b></p>
                <p>BSCS Student</p>
                <p>AI & Data Science Engineer</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    
    return current_page


# ============================================================================
# THEME TOGGLE
# ============================================================================

def toggle_theme():
    """Render theme toggle button in sidebar"""
    
    with st.sidebar:
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🌙 Dark", use_container_width=True, key="theme_dark"):
                st.session_state.theme = "dark"
                st.rerun()
        
        with col2:
            if st.button("☀️ Light", use_container_width=True, key="theme_light"):
                st.session_state.theme = "light"
                st.rerun()


# ============================================================================
# HERO SECTION
# ============================================================================

def render_hero(name: str, title: str, intro: str, avatar: str = None):
    """
    Render hero section with name, title, and intro text.
    
    Args:
        name: Full name
        title: Job title / tagline
        intro: Short introduction text
        avatar: Path to profile image (optional)
    """
    
    st.markdown(
        f"""
        <div style='text-align: center; margin-bottom: 2rem;'>
            <h1 style='font-size: 3rem; margin-bottom: 0.5rem;'>{name}</h1>
            <p style='font-size: 1.3rem; color: #0066CC; font-weight: 600; margin: 0.5rem 0;'>{title}</p>
            <p style='font-size: 1.1rem; margin-top: 1rem; max-width: 600px; margin-left: auto; margin-right: auto;'>{intro}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================================
# CARD COMPONENTS
# ============================================================================

def render_project_card(
    title: str,
    description: str,
    tech: list,
    github: str = "",
    live_demo: str = "",
):
    """
    Render a project showcase card.
    
    Args:
        title: Project title
        description: Short description
        tech: List of technologies used
        github: GitHub repository URL
        live_demo: Live demo URL
    """
    
    with st.container():
        st.markdown(f"### 🔨 {title}")
        st.markdown(description)
        
        # Tech stack badges
        if tech:
            tech_html = " ".join([f'<span style="background: #0066CC; color: white; padding: 0.3rem 0.8rem; border-radius: 20px; font-size: 0.85rem; margin-right: 0.5rem; display: inline-block;">{t}</span>' for t in tech])
            st.markdown(f"**Tech:** {tech_html}", unsafe_allow_html=True)
        
        # Links
        col1, col2 = st.columns(2)
        
        with col1:
            if github:
                st.markdown(f"[GitHub]({github})", unsafe_allow_html=True)
        
        with col2:
            if live_demo:
                st.markdown(f"[Live Demo]({live_demo})", unsafe_allow_html=True)
        
        st.markdown("")  # Spacing


def render_blog_card(
    title: str,
    date: str,
    summary: str,
    categories: list,
    reading_time: int,
    on_click=None,
):
    """
    Render a blog post preview card (clickable).
    
    Args:
        title: Blog post title
        date: Publication date
        summary: Short summary / excerpt
        categories: List of categories
        reading_time: Estimated reading time in minutes
        on_click: Callback function when clicked
    """
    
    with st.container():
        st.markdown(f"### 📖 {title}")
        
        # Meta info
        col1, col2, col3 = st.columns(3)
        with col1:
            st.caption(f"📅 {date}")
        with col2:
            st.caption(f"⏱️ {reading_time} min read")
        with col3:
            if categories:
                cat_str = ", ".join([c.strip() for c in categories])
                st.caption(f"🏷️ {cat_str}")
        
        # Summary
        st.markdown(summary)
        
        # Read more button
        if st.button("Read More →", key=f"blog_{title}"):
            if on_click:
                on_click()
        
        st.markdown("")  # Spacing


# ============================================================================
# SKILL BAR
# ============================================================================

def render_skill_bar(proficiency: int, height: int = 8):
    """
    Render a horizontal skill proficiency bar.
    
    Args:
        proficiency: Proficiency percentage (0-100)
        height: Bar height in pixels
    """
    
    html = f"""
    <div style='width: 100%; height: {height}px; background: rgba(102, 195, 255, 0.1); border-radius: 4px; overflow: hidden; margin: 0.5rem 0;'>
        <div style='width: {proficiency}%; height: 100%; background: linear-gradient(90deg, #0066CC, #6C63FF); border-radius: 4px; transition: width 0.4s ease;'></div>
    </div>
    <p style='text-align: right; font-size: 0.85rem; margin: 0.25rem 0;'>{proficiency}%</p>
    """
    
    st.markdown(html, unsafe_allow_html=True)


# ============================================================================
# METRIC DISPLAY
# ============================================================================

def render_metric_card(label: str, value: str, icon: str = "📊"):
    """
    Render a small metric display card.
    
    Args:
        label: Metric label
        value: Metric value
        icon: Emoji icon
    """
    
    st.markdown(
        f"""
        <div style='text-align: center; padding: 1rem;'>
            <h2 style='font-size: 2rem;'>{icon}</h2>
            <p style='font-size: 1.5rem; font-weight: bold; margin: 0.5rem 0;'>{value}</p>
            <p style='color: gray; font-size: 0.9rem;'>{label}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================================
# ALERT / MESSAGE BOXES
# ============================================================================

def render_success_message(text: str):
    """Render a styled success message"""
    st.success(f"✅ {text}")


def render_error_message(text: str):
    """Render a styled error message"""
    st.error(f"❌ {text}")


def render_info_message(text: str):
    """Render a styled info message"""
    st.info(f"ℹ️ {text}")
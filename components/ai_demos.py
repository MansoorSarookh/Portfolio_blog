"""
AI & Data Science Demo Hub
Interactive demonstrations of chatbot, data visualization, and ML prediction.

Each demo is modular and can be easily extended with new demos.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import json


# ============================================================================
# DEMO 1: RULE-BASED AI CHATBOT
# ============================================================================

def render_chatbot_demo():
    """
    Simple rule-based AI chatbot demo.
    Responds to predefined intents and keywords.
    Can be extended with Hugging Face Inference API.
    """
    
    st.markdown(
        """
        This is a **rule-based chatbot** that understands common queries.
        Type your question and get an instant response!
        
        💡 **Note:** This demo uses simple pattern matching. 
        For production, integrate with [Hugging Face Inference API](https://huggingface.co/inference-api) 
        or OpenAI API (see README for setup instructions).
        """
    )
    
    # Initialize chat history in session state
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # Predefined bot responses (knowledge base)
    CHATBOT_RESPONSES = {
        "hello": "👋 Hi there! How can I help you today?",
        "hi": "👋 Hey! What can I do for you?",
        "what is your name": "🤖 I'm an AI assistant on Mansoor's portfolio. Nice to meet you!",
        "who are you": "🤖 I'm an AI demo showcasing chatbot capabilities. I'm here to answer your questions!",
        "what can you do": "✨ I can answer questions about AI, Python, data science, and Mansoor's projects. Try asking me something!",
        "python": "🐍 Python is awesome! It's a versatile programming language perfect for AI, data science, web dev, and automation.",
        "ai": "🤖 Artificial Intelligence is transforming the world! It powers recommendation systems, chatbots, image recognition, and much more.",
        "data science": "📊 Data Science combines statistics, programming, and domain knowledge to extract insights from data.",
        "machine learning": "🧠 Machine Learning enables computers to learn from data without being explicitly programmed.",
        "streamlit": "🚀 Streamlit is an amazing framework for building data apps in Python. It's perfect for rapid prototyping!",
        "github": "🐙 GitHub is essential for version control and collaboration. Check out Mansoor's projects there!",
        "how are you": "😊 I'm doing great, thanks for asking! How can I help?",
        "bye": "👋 Goodbye! Feel free to visit again!",
        "thanks": "You're welcome! 😊 Feel free to ask more questions.",
    }
    
    # Function to get bot response
    def get_bot_response(user_input: str) -> str:
        """
        Get chatbot response based on user input.
        Implements simple keyword matching.
        
        Args:
            user_input: User message
        
        Returns:
            Bot response string
        """
        user_input_lower = user_input.lower()
        
        # Check for exact or partial matches
        for keyword, response in CHATBOT_RESPONSES.items():
            if keyword in user_input_lower:
                return response
        
        # Default response if no match found
        return "🤔 I'm not sure about that. Try asking me about Python, AI, Data Science, or Streamlit!"
    
    # Chat display area
    st.markdown("### Chat Window")
    
    # Display chat history
    chat_container = st.container(height=400, border=True)
    
    with chat_container:
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(f"**You:** {message['content']}")
            else:
                st.markdown(f"**Bot:** {message['content']}")
    
    # User input
    st.markdown("### Your Message")
    user_input = st.text_input("Type your message:", placeholder="Ask me anything about AI, Python, or Data Science...")
    
    if user_input:
        # Add user message to history
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        
        # Get bot response
        bot_response = get_bot_response(user_input)
        st.session_state.chat_history.append({"role": "assistant", "content": bot_response})
        
        # Rerun to update display
        st.rerun()
    
    # Clear chat button
    if st.button("Clear Chat History", key="clear_chat"):
        st.session_state.chat_history = []
        st.rerun()
    
    st.markdown("---")
    st.markdown(
        """
        ### 🚀 Next Steps to Enhance This Demo:
        
        1. **Connect Hugging Face Inference API** for LLM responses
        2. **Add sentiment analysis** to detect user emotions
        3. **Save chat history** to database
        4. **Implement RAG** (Retrieval-Augmented Generation) for your blog posts
        5. **Add voice input/output** using text-to-speech
        """
    )


# ============================================================================
# DEMO 2: INTERACTIVE DATA VISUALIZATION
# ============================================================================

def render_data_viz_demo():
    """
    Interactive data visualization demo.
    Load sample CSV, explore with Plotly charts, and filter data dynamically.
    """
    
    st.markdown(
        """
        Explore interactive data visualizations!
        This demo loads sample data and allows you to create custom charts.
        """
    )
    
    # Load or create sample data
    @st.cache_data
    def load_sample_data():
        """Load sample data for visualization demo"""
        # Create sample data
        data = {
            "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
            "Python_Projects": [3, 5, 7, 6, 9, 11, 13, 12, 15, 16, 18, 20],
            "AI_Projects": [1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 15, 17],
            "Learning_Hours": [20, 25, 30, 28, 35, 40, 42, 38, 45, 50, 55, 60],
            "Blog_Posts": [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 6],
        }
        return pd.DataFrame(data)
    
    df = load_sample_data()
    
    # Data exploration section
    st.subheader("📊 Sample Dataset Overview")
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Chart type selector
    chart_type = st.selectbox(
        "Choose chart type:",
        ["Line Chart", "Bar Chart", "Area Chart", "Scatter Plot"],
        key="chart_type_selector",
    )
    
    # Metrics columns selector
    metrics = st.multiselect(
        "Select metrics to display:",
        options=["Python_Projects", "AI_Projects", "Learning_Hours", "Blog_Posts"],
        default=["Python_Projects", "AI_Projects"],
        key="metrics_selector",
    )
    
    if metrics:
        st.markdown("---")
        st.subheader("📈 Visualization")
        
        # Create appropriate chart based on selection
        if chart_type == "Line Chart":
            fig = px.line(
                df,
                x="Month",
                y=metrics,
                markers=True,
                title="Monthly Progress Tracking",
                labels={"value": "Count", "variable": "Metric"},
            )
        
        elif chart_type == "Bar Chart":
            fig = px.bar(
                df,
                x="Month",
                y=metrics,
                title="Monthly Progress (Bar Chart)",
                labels={"value": "Count", "variable": "Metric"},
                barmode="group",
            )
        
        elif chart_type == "Area Chart":
            fig = px.area(
                df,
                x="Month",
                y=metrics,
                title="Monthly Progress (Stacked Area)",
                labels={"value": "Count", "variable": "Metric"},
            )
        
        elif chart_type == "Scatter Plot":
            fig = px.scatter(
                df,
                x="Learning_Hours",
                y="AI_Projects",
                size="Blog_Posts",
                hover_data=["Month"],
                title="Relationship between Learning Hours and AI Projects",
            )
        
        # Customize layout
        fig.update_layout(
            hovermode="x unified",
            template="plotly_dark" if st.session_state.theme == "dark" else "plotly",
            height=500,
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Statistics
    st.subheader("📊 Summary Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Projects", len(df) * 2)
    
    with col2:
        st.metric("Total Learning Hours", int(df["Learning_Hours"].sum()))
    
    with col3:
        st.metric("Blog Posts", int(df["Blog_Posts"].sum()))
    
    with col4:
        st.metric("Avg Monthly Growth", f"{df['Python_Projects'].mean():.1f}")
    
    st.markdown("---")
    st.markdown(
        """
        ### 🚀 Next Steps:
        
        1. **Connect to live data sources** (APIs, databases)
        2. **Add data filtering** by date ranges
        3. **Export visualizations** to PNG/PDF
        4. **Build dashboards** with Streamlit Dashboards
        5. **Add real-time updates** with WebSockets
        """
    )


# ============================================================================
# DEMO 3: MACHINE LEARNING PREDICTION
# ============================================================================

def render_ml_prediction_demo():
    """
    ML prediction demo using Iris dataset and scikit-learn.
    Demonstrates feature input, model training, and prediction.
    
    HOW TO EXTEND:
    1. Replace iris dataset with your own data
    2. Change model to your preferred algorithm (SVM, Neural Networks, etc.)
    3. Add feature importance visualization
    4. Save trained model and load from pickle file
    """
    
    st.markdown(
        """
        **Machine Learning Prediction Demo**
        
        This demo trains a Random Forest classifier on the Iris dataset 
        and makes predictions based on your input features.
        """
    )
    
    # ===== TRAINING SETUP =====
    @st.cache_resource
    def train_model():
        """
        Train ML model on Iris dataset.
        This runs once and is cached for performance.
        """
        
        # Load data
        iris = load_iris()
        X = iris.data
        y = iris.target
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train model
        # ===== REPLACE WITH YOUR MODEL HERE =====
        model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=10,
            min_samples_split=5,
        )
        model.fit(X_train_scaled, y_train)
        
        # Calculate accuracy
        accuracy = model.score(X_test_scaled, y_test)
        
        return model, scaler, accuracy, iris
    
    # Load model
    model, scaler, accuracy, iris = train_model()
    
    # Show model info
    st.subheader("📚 Model Information")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Model", "Random Forest")
    
    with col2:
        st.metric("Accuracy", f"{accuracy:.2%}")
    
    with col3:
        st.metric("Features", len(iris.feature_names))
    
    st.markdown("---")
    
    # ===== FEATURE INPUT SECTION =====
    st.subheader("🎯 Make a Prediction")
    
    st.markdown("Enter feature values to get a prediction:")
    
    # Get feature names
    feature_names = iris.feature_names
    
    # Input sliders for each feature
    features = []
    cols = st.columns(2)
    
    for idx, feature_name in enumerate(feature_names):
        with cols[idx % 2]:
            # Determine range from training data
            min_val = iris.data[:, idx].min()
            max_val = iris.data[:, idx].max()
            
            value = st.slider(
                f"{feature_name}",
                min_value=float(min_val),
                max_value=float(max_val),
                value=float((min_val + max_val) / 2),
                step=0.1,
                key=f"feature_{idx}",
            )
            features.append(value)
    
    st.markdown("---")
    
    # ===== MAKE PREDICTION =====
    if st.button("🔮 Predict", use_container_width=True, key="predict_btn"):
        # Prepare features
        features_array = np.array(features).reshape(1, -1)
        features_scaled = scaler.transform(features_array)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        probabilities = model.predict_proba(features_scaled)[0]
        
        # Get class name
        class_name = iris.target_names[prediction]
        confidence = probabilities[prediction]
        
        # Display results
        st.markdown("---")
        st.subheader("🎯 Prediction Result")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.success(f"✅ Predicted Class: **{class_name}**")
            st.metric("Confidence", f"{confidence:.2%}")
        
        with col2:
            # Show all probabilities
            prob_data = pd.DataFrame({
                "Class": iris.target_names,
                "Probability": probabilities,
            })
            
            fig = px.bar(
                prob_data,
                x="Class",
                y="Probability",
                title="Prediction Probabilities",
                labels={"Probability": "Confidence"},
                color="Probability",
                color_continuous_scale="Viridis",
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Feature importance
    st.subheader("📊 Feature Importance")
    
    importance_data = pd.DataFrame({
        "Feature": feature_names,
        "Importance": model.feature_importances_,
    }).sort_values("Importance", ascending=False)
    
    fig = px.bar(
        importance_data,
        x="Feature",
        y="Importance",
        title="Feature Importance in Predictions",
        color="Importance",
        color_continuous_scale="Blues",
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.markdown(
        """
        ### 🚀 How to Extend This Demo:
        
        **Step 1: Load Your Data**
        ```python
        df = pd.read_csv("your_data.csv")
        X = df[['feature1', 'feature2', ...]]
        y = df['target_column']
        ```
        
        **Step 2: Train Your Model**
        ```python
        model = YourModel()  # Use your preferred ML algorithm
        model.fit(X_train, y_train)
        ```
        
        **Step 3: Use for Prediction**
        ```python
        prediction = model.predict(user_input)
        ```
        
        ### Popular Models to Try:
        - 🎯 Logistic Regression (classification)
        - 🌳 Decision Trees / Random Forest
        - 🧠 Neural Networks (scikit-learn MLPClassifier)
        - 🎪 SVM (Support Vector Machine)
        - 📈 Gradient Boosting (XGBoost, LightGBM)
        """
    )


# ============================================================================
# HELPER FUNCTION: ADD NEW DEMO
# ============================================================================

def add_custom_demo(demo_name: str, demo_function):
    """
    Template for adding new demos to the AI Lab.
    
    Usage:
        def my_custom_demo():
            st.write("My custom demo!")
        
        add_custom_demo("My Custom Demo", my_custom_demo)
    
    Args:
        demo_name: Display name for the demo
        demo_function: Callable that renders the demo
    """
    # This is typically handled in app.py by adding new tabs
    # This function is here as documentation for extending the lab
    pass
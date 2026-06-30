import streamlit as st
import pandas as pd
import asyncio
import io
import csv
from google.antigravity import Agent, LocalAgentConfig

# Set page layout and config
st.set_page_config(
    page_title="Customer Sentiment & Operations Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Styling: Custom CSS with sleek dark theme accents, gradient headers, and glassmorphism cards
st.markdown("""
<style>
    /* Main container styling */
    .main {
        background: #0e1117;
        color: #ffffff;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Header card with gradient background */
    .hero-container {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        padding: 2.5rem;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
        margin-bottom: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
    }
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-size: 1.2rem;
        color: #d1d5db;
        font-weight: 400;
    }
    
    /* Glassmorphism cards for content */
    .content-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
    }
    
    /* Custom button styling */
    div.stButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%) !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
        padding: 0.6rem 2rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2) !important;
        width: 100%;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%) !important;
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.35) !important;
    }
</style>
""", unsafe_allow_html=True)

# Helper function to run the async agent chat
async def run_analysis(reviews_text):
    prompt = f"""
You are an automated Business Intelligence and Operations Agent. Your purpose is to analyze raw customer feedback data, categorize operational issues, and generate actionable insights for the executive management team.

Here is the customer feedback data:
{reviews_text}

Instructions:
1. Categorization: Read each piece of feedback and assign it to one of the following core business categories: [Shipping & Logistics, Product Quality, Customer Service, Website/App Experience, Pricing].
2. Sentiment Analysis: Classify the tone of each review as Positive, Neutral, or Negative.
3. Bottleneck Identification: Flag any specific recurring issues (e.g., "delayed shipping to the East Coast," "broken zippers," "website cart crashing").
4. Actionable Insights: Based on the data, generate 2-3 strategic recommendations for management to improve operations and increase customer retention.

Output Format:
Return the final analysis strictly in the following structured format:

[Executive Summary]
A 2-sentence overview of the current customer sentiment and main operational challenges.

[Categorized Data Breakdown]
Category Name: (Number of tickets) - (Primary issue identified)

[Critical Operational Bottlenecks]
Detail the most urgent issues costing the business money or reputation.

[Strategic Recommendations]
(Recommendation 1)
(Recommendation 2)
"""
    config = LocalAgentConfig()
    async with Agent(config) as agent:
        response = await agent.chat(prompt)
        return await response.text()

# Render Header / Hero Section
st.markdown("""
<div class="hero-container">
    <div class="hero-title">📊 Customer Sentiment & Operations Tracker</div>
    <div class="hero-subtitle">Leverage AI to analyze feedback, identify bottlenecks, and drive operational excellence in real-time.</div>
</div>
""", unsafe_allow_html=True)

# Main layout split into two columns
col1, col2 = st.columns([1, 2])

with col1:
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.subheader("📥 Data Source")
    
    # File Uploader
    uploaded_file = st.file_uploader(
        "Upload Customer Reviews (CSV)", 
        type=["csv"], 
        help="Provide a CSV file containing 'Review_ID' and 'Customer_Review' columns."
    )
    
    st.markdown("---")
    
    # Option to use Mock Data if no file uploaded
    use_mock_data = st.checkbox("Use Mock Feedback Data", value=True if uploaded_file is None else False)
    
    # Read the data based on user input
    df = None
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("File uploaded successfully!")
        except Exception as e:
            st.error(f"Error reading file: {e}")
    elif use_mock_data:
        # Define mock reviews matching initial dataset
        mock_data = {
            "Review_ID": [101, 102, 103, 104, 105, 106, 107, 108],
            "Customer_Review": [
                "The new shirt I bought is great, but it took three weeks to arrive. The shipping to the East Coast is way too slow.",
                "I love the design of the jacket, but the zipper broke after wearing it twice. Not great quality.",
                "Customer service was incredibly helpful when I needed to process a return. Great experience!",
                "Every time I try to add an item to my cart on the mobile app, it crashes. I gave up and bought it somewhere else.",
                "The prices are getting a little too high for basic t-shirts. I might start shopping elsewhere.",
                "My package arrived damaged. The box was crushed and the item inside was bent.",
                "I had a question about sizing and the live chat agent ignored me for 20 minutes before disconnecting.",
                "The shoes fit perfectly! However, the tracking link never updated so I didn't know when they were coming."
            ]
        }
        df = pd.DataFrame(mock_data)
        st.info("Using mock feedback data for demonstration.")
        
    if df is not None:
        st.markdown(f"**Loaded Tickets:** `{len(df)}` reviews detected.")
        with st.expander("👀 View Loaded Feedback"):
            st.dataframe(df, use_container_width=True)
            
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Trigger Button
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    generate_clicked = st.button("🚀 Generate Intelligence Report")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.subheader("💡 Intelligence Report Output")
    
    if generate_clicked:
        if df is None or df.empty:
            st.warning("Please upload a CSV file or check 'Use Mock Feedback Data' to proceed.")
        else:
            # Format the reviews for the AI agent prompt
            reviews_list = []
            for _, row in df.iterrows():
                r_id = row.get("Review_ID", "N/A")
                review = row.get("Customer_Review", "")
                reviews_list.append(f"Review ID: {r_id}\nFeedback: {review}\n")
            reviews_text = "\n---\n".join(reviews_list)
            
            # Run analysis with loading spinner
            with st.spinner("Analyzing feedback data & generating report..."):
                try:
                    # Setup event loop for async runtime compatibility
                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)
                    report_text = loop.run_until_complete(run_analysis(reviews_text))
                    
                    # Display success message
                    st.success("Analysis complete! Executive operations report generated below.")
                    
                    # Render the report text beautifully inside a card
                    st.markdown('<div class="content-card">', unsafe_allow_html=True)
                    st.markdown(report_text)
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                except Exception as e:
                    st.error(f"Failed to generate report: {e}")
                    st.info("Ensure that the google-antigravity environment variables are correctly configured.")
    else:
        st.info("Upload your dataset or choose the mock option, then click **Generate Intelligence Report** to view insights.")

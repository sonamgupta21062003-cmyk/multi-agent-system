import os
import streamlit as st

# Load API keys from Streamlit Cloud Secrets
for key in ["GOOGLE_API_KEY", "Tavily_API_KEY"]:
    if key in st.secrets:
        os.environ[key] = st.secrets[key]

# Import pipeline only after loading secrets
from pipeline import run_research_pipeline

# Page Config
st.set_page_config(
    page_title="S.G.'s Multi-Agent Research Assistant",
    page_icon="🔍",
    layout="wide"
)

# Title
st.title("🔍 S.G.'s Multi-Agent Research Assistant")
st.markdown(
    """
    Enter any topic and let the AI Research Team:
    
    ✅ Search the Web  
    ✅ Scrape Relevant Sources  
    ✅ Write Research Report  
    ✅ Critique the Report  
    """
)

# Input
topic = st.text_input(
    "Enter Research Topic",
    placeholder="Example: Future of AI Agents"
)

# Button
if st.button("Start Research", type="primary"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")
        st.stop()

    with st.spinner("Research Agents are working..."):

        result = run_research_pipeline(topic)

    st.success("Research Completed!")

    # Search Results
    with st.expander("🔎 Search Results", expanded=False):
        st.write(result["search_results"])

    # Scraped Content
    with st.expander("📄 Scraped Content", expanded=False):
        st.write(result["scraped_content"])

    # Final Report
    st.subheader("📝 Final Research Report")
    st.markdown(result["report"])

    # Critic Feedback
    st.subheader("🧠 Critic Feedback")
    st.markdown(result["feedback"])

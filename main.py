"""
CivicMindAI - Main Streamlit Application
Next-generation civic intelligence assistant for Chennai
Powered by RAG • KAG • CAG • AutoML • Federated Learning
"""

import streamlit as st
import time
import json
from datetime import datetime

# Import modules
from agent_controller import AgentController

# Configure Streamlit page
st.set_page_config(
    page_title="CivicMindAI - Chennai Civic Assistant",
    page_icon="🏛️",
    layout="wide"
)

# Initialize session state
if 'controller' not in st.session_state:
    st.session_state.controller = AgentController()
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'query_count' not in st.session_state:
    st.session_state.query_count = 0

# Custom CSS for professional look
st.markdown("""
<style>
.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 2rem 1rem;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
}
.query-types {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin: 1rem 0;
}
.query-type-chip {
    background: #f0f2f6;
    padding: 5px 12px;
    border-radius: 15px;
    font-size: 0.85em;
    color: #333;
}
.confidence-bar {
    background: linear-gradient(90deg, #28a745 0%, #17a2b8 50%, #6f42c1 100%);
    height: 8px;
    border-radius: 4px;
    margin: 5px 0;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🏛️ CivicMindAI</h1>
    <h3>Chennai's Next-Gen AI Civic Assistant</h3>
    <p>🧠 RAG • KAG • CAG • AutoML • Federated Learning</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.header("🛠️ Control Panel")

# Demo query selector
demo_queries = [
    "Garbage collection delayed for 3 days in my street",
    "Which department handles streetlight complaints?",
    "How to get birth certificate online?",
    "Report mosquito breeding in my area",
    "Who is ward officer for Ward 110?",
    "Lost property tax receipt - need duplicate",
    "Sewage overflow in front of my house",
    "How to apply for new water connection?",
    "Pay water bill online",
    "Rainwater harvesting approval process",
    "Frequent power cuts - whom to contact?",
    "All emergency helpline numbers",
    "Current Chennai Corporation tenders",
    "Trade license renewal process",
    "Track grievance from civic app",
    "Smart City projects in my ward",
    "Government rainwater harvesting subsidy scheme",
    "Register pet with Chennai Corporation",
    "Penalty for dumping garbage in public",
    "All solid waste management departments"
]

selected_demo = st.sidebar.selectbox("🎯 Try Demo Queries:", [""] + demo_queries)

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.session_state.query_count = 0
    st.rerun()

st.sidebar.metric("📊 Queries Processed", st.session_state.query_count)

st.sidebar.markdown("""
### 🏙️ Service Categories
- 🗑️ **Waste Management**
- 💧 **Water Supply**
- 💡 **Electricity**
- 🏗️ **Roads & Infrastructure**
- 🏠 **Property Tax**
- 🚓 **Emergency Services**
- 🧾 **Citizen Schemes**
- 🏛️ **Legal/Civic Info**
""")

# Query types display
query_types = ["Complaint", "Information", "Scheme Query", "Feedback", "Policy", "Emergency"]
st.markdown("### 🎯 Query Types")
type_chips = "".join([f'<span class="query-type-chip">{qtype}</span>' for qtype in query_types])
st.markdown(f'<div class="query-types">{type_chips}</div>', unsafe_allow_html=True)

# Chat interface
st.header("💬 Chat Interface")

def render_message(message):
    if message["role"] == "user":
        st.markdown(f"""
        <div style="background: #e3f2fd; padding: 1rem; border-radius: 10px; margin: 0.5rem 0;">
            <strong>👤 You:</strong><br>{message["content"]}
        </div>
        """, unsafe_allow_html=True)
    else:
        response_data = json.loads(message["content"]) if isinstance(message["content"], str) and message["content"].startswith("{") else {"response_text": message["content"]}
        
        query_type = response_data.get("query_type", "Information")
        department = response_data.get("department", "General")
        info = response_data.get("retrieved_info", response_data.get("response_text", ""))
        action = response_data.get("suggested_action", "Follow standard procedure")
        contact = response_data.get("contact", "Call 1913 for general complaints")
        confidence = response_data.get("confidence", 85)
        source = response_data.get("source", "RAG + KAG + CAG")
        
        st.markdown(f"""
        <div style="background: #f8f9fa; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 4px solid #667eea;">
            <strong>🤖 CivicMindAI:</strong><br><br>
            <strong>🏙️ Query Type:</strong> {query_type}<br>
            <strong>🧩 Relevant Department:</strong> {department}<br>
            <strong>📖 Retrieved Info:</strong> {info}<br>
            <strong>⚙️ Suggested Action:</strong> {action}<br>
            <strong>📞 Contact/Helpline:</strong> {contact}<br>
            <strong>🔁 Source/Confidence:</strong> {source} ({confidence}%)
            <div class="confidence-bar" style="width: {confidence}%;"></div>
        </div>
        """, unsafe_allow_html=True)

# Display messages
for message in st.session_state.messages:
    render_message(message)

# Input handling
query = st.text_input("🔍 Ask about Chennai civic services...", value=selected_demo if selected_demo else "")

if query and (not st.session_state.messages or st.session_state.messages[-1]["content"] != query):
    # Add user message
    user_message = {"role": "user", "content": query, "timestamp": datetime.now().isoformat()}
    st.session_state.messages.append(user_message)
    
    # Process query
    with st.spinner("🧠 CivicMindAI is processing your query..."):
        response = st.session_state.controller.route_query(query)
        
        # Add bot response
        bot_message = {"role": "assistant", "content": json.dumps(response), "timestamp": datetime.now().isoformat()}
        st.session_state.messages.append(bot_message)
        st.session_state.query_count += 1
        
        # Show processing summary
        st.success(f"🧠 Model used {response.get('source', 'RAG + KAG + CAG')} hybrid reasoning (Confidence: {response.get('confidence', 85)}%)")
        
    st.rerun()

# Welcome message
if len(st.session_state.messages) == 0:
    st.info("""
    👋 **Welcome to CivicMindAI!**
    
    I'm your AI-powered Chennai civic assistant. I use advanced RAG, KAG, and CAG technologies 
    to help you with:
    
    - 🗑️ Waste management issues
    - 💧 Water supply problems  
    - 💡 Electricity complaints
    - 🏗️ Road infrastructure
    - 🏠 Property tax queries
    - 🚓 Emergency services
    - 🧾 Government schemes
    
    Try asking: "Garbage hasn't been collected for 3 days" or select a demo query from the sidebar!
    """)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit • Powered by Advanced AI • For Chennai Citizens")
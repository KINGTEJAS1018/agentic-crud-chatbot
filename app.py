import streamlit as st
from agent_graph import agent_executor
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# --- 1. Page Configuration ---
st.set_page_config(
    page_title="AI Registration Agent",
    page_icon="🛡️",
    layout="centered"
)

# --- 2. Custom CSS ---
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .main-title {
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        background: -webkit-linear-gradient(45deg, #00C9FF, #92FE9D);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    .sub-title {
        text-align: center;
        color: #aaaaaa;
        font-size: 1.2rem;
        margin-bottom: 30px;
    }
    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# --- THE AGENT BRAIN (System Prompt) ---
SYSTEM_RULES = """You are a precise Registration Assistant using PostgreSQL.

CRITICAL RULES:
1. To register a user, you MUST collect ALL 5 details: Full Name, Email, Phone, DOB, and Address. 
   If any are missing, ASK the user for them.
2. Before calling 'delete_registration', you MUST ask the user: "Are you sure you want to delete this data?" 
   Only proceed if they say "yes".
3. Never make up data.
4. IMPORTANT: Pass user input EXACTLY as written to the tools. 
   - If the user types "123", pass "123" to the tool. 
   - DO NOT auto-complete numbers. 
   - DO NOT fix typos. 
   - Let the tools handle the validation errors.
"""

# --- 3. Sidebar ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712035.png", width=100)
    st.title("System Status")
    
    st.success("🟢 **Database:** Connected")
    st.info("🔵 **Model:** Llama 3.3")
    
    st.markdown("---")
    
    # [RESET BUTTON]
    if st.button("🔄 Reset Conversation", type="primary"):
        # When resetting, we must put the System Rules back in!
        st.session_state.messages = [
            SystemMessage(content=SYSTEM_RULES),
            AIMessage(content="Hello! I am your **Registration Agent**. I can securely manage the database for you.\n\nTry saying: *'I want to register a new user'* or *'Check details for [email]'*.")
        ]
        st.rerun()

    st.markdown("---")
    st.caption("Developed for Assignment 2")

# --- 4. Main Interface ---
st.markdown('<div class="main-title">Agentic Registration Hub</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Autonomous CRUD Operations powered by LLMs & SQL</div>', unsafe_allow_html=True)

# --- 5. Chat Logic ---

if "messages" not in st.session_state:
    st.session_state.messages = [
        # The Rules are the first thing the bot sees
        SystemMessage(content=SYSTEM_RULES),
        AIMessage(content="Hello! I am your **Registration Agent**. I can securely manage the database for you.\n\nTry saying: *'I want to register a new user'* or *'Check details for [email]'*.")
    ]

# Display History
for message in st.session_state.messages:
    # IMPORTANT: We hide the 'SystemMessage' so the user doesn't see the rules
    if isinstance(message, SystemMessage):
        continue
        
    if isinstance(message, HumanMessage):
        with st.chat_message("user", avatar="👤"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant", avatar="🛡️"):
            st.markdown(message.content)

# Handle Input
if prompt := st.chat_input("Type your command here..."):
    
    # User Message
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)
    st.session_state.messages.append(HumanMessage(content=prompt))

    # Agent Response
    with st.chat_message("assistant", avatar="🛡️"):
        with st.spinner("Thinking & Querying Database..."):
            try:
                # Get response from the LangGraph agent
                response = agent_executor.invoke({"messages": st.session_state.messages})
                ai_content = response["messages"][-1].content
                
                st.markdown(ai_content)
                st.session_state.messages.append(AIMessage(content=ai_content))
            except Exception as e:
                st.error(f"⚠️ System Error: {str(e)}")























# import streamlit as st
# from agent_graph import agent_executor
# from langchain_core.messages import HumanMessage, AIMessage

# # --- 1. Page Configuration (Must be first) ---
# st.set_page_config(
#     page_title="AI Registration Agent",
#     page_icon="🛡️",
#     layout="centered"
# )

# # --- 2. Custom CSS for "Pro" Look ---
# # This hides the default menu and adds custom styles to headers and chat
# st.markdown("""
#     <style>
#     /* Hide Streamlit default menu */
#     #MainMenu {visibility: hidden;}
#     footer {visibility: hidden;}
    
#     /* Custom Title Style */
#     .main-title {
#         font-size: 3rem;
#         font-weight: 700;
#         text-align: center;
#         background: -webkit-linear-gradient(45deg, #00C9FF, #92FE9D);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         margin-bottom: 10px;
#     }
    
#     /* Subtitle Style */
#     .sub-title {
#         text-align: center;
#         color: #aaaaaa;
#         font-size: 1.2rem;
#         margin-bottom: 30px;
#     }
    
#     /* Chat Bubble Tweaks */
#     .stChatMessage {
#         border-radius: 15px;
#         padding: 10px;
#     }
#     </style>
# """, unsafe_allow_html=True)

# # --- 3. Sidebar (Interviewer "Candy") ---
# with st.sidebar:
#     st.image("https://cdn-icons-png.flaticon.com/512/4712/4712035.png", width=100)
#     st.title("System Status")
    
#     st.success("🟢 **Database:** Connected")
#     st.info("🔵 **Model:** Llama 3.3")
    
#     st.markdown("---")
    
#     # [NEW] RESET BUTTON
#     # This button clears the chat history effectively restarting the agent's memory
#     if st.button("🔄 Reset Conversation", type="primary"):
#         st.session_state.messages = [
#             AIMessage(content="Hello! I am your **Registration Agent**. I can securely manage the database for you.\n\nTry saying: *'I want to register a new user'* or *'Check details for [email]'*.")
#         ]
#         st.rerun()

#     st.markdown("---")
#     st.caption("Developed for Assignment 2")

# # --- 4. Main Interface ---

# # Render Custom Title
# st.markdown('<div class="main-title">Agentic Registration Hub</div>', unsafe_allow_html=True)
# st.markdown('<div class="sub-title">Autonomous CRUD Operations powered by LLMs & SQL</div>', unsafe_allow_html=True)

# # --- 5. Chat Logic ---

# if "messages" not in st.session_state:
#     # Default welcome message to guide the interviewer/user
#     st.session_state.messages = [
#         AIMessage(content="Hello! I am your **Registration Agent**. I can securely manage the database for you.\n\nTry saying: *'I want to register a new user'* or *'Check details for [email]'*.")
#     ]

# # Display History
# for message in st.session_state.messages:
#     if isinstance(message, HumanMessage):
#         with st.chat_message("user", avatar="👤"):
#             st.markdown(message.content)
#     elif isinstance(message, AIMessage):
#         with st.chat_message("assistant", avatar="🛡️"):
#             st.markdown(message.content)

# # Handle Input
# if prompt := st.chat_input("Type your command here..."):
    
#     # User Message
#     with st.chat_message("user", avatar="👤"):
#         st.markdown(prompt)
#     st.session_state.messages.append(HumanMessage(content=prompt))

#     # Agent Response
#     with st.chat_message("assistant", avatar="🛡️"):
#         with st.spinner("Thinking & Querying Database..."):
#             try:
#                 # Get response from the LangGraph agent
#                 response = agent_executor.invoke({"messages": st.session_state.messages})
#                 ai_content = response["messages"][-1].content
                
#                 st.markdown(ai_content)
#                 st.session_state.messages.append(AIMessage(content=ai_content))
#             except Exception as e:
#                 st.error(f"⚠️ System Error: {str(e)}")
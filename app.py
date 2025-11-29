# In app.py
import json
import streamlit as st
from streamlit_chat import message
from langchain_core.messages import HumanMessage, AIMessage
from graph.agent_graph import agent_graph
import uuid
import pandas as pd

# --- Streamlit Configuration ---
st.set_page_config(
    page_title="Multi-Agent Chat",
    page_icon=":speech_balloon:",
    layout="wide",
)

# --- Custom CSS ---
st.markdown(
    """
    <style>
    .stChatMessage {
        border-radius: 10px;
        padding: 10px 15px;
        margin-bottom: 10px;
        font-size: 16px;
        line-height: 1.4;
        overflow-wrap: break-word;
    }
    .stChatMessage[data-from="user"] {
        background-color: #e6f7ff;
        color: #000;
        text-align: right;
        margin-left: 20%;
    }
    .stChatMessage[data-from="ai"] {
        background-color: #f0f0f0;
        color: #000;
        margin-right: 20%;
    }
    .stTextInput > div > div > input {
        border-radius: 5px;
        padding: 10px;
        font-size: 16px;
    }
    @keyframes typing {
        from { width: 0 }
        to { width: 100% }
    }
    .typing-indicator {
        display: inline-block;
        animation: typing 1s steps(5, end) infinite;
        overflow: hidden;
        border-right: .05em solid orange;
        white-space: nowrap;
        margin-left: 5px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Initialize Session State for Conversations ---
if "conversations" not in st.session_state:
    st.session_state.conversations = {}

if "current_conversation_id" not in st.session_state:
    st.session_state.current_conversation_id = None

if "rerun_flag" not in st.session_state:
    st.session_state.rerun_flag = False

def start_new_conversation():
    conversation_id = str(uuid.uuid4())
    st.session_state.conversations[conversation_id] = []
    st.session_state.current_conversation_id = conversation_id
    st.session_state.rerun_flag = not st.session_state.rerun_flag # Toggle the flag

# --- Sidebar for Conversation Management ---
with st.sidebar:
    st.title("Conversations")

    if st.button("Start New Conversation"):
        start_new_conversation()

    st.subheader("Existing Conversations")
    for convo_id in st.session_state.conversations.keys():
        convo_index = list(st.session_state.conversations.keys()).index(convo_id) + 1
        if st.button(f"Conversation {convo_index}", key=f"convo_button_{convo_id}"):
            st.session_state.current_conversation_id = convo_id
            st.session_state.rerun_flag = not st.session_state.rerun_flag # Toggle the flag

# --- Main Chat Interface ---
st.title("Multi-Agent Chat")

if st.session_state.current_conversation_id:
    convo_index = list(st.session_state.conversations.keys()).index(st.session_state.current_conversation_id) + 1
    st.subheader(f"Conversation {convo_index}")

    # Display messages and visualizations from the conversation history
    if st.session_state.current_conversation_id in st.session_state.conversations:
        for i, item in enumerate(st.session_state.conversations[st.session_state.current_conversation_id]):
            if isinstance(item, dict) and "is_visualization" in item:
                st.subheader(item.get("title", "Visualization"))
                if item.get("type") == "table":
                    st.dataframe(pd.DataFrame(item["data"]))
                elif item.get("fig"):
                    st.pyplot(item["fig"])
                if item.get("explanation"):
                    st.write(item["explanation"])
            else:
                is_user = item.get("is_user", False)
                message(item["content"], is_user=is_user, key=f"{st.session_state.current_conversation_id}_{i}")

    # Handle new user input
    if prompt := st.chat_input("Send a message"):
        current_convo_id = st.session_state.current_conversation_id
        st.session_state.conversations[current_convo_id].append({"content": prompt, "is_user": True})
        message(prompt, is_user=True)

        message_history = []
        for msg_data in st.session_state.conversations[current_convo_id][:-1]:
            if isinstance(msg_data, dict) and "is_visualization" not in msg_data:
                if msg_data.get("is_user"):
                    message_history.append(HumanMessage(content=msg_data["content"]))
                else:
                    message_history.append(AIMessage(content=msg_data["content"]))
            elif isinstance(msg_data, str): # Handle cases where messages might be just strings
                 message_history.append(AIMessage(content=msg_data)) # Assuming AI if it's a string
        message_history.append(HumanMessage(content=prompt))

        with st.spinner("Thinking..."):
            config = {"configurable": {"thread_id": current_convo_id}, "recursion_limit": 100}
            try:
                response = agent_graph.invoke({"messages": message_history}, config=config)
                ai_response = response['messages'][-1]

                if isinstance(ai_response, AIMessage) and ai_response.tool_calls:
                    for tool_call in ai_response.tool_calls:
                        if tool_call["name"] == "visualize_data":
                            try:
                                tool_args = json.loads(tool_call["args"])
                                # The visualize_data tool will handle the rerun trigger
                                pass
                            except Exception as e:
                                st.error(f"Error preparing visualization: {e}")
                        else:
                            st.session_state.conversations[current_convo_id].append({"content": ai_response.content, "is_user": False})
                            message(ai_response.content)
                elif isinstance(ai_response, AIMessage):
                    st.session_state.conversations[current_convo_id].append({"content": ai_response.content, "is_user": False})
                    message(ai_response.content)
                else:
                     st.session_state.conversations[current_convo_id].append({"content": str(ai_response), "is_user": False})
                     message(str(ai_response))

            except Exception as e:
                st.error(f"An error occurred: {e}")
                st.session_state.conversations[current_convo_id].append({"content": f"Error: {e}", "is_user": False})
                message(f"Error: {e}")
else:
    st.info("Start a new conversation from the sidebar to begin.")
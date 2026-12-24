import streamlit as st
from datetime import datetime
from chatbot import generate_reply, check_ollama_connection
from conversation_manager import (
    create_conversation, list_conversations, load_conversation,
    save_conversation, delete_conversation, make_title
)

st.set_page_config(page_title="Local AI Chatbot", page_icon="💬", layout="wide")

if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = None
if "messages" not in st.session_state:
    st.session_state.messages = []

def start_new_chat():
    chat = create_conversation()
    st.session_state.active_chat_id = chat["id"]
    st.session_state.messages = chat["messages"]

def open_chat(chat_id):
    chat = load_conversation(chat_id)
    if chat:
        st.session_state.active_chat_id = chat_id
        st.session_state.messages = chat["messages"]

st.title("💬 Local AI Chatbot")
st.caption("A private chatbot powered locally by Ollama and Qwen3:0.6b.")

with st.sidebar:
    st.header("Conversations")
    if st.button("＋ New Chat", use_container_width=True):
        start_new_chat()
        st.rerun()

    st.divider()
    chats = list_conversations()
    if not chats:
        st.caption("No saved conversations yet.")
    for chat in chats:
        label = chat.get("title") or "New conversation"
        if st.button(label[:38], key=f"open_{chat['id']}", use_container_width=True):
            open_chat(chat["id"])
            st.rerun()
        with st.expander("Manage", expanded=False):
            st.caption(f"Updated: {chat.get('updated_at', 'Unknown')}")
            if st.button("Delete conversation", key=f"delete_{chat['id']}"):
                delete_conversation(chat["id"])
                if st.session_state.active_chat_id == chat["id"]:
                    st.session_state.active_chat_id = None
                    st.session_state.messages = []
                st.rerun()

    st.divider()
    st.caption("Model: `qwen3:0.6b`")
    if st.button("Check Ollama connection", use_container_width=True):
        ok, message = check_ollama_connection()
        if ok:
            st.success(message)
        else:
            st.error(message)

if st.session_state.active_chat_id is None:
    st.info("Start a new chat or choose a saved conversation from the sidebar.")
else:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

prompt = st.chat_input("Type your message...")
if prompt:
    if st.session_state.active_chat_id is None:
        chat = create_conversation()
        st.session_state.active_chat_id = chat["id"]
        st.session_state.messages = []

    user_message = {"role": "user", "content": prompt}
    st.session_state.messages.append(user_message)

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        with st.spinner("Qwen is thinking..."):
            try:
                answer = generate_reply(st.session_state.messages)
                response_placeholder.markdown(answer)
            except Exception as exc:
                answer = (
                    "I couldn't connect to Ollama or generate a response.\n\n"
                    f"**Details:** `{str(exc)}`\n\n"
                    "Make sure Ollama is running and the model `qwen3:0.6b` is installed."
                )
                response_placeholder.error(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    chat = {
        "id": st.session_state.active_chat_id,
        "title": make_title(st.session_state.messages),
        "messages": st.session_state.messages,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "updated_at": datetime.now().isoformat(timespec="seconds"),
    }
    # Preserve original creation date when updating an existing chat.
    old = load_conversation(st.session_state.active_chat_id)
    if old:
        chat["created_at"] = old.get("created_at", chat["created_at"])
    save_conversation(chat)
    st.rerun()

import streamlit as st
from main import ask_question

st.set_page_config(page_title="RAG PDF Chatbot", layout="wide")

st.title("📚 RAG Chatbot (PDF)")

# -------------------------
# Session state (chat memory)
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# Display previous messages
# -------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------
# User input
# -------------------------
user_input = st.chat_input("Ask something from your PDFs...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get response from RAG
    result = ask_question(user_input)

    answer = result["answer"]
    sources = result["sources"]

    # Format sources nicely
    if sources:
        source_text = "\n".join(
            [f"- 📄 {s['file']} (Page {s['page']}) | Score: {s['score']:.4f}" for s in sources]
        )
    else:
        source_text = "No sources found"

    # Final response
    full_response = f"{answer}\n\n### 📌 Sources:\n{source_text}"

    # Show assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": full_response}
    )

    with st.chat_message("assistant"):
        st.markdown(full_response)

# -------------------------
# Clear chat button
# -------------------------
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
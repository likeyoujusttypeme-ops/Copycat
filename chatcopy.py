import streamlit as st
from groq import Groq

# 1. Setup Page Configuration
st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")
st.title("ChatGPT Clone (Free Edition)")

# 2. Initialize the AI Client
# Replace 'your_api_key_here' with the key from Groq Console
client = Groq(api_key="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")

# 3. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful AI assistant."}
    ]

# 4. Display Chat History
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 5. Handle User Input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 6. Generate AI Response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        # Call Groq API (using Llama 3.3 for high quality)
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages,
            stream=True,
        )

        # Streaming effect (text appears as it's generated)
        for chunk in completion:
            content = chunk.choices[0].delta.content
            if content:
                full_response += content
                response_placeholder.markdown(full_response + "▌")
        
        response_placeholder.markdown(full_response)
    
    # Save assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
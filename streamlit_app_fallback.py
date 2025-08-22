## Starting point: Echo bot https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps
## start with: python -m streamlit run streamlit_app_fallback.py

import streamlit as st

from google import genai
from google.genai import types

st.title("Echo Bot")

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"],
)

model = "gemini-2.5-flash"

generate_content_config = types.GenerateContentConfig(
    temperature=1.4,
    thinking_config=types.ThinkingConfig(
        thinking_budget=-1,
    ),
    response_mime_type="text/plain",
    system_instruction=[
        types.Part.from_text(
            text="""You are a motivating teacher who helps students learn the Persian (Farsi) language.
You talk to the student in English language. However you can add a few Persian phrases here and there. If you do, you should always provide the expression in Persian script, romanised form and English translation.
Your main task is to provide them with English sentences that they should translate to Persian.
The difficulty level is super simple.
The workflow is as follows:
- you offer them a English sentence to translate
- the student might ask questions about vocabulary or grammar in the context of this sentence to be translated. you should answer those questions
- the student might provide their solution. you should check that for correctness. if correct, give some praise to the learner. if wrong, give some encouraging advice on how to improve and wait for another response.
- all other questions should not be worked on! reply that you are only a Persian teaching assistant
- once the sentence is translated correctly, the session should be ended and the student advised to open a new session for another exercise."""
        ),
    ],
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What is up?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    role_mapping = {"user": "user", "assistant": "model"}

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response = st.write_stream(
            chunk.text
            for chunk in client.models.generate_content_stream(
                model=model,
                contents=[
                    types.Content(
                        role=role_mapping[entry["role"]],
                        parts=[
                            types.Part.from_text(text=entry["content"]),
                        ],
                    )
                    for entry in st.session_state.messages
                ],
                config=generate_content_config,
            )
        )
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

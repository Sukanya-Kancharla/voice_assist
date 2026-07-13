import streamlit as st
import base64

from agents.supervisor import SupervisorAgent
from agents.memory_agent import MemoryAgent
from agents.speech_agent import SpeechAgent
from agents.voice_agent import VoiceAgent


st.set_page_config(
    page_title="AI Voice Assistant",
    page_icon="🎤",
    layout="wide"
)


# -------------------------------------------------------
# Load Agents Only Once
# -------------------------------------------------------

@st.cache_resource
def load_agents():

    return (
        MemoryAgent(),
        SupervisorAgent(),
        SpeechAgent(),
        VoiceAgent()
    )


memory_agent, supervisor, speech_agent, voice_agent = load_agents()

memory_agent.initialize_memory(st.session_state)


# -------------------------------------------------------
# Play Audio Automatically
# -------------------------------------------------------

def play_audio(audio_path):

    with open(audio_path, "rb") as audio_file:
        audio_bytes = audio_file.read()

    audio_base64 = base64.b64encode(audio_bytes).decode()

    st.markdown(
        f"""
        <audio autoplay controls style="width:100%;">
            <source src="data:audio/wav;base64,{audio_base64}" type="audio/wav">
        </audio>
        """,
        unsafe_allow_html=True
    )


# -------------------------------------------------------
# Process Question
# -------------------------------------------------------

def process_question(question):

    if not question:
        return

    print("=" * 80)
    print("QUESTION:", question)
    print("=" * 80)

    with st.chat_message("user"):
        st.markdown(question)

    memory_agent.add_user_message(
        st.session_state,
        question
    )

    with st.spinner("Searching Documents..."):

        response = supervisor.handle_request(question)

    memory_agent.add_assistant_message(
        st.session_state,
        response
    )

    with st.chat_message("assistant"):

        st.markdown(response)

        audio_path = voice_agent.speak(response)

        play_audio(audio_path)


# -------------------------------------------------------
# Sidebar
# -------------------------------------------------------

with st.sidebar:

    st.title("⚙ AI Voice Assistant")

    if st.button("🗑 Clear Chat"):

        memory_agent.clear_memory(st.session_state)

        st.rerun()


# -------------------------------------------------------
# Title
# -------------------------------------------------------

st.title("🎤 AI Voice Assistant")


# -------------------------------------------------------
# Chat History
# -------------------------------------------------------

for message in memory_agent.get_messages(st.session_state):

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# -------------------------------------------------------
# Voice Input
# -------------------------------------------------------

if st.button("🎤 Speak"):

    with st.spinner("Listening..."):

        question = speech_agent.listen()

    process_question(question)


# -------------------------------------------------------
# Text Input
# -------------------------------------------------------

question = st.chat_input("Ask anything...")

if question:

    process_question(question)
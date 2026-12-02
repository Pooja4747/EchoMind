import streamlit as st

from assistant import DesktopAssistant
from utils.logger import logger
from brain.age_profiles import get_age_profile

# ======================================================
# Page Config
# ======================================================
st.set_page_config(
    page_title="EchoMind",
    page_icon="🤖",
    layout="wide",
)


# ======================================================
# Load the assistant once (heavy models: Whisper + TTS)
# ======================================================

@st.cache_resource(show_spinner="Loading Desktop AI Assistant...")
def load_assistant():

    logger.info("Loading DesktopAssistant for Streamlit UI...")

    return DesktopAssistant()


assistant = load_assistant()


# ======================================================
# Session State
# ======================================================
# st.session_state persists across every rerun of this script
# for as long as the browser tab / Streamlit session stays open.
# It only resets if the user closes the tab, restarts the
# Streamlit server, or clicks "Clear Chat" below.

if "messages" not in st.session_state:
    st.session_state.messages = []

if "confirm_power_action" not in st.session_state:
    st.session_state.confirm_power_action = False


if "selected_age_group" not in st.session_state:
    st.session_state.selected_age_group = "7-10"



def add_message(role, text):

    st.session_state.messages.append({"role": role, "content": text})


def run_command(text):

    add_message("user", text)

    try:
        answer = assistant.process_text(text)

    except SystemExit:
        answer = "Goodbye. (Assistant session ended — reload the page to start again.)"

    add_message("assistant", answer)

    # Show popup for successful file/folder creation
    if "created successfully" in answer.lower():

        st.toast("✅ " + answer.split("\n")[0], icon="📁")

        if "Location:" in answer:

            path = answer.split("Location:", 1)[1].strip().strip("`")

            st.session_state.created_path = path



def run_voice_command():

    text = assistant.stt.listen()

    if not text:
        return False

    add_message("user", f"🎤 {text}")

    try:
        answer = assistant.process_text(text)

    except SystemExit:
        answer = "Goodbye. (Assistant session ended — reload the page to start again.)"

    add_message("assistant", answer)

    if "created successfully" in answer.lower():

        st.toast("✅ " + answer.split("\n")[0], icon="📁")

        if "Location:" in answer:

            path = answer.split("Location:", 1)[1].strip().strip("`")

            st.session_state.created_path = path

    return True




# ======================================================
# Sidebar — Quick Actions
# ======================================================

with st.sidebar:

    st.header("🌈 EchoMind Menu")
    st.caption("Let's learn and explore together!")


    st.header("👨‍👩‍👧 Guardian Settings")
    st.caption("Parents can choose the age group here.")

    st.selectbox(
        "Select child's age group",
        options=["3-6", "7-10", "11-14", "15-17"],
        key="selected_age_group"
    )
    assistant.set_age_group(st.session_state.selected_age_group)
    

    st.subheader("Info")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("🔋 Battery", use_container_width=True):
            run_command("battery status")

        if st.button("📅 Date", use_container_width=True):
            run_command("what is the date")

    with col2:

        if st.button("🕒 Time", use_container_width=True):
            run_command("what is the time")

        if st.button("📸 Screenshot", use_container_width=True):
            run_command("take a screenshot")

    st.subheader("Apps")

    col3, col4 = st.columns(2)

    with col3:

        if st.button("📝 Notepad", use_container_width=True):
            run_command("open notepad")

        if st.button("🧮 Calculator", use_container_width=True):
            run_command("open calculator")

    with col4:

        if st.button("🎨 Paint", use_container_width=True):
            run_command("open paint")

        if st.button("📁 Explorer", use_container_width=True):
            run_command("open explorer")

    st.subheader("Folders")

    col5, col6 = st.columns(2)

    with col5:

        if st.button("🖥️ Desktop", use_container_width=True):
            run_command("open desktop folder")

    with col6:

        if st.button("⬇️ Downloads", use_container_width=True):
            run_command("open downloads folder")

    st.divider()

    st.subheader("⚠️ Power Actions")

    st.session_state.confirm_power_action = st.checkbox(
        "I understand these affect my real PC",
        value=st.session_state.confirm_power_action,
    )

    col7, col8, col9 = st.columns(3)

    with col7:

        if st.button("🔒 Lock", use_container_width=True,
                      disabled=not st.session_state.confirm_power_action):
            run_command("lock my pc")

    with col8:

        if st.button("🔄 Restart", use_container_width=True,
                      disabled=not st.session_state.confirm_power_action):
            run_command("restart my pc")

    with col9:

        if st.button("⏻ Shutdown", use_container_width=True,
                      disabled=not st.session_state.confirm_power_action):
            run_command("shutdown my pc")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ======================================================
# Main Chat Area
# ======================================================

st.title("🤖 EchoMind")
st.caption("Your Friendly Learning & Desktop Buddy 🌈")


st.markdown("""
        ### 👋 Hey there, Explorer!

        I'm EchoMind, your friendly AI buddy.

        You can talk to me, ask questions, learn new things
        and explore your computer with me! 🚀
        """)


st.subheader("🎯 What would you like to explore today?")

current_profile = get_age_profile(
    st.session_state.selected_age_group
)

st.info(
    f"🌟 Your learning mode: {current_profile['name']}"
)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔬 Science", use_container_width=True):
        run_command("Teach me an interesting science fact")

with col2:
    if st.button("🌍 General Knowledge", use_container_width=True):
        run_command("Tell me an interesting general knowledge fact")

with col3:
    if st.button("📚 Learn Something", use_container_width=True):
        run_command("Teach me something new today")



st.caption("Type a command, or use the microphone button below.")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])



# ------------------------------------------------------
# Created File / Folder Location
# ------------------------------------------------------

created_path = st.session_state.get("created_path")

if created_path:

    st.success("✅ File / Folder created successfully!")

    st.write("📍 **Saved Location:**")

    st.code(created_path, language=None)



# ------------------------------------------------------
# Voice input
# ------------------------------------------------------

col_mic, col_note = st.columns([1, 4])


with col_mic:

    listen_clicked = st.button(
        "🎤 Talk to EchoMind",
        use_container_width=True
    )

with col_note:

    st.caption("Press the button and tell EchoMind what you want to learn!")


if listen_clicked:

    with st.spinner("Listening..."):

        heard_something = run_voice_command()

    if heard_something:

        st.rerun()

    else:

        st.warning("No speech detected. Please try again.")


# ------------------------------------------------------
# Text input
# ------------------------------------------------------

typed_text = st.chat_input("Type a command or question...")

if typed_text:

    run_command(typed_text)
    st.rerun()
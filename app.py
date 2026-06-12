import streamlit as st
import openai

# Setup the title of our website
st.title("🎓 EduAI: AI-Powered Tutor")
st.caption("Supporting UN Sustainable Development Goal 4: Quality Education")

# A sidebar on the left side for the user to type their OpenAI Key
st.sidebar.header("Configuration")
api_key = st.sidebar.text_input("Enter OpenAI API Key", type="password")

if not api_key:
    st.info("Please enter an OpenAI API key in the sidebar to start learning.")
else:
    openai.api_key = api_key

    # Create two tabs on the screen
    tab1, tab2 = st.tabs(["📚 Learning Hub", "🤖 Talk to AI Tutor"])

    # Tab 1: Simple Quiz
    with tab1:
        st.header("Practice Quiz")
        subject = st.selectbox("Choose a subject:", ["Basic Mathematics", "Environmental Science"])
        
        if st.button("Generate Quiz Question"):
            with st.spinner("AI is thinking..."):
                prompt = f"Create a simple multiple choice question for a student learning {subject}. Provide 4 options and state the correct answer."
                response = openai.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}]
                )
                st.session_state['quiz_question'] = response.choices[0].message.content
        
        if 'quiz_question' in st.session_state:
            st.text_area("Your Question:", value=st.session_state['quiz_question'], height=150)

    # Tab 2: Chatbot
    with tab2:
        st.header("Ask Your Tutor Anything")
        if "messages" not in st.session_state:
            st.session_state.messages = [{"role": "assistant", "content": "Hello! I am your AI Tutor. What can I help you learn today?"}]

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])

        if user_query := st.chat_input("Type your question here..."):
            st.session_state.messages.append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.write(user_query)

            with st.chat_message("assistant"):
                response = openai.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "system", "content": "You are a helpful school teacher."}] + st.session_state.messages
                )
                reply = response.choices[0].message.content
                st.write(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
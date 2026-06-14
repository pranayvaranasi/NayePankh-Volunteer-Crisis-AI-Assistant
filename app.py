import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# --- Page Configuration ---
st.set_page_config(page_title="NayePankh AI", page_icon="🕊️", layout="centered")

# --- Train Lightweight ML Model ---
# We train a quick Naive Bayes classifier to detect urgent NGO requests
@st.cache_resource
def train_urgency_model():
    data = [
        ("We need food supplies immediately at the camp", "Urgent 🚨"),
        ("I would like to volunteer for the teaching drive next month", "Standard 📅"),
        ("Medical emergency, we need a doctor right now", "Urgent 🚨"),
        ("What are your office hours?", "Standard 📅"),
        ("Flood waters are rising in the village, send rescue boats", "Urgent 🚨"),
        ("I want to donate some old clothes", "Standard 📅")
    ]
    X, y = zip(*data)
    model = make_pipeline(TfidfVectorizer(), MultinomialNB())
    model.fit(X, y)
    return model

classifier = train_urgency_model()

# --- App Header ---
st.title("🕊️ NayePankh Foundation AI")
st.markdown("### Volunteer Support & Crisis Triage Assistant")
st.write("This tool uses Machine Learning to categorize incoming requests and provides an AI chatbot interface to assist volunteers.")
st.divider()

# --- Feature 1: ML Triage System ---
st.header("📥 Message Triage System")
request_text = st.text_area("Enter an incoming request or message:")

if st.button("Analyze Request"):
    if request_text:
        prediction = classifier.predict([request_text])[0]
        if "Urgent" in prediction:
            st.error(f"**AI Classification:** {prediction}")
        else:
            st.success(f"**AI Classification:** {prediction}")
    else:
        st.warning("Please enter a message to analyze.")

st.divider()

# --- Feature 2: Chatbot with Memory ---
st.header("🤖 Volunteer Assistant Chat")
st.write("*Chat with our automated assistant for quick NGO guidelines.*")

# Initialize chat history in Streamlit session state (Memory Feature)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am the NayePankh AI assistant. How can I help you support our mission today?"}
    ]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask a question about volunteering..."):
    # Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Simple keyword-based logic (can be replaced with LLM API later)
    prompt_lower = prompt.lower()
    if "donate" in prompt_lower or "fund" in prompt_lower:
        response = "Thank you for your generosity! Donations can be made directly through the NayePankh website. We accept clothing, books, and monetary funds."
    elif "volunteer" in prompt_lower or "join" in prompt_lower:
        response = "We always need passionate volunteers! You can join our weekend teaching drives or assist with social media awareness campaigns."
    elif "ai" in prompt_lower or "tech" in prompt_lower:
        response = "Technology helps us scale our impact! We use systems like this to automate operations so our team can focus on the ground work."
    else:
        response = "That's a great question. I will log this for our core team to review. Is there anything else you need help with?"

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})

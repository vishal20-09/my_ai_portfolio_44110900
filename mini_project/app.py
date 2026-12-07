import streamlit as st
import pandas as pd
import os
from groq import Groq
from difflib import SequenceMatcher
from pathlib import path

# Page configuration
st.set_page_config(
    page_title="FAQ Assistant",
    page_icon="🎓",
    layout="wide"
)

# Load API key
try:
    API_KEY = st.secrets["GROQ_API_KEY"]
except Exception:
    API_KEY = os.getenv("GROQ_API_KEY")

# Load FAQ dataset
# Load FAQ dataset
@st.cache_data
def load_faq():
    BASE_DIR = Path(__file__).resolve().parent
    DATA_PATH = BASE_DIR / "data" / "faq.csv"

    df = pd.read_csv(DATA_PATH)
    return df

try:
    faq_df = load_faq()
except Exception as e:
    st.error(f"Unable to load FAQ dataset: {e}")
    st.stop()

# Application title
st.title("🎓FAQ Assistant from a fixed knowledge base")
st.write("Your AI-powered assistant for student-related queries.")

st.divider()

# Sidebar
st.sidebar.title("About")
st.sidebar.write(
    "This assistant helps students find information "
    "about academics, hostel, examinations, attendance, "
    "scholarships and placements."
)

st.sidebar.metric("Total FAQs", len(faq_df))

# Search function
def find_relevant_faq(question):
    results = []

    for _, row in faq_df.iterrows():
        faq_question = str(row.iloc[2])

        score = SequenceMatcher(
            None,
            question.lower(),
            faq_question.lower()
        ).ratio()

        results.append((score, row))

    results.sort(key=lambda x: x[0], reverse=True)

    return results[:5]


# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_question = st.chat_input("Ask your question here...")

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):

        with st.spinner("Finding your answer..."):

            try:
                relevant_faqs = find_relevant_faq(user_question)

                context = ""

                for score, row in relevant_faqs:
                    if score > 0.05:
                        context += (
                            f"Category: {row.iloc[1]}\n"
                            f"Question: {row.iloc[2]}\n"
                            f"Answer: {row.iloc[3]}\n\n"
                        )

                if not API_KEY:
                    st.error("Groq API key not configured.")
                    st.stop()

                client = Groq(api_key=API_KEY)

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a helpful Sathyabama University "
                                "student FAQ assistant. Answer using only "
                                "the supplied FAQ information. Do not invent "
                                "university policies or information. "
                                "If the answer is unavailable, clearly say "
                                "that the information is not available in "
                                "the knowledge base and suggest contacting "
                                "the appropriate university department."
                            )
                        },
                        {
                            "role": "user",
                            "content": (
                                f"FAQ Information:\n{context}\n\n"
                                f"Student Question: {user_question}"
                            )
                        }
                    ],
                    temperature=0.2
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
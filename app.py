import streamlit as st
import requests

# Replace with your FastAPI Space backend URL
API_URL = "https://Sujith2121-publication-assisting-agent.hf.space/process"

st.set_page_config(page_title="Publication Assisting Agent", page_icon="📚")

st.title("📚 Publication Assisting Agent")
st.write("Upload a `.txt` file and provide your Groq API key to process content.")

# Upload file
uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])
api_key = st.text_input("Enter your Groq API key", type="password")

if uploaded_file and api_key:
    if st.button("Process File"):
        # Send file with proper filename and MIME type
        files = {
            "file": (uploaded_file.name, uploaded_file.getvalue(), "text/plain")
        }
        data = {"groq_api_key": api_key}  # must match FastAPI model

        with st.spinner("Processing..."):
            try:
                response = requests.post(API_URL, files=files, data=data)
            except Exception as e:
                st.error(f"Request failed: {e}")
                response = None

        if response and response.status_code == 200:
            result = response.json()

            st.subheader("✅ Raw JSON Output")
            

            st.subheader("Title")
            st.write(result.get("title"))

            st.subheader("TLDR")
            st.write(result.get("tldr"))

            st.subheader("Tags")
            st.write(", ".join(result.get("tags", [])))

            st.subheader("References")
            for ref in result.get("references", []):
                st.markdown(f"- [{ref}]({ref})")

            st.subheader("Review Status")
            st.write(result.get("review_status"))

            if result.get("review_feedback"):
                st.subheader("Reviewer Feedback")
                st.write(result.get("review_feedback"))
        elif response:
            st.error(f"Error {response.status_code}")
            st.text(response.text)

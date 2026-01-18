import streamlit as st
import requests

WEBHOOK_URL = "https://hirednext.app.n8n.cloud/webhook/cbebb4d0-3f4e-457b-89bb-2cd99f2960bb"

st.title("Send Email")

subject = st.text_input("Subject")

content = st.text_area("Email Content (Text or HTML)", height=200)

uploaded_file = st.file_uploader("Upload HTML file", type=["html"])

final_content = content

if uploaded_file is not None:
    final_content = uploaded_file.read().decode("utf-8")

preview_html = f"""
<div style="
    background-color: white;
    color: black;
    padding: 20px;
    min-height: 300px;
    font-family: Arial, sans-serif;
">
{final_content}
</div>
"""

st.subheader("Preview")
st.components.v1.html(preview_html, height=350, scrolling=True)

if st.button("Send"):
    requests.post(
        WEBHOOK_URL,
        json={
            "subject": subject,
            "content": final_content
        }
    )

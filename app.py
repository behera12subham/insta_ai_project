import streamlit as st
import requests

API = "http://localhost:8000"

st.title("📊 Instagram Analyzer")

# ------------------------
# Health Check
# ------------------------
if st.button("Health Check"):
    st.write(requests.get(API + "/health").json())

# ------------------------
# Collect Mock Data
# ------------------------
if st.button("Collect Mock Data"):
    st.write(requests.post(API + "/collect-data", json={"channel_id": "demo", "use_mock": True}).json())

# ------------------------
# Summarize
# ------------------------
if st.button("Summarize"):
    st.json(requests.get(API + "/summarize").json())

# ------------------------
# Recommend Post
# ------------------------
if st.button("Recommend Next Post"):
    st.json(requests.get(API + "/recommend").json())

# ------------------------
# Generate Thumbnail
# ------------------------
caption = st.text_input("✍️ Enter Caption for Thumbnail")

if st.button("Generate Thumbnail"):
    # Call backend to generate image
    r = requests.post(API + "/generate-thumbnail", json={"caption": caption}).json()

    if "thumbnail" in r:
        st.success("✅ Thumbnail generated!")
        # Immediately fetch and show the thumbnail
        st.image(API + "/thumbnail-preview?nocache", caption="Generated Thumbnail", use_column_width=True)
    else:
        st.error(r.get("error", "Something went wrong"))

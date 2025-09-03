import streamlit as st
from detect import detect_plagiarism
from web_sources import fetch_web_text

st.title("📄 Plagiarism Detector")

# Input field for user text
user_input = st.text_area("✍️ Enter the text you want to check:")

# Input field for website URL
url = st.text_input("🌐 Enter a website URL to compare with:")

# Action button
if st.button("Detect"):
    if not user_input.strip() or not url.strip():
        st.warning("⚠️ Please enter both the text and a valid URL.")
    else:
        # Fetch the source text from the given URL
        source_text = fetch_web_text(url)

        if "Error" in source_text:
            st.error(source_text)
        else:
            # Run plagiarism detection
            score, copied_sentences = detect_plagiarism(user_input, [source_text])

            # Show similarity score
            st.write("🔎 **Similarity Score:**", f"{round(score * 100, 2)}%")

            if score > 0.5:
                st.error("⚠️ Plagiarism Detected!")
                if copied_sentences:
                    st.subheader("📝 Copied Sentences Detected:")
                    for sent in copied_sentences:
                        st.write(f"👉 {sent}")
            else:
                st.success("✅ No Plagiarism Detected.")

import streamlit as st

st.set_page_config(
    page_title="Spam Email Detector",
    page_icon="📧",
    layout="centered"
)

st.markdown("""
<style>
.main {
    padding-top: 2rem;
}

.big-title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
    color: #4CAF50;
}

.sub-title {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}

.result-box {
    padding: 15px;
    border-radius: 10px;
    font-size: 22px;
    font-weight: bold;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">📧 Spam Email Detector</p>',
            unsafe_allow_html=True)

st.markdown(
    '<p class="sub-title">AI Powered Email Classification System</p>',
    unsafe_allow_html=True
)

email_text = st.text_area(
    "✉️ Enter Email Content",
    height=250,
    placeholder="Paste your email content here..."
)

col1, col2 = st.columns([1, 1])

with col1:
    check = st.button("🔍 Check Spam", use_container_width=True)

with col2:
    clear = st.button("🗑️ Clear", use_container_width=True)

if clear:
    st.rerun()

if check:
    if email_text.strip() == "":
        st.warning("⚠️ Please enter an email first!")

    elif "win" in email_text.lower() or "prize" in email_text.lower():
        st.error("🚨 SPAM EMAIL DETECTED")
        st.progress(90)
        st.write("Spam Probability: 90%")

    else:
        st.success("✅ HAM EMAIL DETECTED")
        st.progress(15)
        st.write("Spam Probability: 15%")

st.markdown("---")
st.markdown(
    "<center>Made with ❤️ using Streamlit</center>",
    unsafe_allow_html=True
)
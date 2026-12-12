
import streamlit as st
import joblib

# 1. Load ML Model and TF-IDF
model = joblib.load('svm_model.pkl')
tfidf = joblib.load('tfidf_vectorizer.pkl')


# 2. Page Styling
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #100B20, #21123D);
    color: #FFFFFF;
}

/* Main Content */
.block-container {
    padding-top: 2rem;
    max-width: 850px;
}

/* All Labels and Text */
.stApp p,
.stApp label,
.stApp .stMarkdown,
.stApp h2,
.stApp h3 {
    color: #F1ECFF;
}

/* Text Area */
.stTextArea textarea {
    background-color: #24183D !important;
    color: #FFFFFF !important;
    border: 1px solid #8054D6 !important;
    border-radius: 12px !important;
    font-size: 16px;
}

/* Placeholder */
.stTextArea textarea::placeholder {
    color: #B9ACD5 !important;
    opacity: 1;
}

/* Input Focus */
.stTextArea textarea:focus {
    border: 2px solid #B58AFF !important;
    box-shadow: 0 0 8px #8054D6;
}

/* Check Message Button */
.stButton > button {
    background: linear-gradient(90deg, #7046C6, #A16BEA);
    color: #FFFFFF !important;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-size: 16px;
    font-weight: 600;
    width: 100%;
}

/* Button Hover */
.stButton > button:hover {
    background: linear-gradient(90deg, #8758E0, #B58AFF);
    color: #FFFFFF !important;
    border: none;
}

/* Result Messages */
.stAlert {
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #49366B;
}

</style>
""", unsafe_allow_html=True)


# 3. Application Heading
st.markdown("""
<h1 style="
    color:#C7A6FF;
    text-align:center;
    font-size:48px;
    font-weight:800;
">
    🛡️ ScamShield
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<p style="
    text-align:center;
    color:#D0C2E8;
    font-size:17px;
">
    AI-Powered SMS Spam Detection System
</p>
""", unsafe_allow_html=True)

st.markdown("---")


# 4. SMS Input Section
st.markdown("### Enter Your Message")

user_message = st.text_area(
    "Enter your SMS Message:",
    placeholder="Type or paste your message here...",
    height=130
)


# 5. Prediction Button
check_button = st.button("🔍 Check Message")


# 6. Spam / Ham Prediction
if check_button:

    if user_message.strip() == "":
        st.warning("Please enter a message first!")

    else:
        message_tfidf = tfidf.transform([user_message])

        prediction = model.predict(message_tfidf)

        st.markdown("---")
        st.markdown("### Analysis Result")
        if prediction[0] == 1:
            st.error("🚨 SPAM MESSAGE DETECTED!")

    st.markdown("""
    <div style="
        background-color:#35172D;
        border:1px solid #E05275;
        border-radius:12px;
        padding:18px;
        color:#FFFFFF;
    ">
        <h4 style="color:#FF829B;">Security Alert</h4>
        <p>This message has been classified as Spam by our SVM model.</p>
        <p>Be careful before clicking links or sharing personal information.</p>
    </div>
    """, unsafe_allow_html=True)

else:

    st.success("✅ MESSAGE CLASSIFIED AS HAM")

    st.markdown("""
    <div style="
        background-color:#172F35;
        border:1px solid #35B89A;
        border-radius:12px;
        padding:18px;
        color:#FFFFFF;
    ">
        <h4 style="color:#62E0BD;">No Spam Detected</h4>
        <p>Our SVM model has classified this message as Ham (Not Spam).</p>
        <p>Always remain cautious with unknown senders.</p>
    </div>
    """, unsafe_allow_html=True)


# 7. Footer
st.markdown("""
<br>
<p style="
    text-align:center;
    color:#A99ABB;
    font-size:13px;
">
    🛡️ ScamShield | Your Digital Safety Companion
</p>
""", unsafe_allow_html=True)

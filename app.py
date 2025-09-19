import streamlit as st
import numpy as np
import joblib

# Load trained model
import os

model_path = 'C:\\Users\\nived\\OneDrive\\Desktop\\passwordstrengthchecker\\phishing_model.pkl'
model = joblib.load(model_path)

st.title("🔐 Phishing Website Detector")
st.write("Enter feature values to check if a website is phishing or legitimate.")

# Sample feature inputs (29 features here, update accordingly)
features = []
feature_names = ['UsingIP', 'LongURL', 'ShortURL', 'Symbol@', 'Redirecting//', 'PrefixSuffix-', 'SubDomains', 'HTTPS',
                 'DomainRegLen', 'Favicon', 'NonStdPort', 'HTTPSDomainURL', 'RequestURL', 'AnchorURL',
                 'LinksInScriptTags', 'ServerFormHandler', 'InfoEmail', 'AbnormalURL', 'WebsiteForwarding',
                 'StatusBarCust', 'DisableRightClick', 'UsingPopupWindow', 'IframeRedirection', 'AgeofDomain',
                 'DNSRecording', 'WebsiteTraffic', 'PageRank', 'GoogleIndex', 'LinksPointingToPage']

for name in feature_names:
    features.append(st.selectbox(f"{name}", [-1, 0, 1]))

# Prediction
if st.button("Check Website"):
    prediction = model.predict([features])
    st.success("🛑 Phishing Website" if prediction[0] == -1 else "✅ Legitimate Website")

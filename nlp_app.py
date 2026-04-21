# Streamlit Libraries
import streamlit as st

# NLP Libraries
import nltk
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re

nltk.download('wordnet')
nltk.download('omw-1.4')

# Title and UI
st.title("NLP Sentiment Analysis App")

# Text input area (multi-line)
text = st.text_area("Enter your text here:")

# Button
if st.button("Analyze"):

    text = re.sub(r"[^A-Za-z0-9]", " ", text)
    text = re.sub(r"\'s", " ", text)
    text = re.sub(r"http\S+", " link ", text)
    text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)

    text = text.split()

    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
    text = " ".join(lemmatized_words)

    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity

    if sentiment_score > 0:
        custom_emoji = ":blush:"
        st.success("Happy : {}".format(custom_emoji))

    elif sentiment_score < 0:
        custom_emoji = ":disappointed:"
        st.warning("Sad : {}".format(custom_emoji))

    else:
        custom_emoji = ":confused:"
        st.info("Confused : {}".format(custom_emoji))

    # Display polarity score
    st.success("Polarity Score is: {}".format(sentiment_score))
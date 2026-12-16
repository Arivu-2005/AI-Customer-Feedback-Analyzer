import pandas as pd
import streamlit as st
from transformers import pipeline


@st.cache_resource
def load_sentiment_model():
    """Load the Hugging Face sentiment analysis pipeline once and cache it."""
    return pipeline("sentiment-analysis")


st.title("AI Customer Feedback Analyzer")
st.write("Enter a customer review below to predict its sentiment and confidence score.")

review_text = st.text_area("Customer Review", placeholder="Type or paste a customer review here...")

if st.button("Analyze"):
    if not review_text.strip():
        st.warning("Please enter a customer review before clicking Analyze.")
    else:
        with st.spinner("Analyzing sentiment..."):
            analyzer = load_sentiment_model()
            result = analyzer(review_text)[0]

        label = result["label"]
        confidence = result["score"]

        st.subheader("Result")
        if label == "POSITIVE":
            st.success(f"Sentiment: {label}")
        else:
            st.error(f"Sentiment: {label}")

        st.metric(label="Confidence Score", value=f"{confidence:.2%}")

st.divider()
st.subheader("Batch CSV Analysis")
uploaded_file = st.file_uploader("Upload a CSV file with a 'review' column", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except pd.errors.EmptyDataError:
        st.error("The uploaded CSV file is empty.")
        st.stop()

    if "review" not in df.columns:
        st.error("The uploaded CSV must contain a 'review' column.")
    else:
        # Ignore empty or whitespace-only reviews
        df = df.dropna(subset=["review"]).copy()
        df["review"] = df["review"].astype(str)
        df = df[df["review"].str.strip() != ""].reset_index(drop=True)

        if df.empty:
            st.warning("No valid non-empty reviews found in the uploaded CSV.")
        else:
            with st.spinner("Analyzing reviews..."):
                analyzer = load_sentiment_model()
                results = analyzer(df["review"].tolist())

            df["sentiment"] = [res["label"] for res in results]
            df["confidence"] = [round(res["score"], 4) for res in results]

            total_count = len(df)
            positive_count = (df["sentiment"] == "POSITIVE").sum()
            negative_count = (df["sentiment"] == "NEGATIVE").sum()

            col1, col2, col3 = st.columns(3)
            col1.metric("Total Reviews", total_count)
            col2.metric("Positive Reviews", int(positive_count))
            col3.metric("Negative Reviews", int(negative_count))

            st.dataframe(df, use_container_width=True)

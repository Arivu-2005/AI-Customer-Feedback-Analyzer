# AI Customer Feedback Analyzer

I built this small project to learn how sentiment analysis works. You give it a customer review, and it tells you whether the tone is positive or negative, along with how confident it is. You can also upload a whole CSV of reviews and get everything analyzed at once.

It uses Python, Streamlit, Hugging Face Transformers, PyTorch, and Pandas. I used GitHub Copilot Free for help along the way.

## What it does

- Checks a single review and shows the sentiment with a confidence score
- Accepts a CSV file full of reviews and analyzes each one
- Shows how many reviews were positive, how many were negative, and the total
- Lets you download the results as a new CSV

## Project files

```
customer-feedback-analyzer/
├── app.py                  # the Streamlit app
├── requirements.txt        # libraries to install
├── sample_reviews_20.csv   # 20 sample reviews to try
└── README.md
```

## Running it yourself

Clone the repo and move into the folder:

```bash
git clone <your-repo-url>
cd customer-feedback-analyzer
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Start the app:

```bash
streamlit run app.py
```

It should open in your browser at `http://localhost:8501`. The first run may take a minute, since the model has to download.

## Using the app

**For one review:** paste it into the text box and click Analyze. You'll see the sentiment and a confidence score.

**For lots of reviews:** upload a CSV (try `sample_reviews_20.csv` first). The app analyzes every row, shows the counts, and gives you a button to download the results.

## CSV format

Your file needs a column with the review text, like this:

```csv
review
"The product is amazing, I love it!"
"Delivery was late and the item was damaged."
```

The downloaded file adds two columns, `sentiment` and `confidence`:

| review | sentiment | confidence |
|--------|-----------|------------|
| The product is amazing, I love it! | POSITIVE | 0.99 |
| Delivery was late and the item was damaged. | NEGATIVE | 0.98 |

## How it works

Each review is passed to a pre-trained sentiment model from Hugging Face. The model returns a label and a confidence score. Streamlit shows the result on screen, and Pandas handles reading and writing the CSV.

## Ideas for later

- Add a neutral category, since some reviews are neither good nor bad
- Show the results in a pie or bar chart
- Support other languages
- Put it online with Streamlit Community Cloud

## License

This is a learning project. Use it, change it, and make it better.

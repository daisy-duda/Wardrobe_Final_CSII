# Werdrobe

A virtual closet demo built with Streamlit.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. In Streamlit Community Cloud, create an app from the repository and select
   `app.py` as the main file.
3. Deploy. Cloud installs Streamlit from `requirements.txt`.

Wardrobe items and borrowing requests are kept in Streamlit session state.
They are not stored in a database, so they reset when a session ends or the
app restarts.

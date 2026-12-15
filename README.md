# COVID-19 Data Explorer

A small web app that stores COVID-19 statistics for every country, charts them, and lets a logged-in user ask an AI questions about them.
Built for CST1510.

**Data:** COVID-19 country totals from the [disease.sh API](https://disease.sh/v3/covid-19/countries) - 231 countries, one row each.

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API (Week 8)
python load_data.py         # put it in the database (Week 10)
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it
(never upload that file). Run the tests with `python -m pytest`.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API and saves `DATA/raw.csv` |
| `load_data.py` | copies the CSV into the database |
| `main.py`, `pages/` | the Streamlit app: login, Data, Dashboard, Manage, Ask AI |
| `app_model/db.py` | connects to the database |
| `app_model/schema.py` | creates the tables |
| `app_model/users.py` | password hashing, register, login, user SQL |
| `app_model/records.py` | read, search, add, edit and delete the data |
| `app_model/session.py` | remembers who is logged in |
| `app_model/ai.py` | asks the AI about the data |
| `tests/` | automatic checks |

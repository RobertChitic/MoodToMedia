import streamlit as st
import pandas as pd
import sklearn
from pathlib import Path
from pandas.errors import EmptyDataError
from sklearn.feature_extraction.text import TfidfVectorizer

csv_path = Path(__file__).parent / "data" / "movies.csv"

st.header("Mood To Media")

df = pd.DataFrame()
st.write(df.head())

df["description"] = df["description"].fillna("")
df["tag"] = df["tag"].fillna("")
df["text"] = df["description"].astype(str) + " " + df["tags"].astype(str)

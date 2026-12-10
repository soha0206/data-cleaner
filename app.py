import streamlit as st
import pandas as pd
st.title("CSV Cleaner")
file=st.file_uploader("upload your CSV file", type=["csv"])
if file is not None:
    df=pd.read_csv(file, encoding="latin")
    st.dataframe(df)
    st.write("rows and columns:", df.shape)
    st.write("null values:")
    st.write(df.isnull().sum())
    st.write("duplicate rows:",df.duplicated().sum())
    if st.button("clean the data"):
        df=df.dropna()
        df=df.drop_duplicates()
        df=df.reset_index(drop=True)
        st.success("data is clean!")
        st.dataframe(df)
        csv=df.to_csv(index=False)
        st.download_button("download cleanded csv",csv,"clean_data.csv","text/csv")

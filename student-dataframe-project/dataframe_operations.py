import pandas as pd

def create_df(d): return pd.DataFrame(d)
def first_two(df): return df.head(2)
def age_column(df): return df['Age']
def last_student(df): return df.iloc[-1]
def last_name(df): return df.iloc[-1]['Name']

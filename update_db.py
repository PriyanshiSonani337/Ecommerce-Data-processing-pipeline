import pandas as pd
import sqlite3

def store_data():
    df = pd.read_csv('./data/Cleaned_data.csv')

    conn = sqlite3.connect("ecom.db")

    try:
        df.to_sql("Sales", conn, if_exists="replace",index="False")

        print('database stored successfully')
    finally:
        conn.close()

        
    
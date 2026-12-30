import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def preprocess_data():
    
    # import csv file
    df = pd.read_csv("./data/data.csv", encoding='ISO-8859-1')
    
    print(df.head())
    print(df.shape)
    print(df.info())

        # data cleaning
    df = df.drop_duplicates()
    
    df = df.dropna(subset=['CustomerID'])
    
    df = df[df['Quantity'] > 0]
    
    df = df[df['UnitPrice'] > 0]
    
    print(df.isnull().sum())

    # Data transformation
    
    df['InvoiceDate'] = pd.to_datetime(
        df['InvoiceDate']
    )
    
    df['TotalSales'] = df['Quantity'] * df['UnitPrice']
    
    df['Month'] = df['InvoiceDate'].dt.month
    
    df['year'] = df['InvoiceDate'].dt.year
    
    print(df.head())

    df.to_csv('./data/Cleaned_data.csv', index=False)
    print("Cleaned data Saved successfully")

    cleaned_df = pd.read_csv('./data/Cleaned_data.csv')

    print(cleaned_df.head())
    print('dataset shape: ', cleaned_df.shape)

    return df
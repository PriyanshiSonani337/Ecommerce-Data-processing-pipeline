import pandas as pd
import sqlite3

df = pd.read_csv('data/Cleaned_data.csv')
print(df.head())

# database Connection

conn = sqlite3.connect("ecom.db")
print('database created successfully')

# table creation and insertion

df.to_sql("Sales", conn, if_exists='replace', index=False)
print("Data successfully stored in database")

# data store check
query = "SELECT * FROM Sales LIMIT 5"

result = pd.read_sql_query(query, conn)

print(result)


# total revenue

query = """SELECT SUM(TotalSales) AS Total_Revenue FROM Sales"""

result = pd.read_sql_query(query,conn)

print(result)

# top 5 selling products

query = """SELECT Description, SUM(Quantity) As Total_Quantity FROM Sales GROUP BY Description ORDER BY Total_Quantity DESC LIMIT 5"""

result = pd.read_sql_query(query, conn)

print(result)

# country wise sales

query = """SELECT Country, SUM(TotalSales) AS Revenue FROM Sales GROUP BY country ORDER BY Revenue DESC"""

result = pd.read_sql_query(query, conn)

print(result)

# close connection
conn.close()

print("database connection closed")
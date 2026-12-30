import pandas as pd
import matplotlib.pyplot as plt
import os

def perform_analysis():
    df = pd.read_csv("./data/Cleaned_data.csv")

    os.makedirs("output",exist_ok=True)

# Monthly Sales Visulization

    monthly_sales = df.groupby('Month')['TotalSales'].sum()

    plt.figure(figsize=(10, 5))
    
    monthly_sales.plot(kind = 'bar')
    
    plt.title('Monthly sales Analysis')
    plt.xlabel('month')
    plt.ylabel('Total Revenue')
    
    plt.tight_layout()
    plt.savefig('./output/monthlySales.png')

    plt.close()

# Top Selling
    top_products = (df.groupby('Description')['Quantity'].sum().sort_values().head(10))
    
    plt.figure(figsize = (10,7))
    
    top_products.plot(kind = 'bar')
    
    plt.title('Top selling products')
    plt.xlabel('Products')
    plt.ylabel('quantity_sold')
    
    plt.tight_layout()
    plt.savefig("./output/topProducts.png")
    plt.close()

# top sales county
    
    top_countries = (df.groupby('Country')['TotalSales'].sum().sort_values(ascending=False).head(10))
    
    plt.figure(figsize=(10,6))
    
    top_countries.plot(kind = 'barh', color='pink')
    
    plt.title('Top 5 Sales Countries')
    plt.xlabel('country')
    plt.ylabel('sales')
    
    plt.tight_layout()
    plt.savefig('./data/topSalesCounry.png')
    plt.close()

    print('Sales analysis completed')
    print('Charts saved in output folder')
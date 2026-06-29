import pandas as pd
df = pd.read_csv('sales_data.csv')
print("First 5 Rows :")  #Display 5 rows
print(df.head())

print("\n Dataset information:")
print(df.info())  #Display information about the dataset

print("\n Shape of the dataset:")
print(df.shape) #Display the shape of the dataset

print("\n Columns names:")
print(df.columns.tolist()) #Display the column names of the dataset

print("\n Data Types:")
print(df.dtypes) #Display the data types of each column 

print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()
print("\nDuplicate rows removed successfully!")

total_sales = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
highest_sale = df["Total_Sales"].max()
lowest_sale = df["Total_Sales"].min()

print("\nSales Statistics")
print("---------------------------")
print(f"Total Sales   : ₹{total_sales:,.2f}")
print(f"Average Sales : ₹{average_sales:,.2f}")
print(f"Highest Sale  : ₹{highest_sale:,.2f}")
print(f"Lowest Sale   : ₹{lowest_sale:,.2f}")

best_product = df.groupby("Product")["Quantity"].sum().idxmax()
print(f"\nBest Selling Product : {best_product}")

print("\nTotal Quantity Sold by Product:")
print(df.groupby("Product")["Quantity"].sum())



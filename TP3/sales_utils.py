""" Step 1: Create sales_utils.py """
from pathlib import Path
import pandas as pd 

# Load the CSV file
def load_sales(path): 
    df = pd.read_csv(path) 
# Create a revenue column
    df["revenue"] = df["quantity"] * df["unit_price"] 
    return df 

def total_by_product(df): 
# Calculate total revenue per product
    totals = df.groupby("product")["revenue"].sum() 
# Sort highest revenue first
    return totals.sort_values(ascending=False)

""" Step 2: Add best_seller() and self-test """

def best_seller(df): 
    return total_by_product(df).idxmax() 

# Run test code only when sales_utils.py is executed directly
if __name__ == "__main__": 
    demo = load_sales(Path("D:\\PDS_I3\\TP3\\DATASET\\sales.csv")) 
    print("Self-test, best seller:", best_seller(demo))
import pandas as pd
from io import StringIO
import matplotlib.pyplot as plt

data = """date,product,price,quantity
2024-01-01, A, 9.9, 2
2024-01-01, B, 14.5, 1
2024-01-02, A, 9.9, 3
2024-01-03, C, 7.5, 4
2024-01-03, B, 14.5, 2
2024-01-04, C, 7.5, 1"""

data_io = StringIO(data)
df = pd.read_csv(data_io)
print(df)

# convert to datetime
df["date"] = pd.to_datetime(df["date"])

# calcute revenue
df["revenue"] = df["price"]*df["quantity"]
print(df)

# KPIs
total_revenue = df["revenue"].sum()
top_product = df.groupby("product")["revenue"].sum().idxmax()
print("total_revenue:", total_revenue)
print("top_product:", top_product)

# revenue by day plot
df.groupby("date")["revenue"].sum().plot()
plt.title("Revenue by Day")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("revenue_by_day")
plt.show()

# revenue by product
df.groupby("product")["revenue"].sum().plot()
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("revenue_by_product")
plt.show()

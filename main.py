import pandas as pd

print("Sales analysis is ready")
print("pandas version:", pd.__version__)

data = {"PRODUCT": ["A", "B", "C", "D"],
        "SALES": [100, 200, 150, 300]}
df = pd.DataFrame(data)
df.to_csv("sales_data.csv", index=False)
print("Sales data saved to sales_data.csv")
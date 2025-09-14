import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
matplotlib.use('TkAgg')


#read file

df = pd.read_csv("analyze_orders.csv")
df['YearofSale'] = df['YearofSale'].astype(int)
y= df.groupby(["ProductKey", "YearofSale"])['TotalSales'].sum().reset_index(name='yearly_sales')
y['pct_change'] = y.groupby('ProductKey')['yearly_sales'].pct_change() * 100


#plot whole sale
plt.figure(figsize=(16,8))
sns.barplot(data=df, x="YearofSale", y="TotalSales", hue="ProductName")
plt.title("Annual Sales by Product")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.legend(title="Product")
plt.grid(True, alpha=0.3)
plt.show()


#prediction

product_df = df[df['ProductKey'] == 707]

X = product_df[['YearofSale']]
y = product_df['TotalSales']

#teach and predict
model = LinearRegression()
model.fit(X, y)
next_year = [[df['YearofSale'].max() + 1]]
y_pred = model.predict(next_year)
print(f"Predicted sales for next year: {y_pred[0]:.2f}")
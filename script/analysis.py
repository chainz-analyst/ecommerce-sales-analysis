import pandas as pd

df =  pd.read_csv(r"C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\data\\Amazon Sale Report.csv"
                  , low_memory=False)



import pandas as pd
df = pd.read_csv(r"C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\data\\Amazon Sale Report.csv"
                 , low_memory=False)


df.columns = df.columns.str.strip()
 # checking the structure of the dataset
'''
print("Rows and Columns:")
print(df.shape)
print("\\nColumn Names:")
print(df.columns)
print("\\nMissing Values:")
print(df.isnull().sum())
print("\\nDuplicate Rows:")
print(df.duplicated().sum())
print("\\nData Types:")
print(df.dtypes)    
'''

# CLEANING THE DATASET
'''
print(df[df["Amount"].isnull()][["Status", "Qty"]].head(20))
print(df[df["Amount"].isnull()][["Status"]].value_counts())
# We can see that all the null values in the Amount column are associated with the "Cancelled" status.
# Since these transactions were cancelled, it is reasonable to fill the null values in the Amount column with 0, as no revenue was generated from these transactions.

print(df["Unnamed: 22"].dtype)
print(df["Unnamed: 22"].unique())
# The "Unnamed: 22" column contains only null values, so we can safely drop this column from the dataset.

# REMOVING THE UNNECESSARY COLUMN
df.drop(columns=["Unnamed: 22"], inplace=True)

# CONVERT DATE COLUMN TO DATETIME
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%Y", errors="coerce")
'''

# FILTERING OUT CANCELLED TRANSACTIONS
sales_df = df[df["Status"] != "Cancelled"].copy()
print("Original Rows:", len(df))
print("Sales Rows:", len(sales_df))

# KPI CALCULATIONS
total_orders = len(sales_df)
total_revenue = sales_df["Amount"].sum()
average_order_value = total_revenue / total_orders if total_orders > 0 else 0
total_unit = sales_df["Qty"].sum()
cancelled_orders = len(df[df["Status"] == "Cancelled"])
cancellation_rate = (cancelled_orders / len(df)) * 100 if len(df) > 0 else 0

print(f"Total Orders: {total_orders}")
print(f"Total Revenue: ${total_revenue:.2f}")
print(f"Average Order Value: ${average_order_value:.2f}")
print(f"Total Units Sold: {total_unit}")
print(f"Cancelled Orders: {cancelled_orders}")
print(f"Cancellation Rate: {cancellation_rate:.2f}%")

# top 10 states by revenue
top_states = sales_df.groupby("ship-state")["Amount"].sum().sort_values(ascending=False).head(10)

# top 10 categories by revenue
top_categories = sales_df.groupby("Category")["Amount"].sum().sort_values(ascending=False).head(10)

# monthly revenue trends
sales_df["Date"] = pd.to_datetime(
    sales_df["Date"],
    errors="coerce"
)
sales_df = sales_df.dropna(subset=["Date"])
sales_df["Day"] = sales_df["Date"].dt.day
sales_df["Month"] = sales_df["Date"].dt.to_period("M")
sales_df["Year"] = sales_df["Date"].dt.year
sales_df["Weekday"] = sales_df["Date"].dt.day_name()
monthly_revenue = sales_df.groupby("Month")["Amount"].sum()
print(sales_df["Date"].dtype)
print(sales_df.columns)
print(sales_df["Fulfilment"].head())

# best revenue day
best_revenue_day = sales_df.groupby("Date")["Amount"].sum().idxmax()
best_revenue_amount = sales_df.groupby("Date")["Amount"].sum().max()
best_revenue_day_category = sales_df[sales_df["Date"] == best_revenue_day].groupby("Category")["Amount"].sum().idxmax()


#MOM growth rate
monthly_revenue_growth = monthly_revenue.pct_change() * 100


# WEEKDAY  vs  WEEKEND PERFORMANCE
sales_df["Weekday"] = sales_df["Date"].dt.day_name()
weekday_revenue = sales_df[sales_df["Weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])].groupby("Weekday")["Amount"].sum()
print(weekday_revenue)

#orders by category
orders_by_category = sales_df.groupby("Category")["Order ID"].nunique().sort_values(ascending=False)
print(orders_by_category)
categories_analysis = sales_df.groupby("Category").agg({
    "Amount": "sum",
    "Qty": "sum",
    "Order ID": "nunique"
}).sort_values(by="Amount", ascending=False)
print(categories_analysis)

categories_analysis["Average Price per Item"] = categories_analysis["Amount"] / categories_analysis["Qty"]
print(categories_analysis[["Amount", "Qty", "Order ID", "Average Price per Item"]])



# sales performance
size_perfomance = df.groupby("Size")["Amount"].sum().sort_values(ascending=False)
print(size_perfomance)




#style performance
style_perfomance = df.groupby("Style")["Amount"].sum().sort_values(ascending=False)
print(style_perfomance)






#orders by state
orders_by_state = sales_df.groupby("ship-state")["Order ID"].nunique().sort_values(ascending=False)
print(orders_by_state)


                    #STATE
#state_share
state_share = sales_df.groupby("ship-state")["Amount"].sum() / sales_df["Amount"].sum() * 100
top_state_share = state_share.sort_values(ascending=False).head(10)
print(top_state_share)
ship_state_load = sales_df["ship-state"].value_counts().head(10)
print("Ship state load:" , ship_state_load)



# PRODUCT PERFORMANCE
top_products = sales_df.groupby("SKU")["Amount"].sum().sort_values(ascending=False).head(10)
product_analysis = sales_df.groupby("SKU").agg({
    "Amount": "sum",
    "Qty": "sum",
    "Order ID": "nunique"
}).sort_values(by="Amount", ascending=False).head(10)
print(top_products)
print(product_analysis)



#cancelled order analysis
cancel_df = df[df["Status"] == "Cancelled"]
cancelled_by_state = cancel_df.groupby("ship-state")["Order ID"].nunique().sort_values(ascending=False)
cancel_by_category = cancel_df.groupby("Category").size()
print(cancelled_by_state)





# fullfiflment analysis
fulfillment = sales_df.groupby("Fulfilment")["Amount"].sum().sort_values(ascending=False)
print(fulfillment)
fulfillment_analysis = sales_df.groupby("fulfilled-by")["Amount"].sum().sort_values(ascending=False)
print(fulfillment_analysis)




# shipping delay / quantity analysis
courier_status = df["Courier Status"].value_counts()
print(courier_status)
status_count = df["Status"].value_counts()
print(status_count)



            #delivery problem
#delivery success rate
delivery_success_rate = (
    df[df["Courier Status"] == "Shipped - Delivered to Buyer"].shape[0]
    /df.shape[0]
)* 100
print("Delivery Success Rate:", delivery_success_rate)

problem_orders = df[df["Courier Status"].isin(["Cancelled", "Returned to Seller"])]
problem_by_State = problem_orders["ship-state"].value_counts().head(10)




#promotion analysis
Promo_rev = sales_df.groupby("promotion-ids")["Amount"].sum().sort_values(ascending=False).head(10)
print(Promo_rev)





# executive business insights
insights = f"""Executive Business Insights:
1. Total Orders: {total_orders}
2. Total Revenue: ${total_revenue:.2f}
3. Average Order Value: ${average_order_value:.2f}
4. Total Units Sold: {total_unit}
5. Cancelled Orders: {cancelled_orders}
6. Cancellation Rate: {cancellation_rate:.2f}%
7. Top 10 States by Revenue: {top_states.to_string()}
8. Top 10 Categories by Revenue: {top_categories.to_string()}
9. Monthly Revenue Trends: {monthly_revenue.to_string()}
10. Best Revenue Day: {best_revenue_day.date()} with ${best_revenue_amount:.2f} in revenue, driven by the {best_revenue_day_category} category.
11. Month-over-Month Revenue Growth: {monthly_revenue_growth.dropna().to_string()}
12. Weekday vs Weekend Performance: {weekday_revenue.to_string()}
13. Orders by Category: {orders_by_category.to_string()}
14. Orders by State: {orders_by_state.to_string()}
15. State Revenue Share: {top_state_share.to_string()}
16. Cancelled Orders by State: {cancelled_by_state.to_string()}
17. Cancelled Orders by Category: {cancel_by_category.to_string()}
18. Courier Status: {courier_status.to_string()}
19. Order Status: {status_count.to_string()}
20. Delivery Success Rate: {delivery_success_rate:.2f}%
Revenue Peak in {best_revenue_day.date()} suggests a successful promotion or seasonal demand, particularly in the {best_revenue_day_category} category. The cancellation rate of {cancellation_rate:.2f}% indicates potential areas for improving customer satisfaction and reducing order cancellations. The top-performing states and categories provide insights into regional preferences and product demand, which can inform targeted marketing strategies and inventory management.
Cancelled orders are concentrated in {cancelled_by_state.index[0]}, {cancel_by_category.index[0]}, indicating potential issues with product quality, delivery times, or customer expectations in those areas. Addressing these issues can lead to improved customer satisfaction and reduced cancellation rates, ultimately contributing to increased revenue and business growth.
Geographical analysis reveals that {top_states.index[0]} is the highest revenue-generating state, while {top_categories.index[0]} is the most profitable category. This information can guide future marketing efforts and inventory decisions to capitalize on high-demand areas and products.
Overall, the data suggests opportunities for growth through targeted marketing, improved customer experience, and strategic inventory
"""
print(insights)









# VISUALIZATION
import matplotlib.pyplot as plt
# Visualize Monthly Revenue Trends
plt.figure(figsize=(12, 6))
monthly_revenue.sort_values().plot(kind="line", marker="o")
plt.title("Monthly Revenue Trends")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\monthly_trend.png")

# Visualize Top 10 States by Revenue
plt.figure(figsize=(12, 6))
top_states.sort_values(ascending=True).plot(kind="barh")
plt.title("Top 10 States by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("State")
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\top_10_state.png")

# Visualize Top 10 Categories by Revenue
plt.figure(figsize=(12, 6))
top_categories.sort_values(ascending=True).plot(kind="barh")
plt.title("Top 10 Categories by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Category")
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\top_10_categories.png")

# Revenue Share
plt.figure(figsize=(8, 8))
top_categories.plot(kind="pie", autopct="%1.1f%%", startangle=140)
plt.title("Revenue Share by Categories")
plt.ylabel("")
plt.tight_layout() 
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\Revenue_share.png")

# Cumulative Revenue
monthly_revenue.sort_values().cumsum().plot(kind="line", marker="o", figsize=(12, 6))
plt.title("Cumulative Revenue Over Time")
plt.xlabel("Month")
plt.ylabel("Cumulative Revenue ($)")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\cumulative_rev.png")

# weekday vs weekend performance
plt.figure(figsize=(12, 6))
weekday_revenue.sort_values().plot(kind="barh")
plt.title("Revenue by Weekday")
plt.xlabel("Revenue ($)")
plt.ylabel("Weekday")
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\Weekday_rev.png")

# Orders by Category
plt.figure(figsize=(12, 6))
orders_by_category.sort_values().plot(kind="barh")
plt.title("Number of Orders by Category")
plt.xlabel("Number of Orders")
plt.ylabel("Category")
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\Order_by_Category.png")

# Orders by State
plt.figure(figsize=(12, 6))
orders_by_state.sort_values().head(10).plot(kind="barh")
plt.title("Number of Orders by State")
plt.xlabel("Number of Orders")
plt.ylabel("State")
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\Order_by_state.png")

#cancelled orders by state
plt.figure(figsize=(12, 6))
cancelled_by_state.sort_values().head(10).plot(kind="barh")
plt.title("Number of Cancelled Orders by State")
plt.xlabel("Number of Cancelled Orders")
plt.ylabel("State")
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\cancelled_order_by_state.png")


# top products by revenue
plt.figure(figsize=(12, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("SKU")
plt.xticks(rotation=45)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\top_rev_by_product.png")


'''
# tp categories by revenue
plt.figure(figsize=(12, 6))
categories_analysis.sort_values().plot(kind="bar")
plt.title("Categories Analysis")
plt.xlabel("Category")
plt.ylabel("Amount ($)")
plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\categories_by_rev.png")
'''


# courier Status Chart
courier_status.plot(kind= "bar", figsize=(10,5))

plt.title("Courier Status Distribution")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\courier_status.png")



# problem states Chart

problem_by_State.sort_values().plot(kind= "barh", figsize=(10,6))

plt.title("Top Problem States (Return/Cancellations)")
plt.xlabel("Number of issues")
plt.ylabel("State")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.savefig("C:\\Users\\USER\\Desktop\\Python_clas\\ecommerce_sales_analysiss\\output\\problem_state.png")






# MANAGEMENT RECOMMENDATION
category_contribution = (
    sales_df.groupby("Category")["Amount"]
    .sum().sort_values(ascending = False)
)
category_contribution_pct = (
    category_contribution / total_revenue
) * 100

print(category_contribution_pct.round(2))


top_sku_revenue = (
    sales_df.groupby("SKU")["Amount"].sum().sort_values(ascending=False)
)

top10_share =(
    top_sku_revenue.head(10).sum()/ total_revenue
) * 100


print(f"Top 10 SKUs contribute {top10_share:,.2f}% of revenue")


state_revenue = (
    sales_df.groupby("ship-state")["Amount"].sum().sort_values(ascending=False)
)

states_share = (
    state_revenue / total_revenue
) * 100

print(states_share.head(10).round(2))

cancelled_df = df[df["Status"] == "Cancelled"]

cancelled_revenue = cancelled_df["Amount"].sum()
print(f"Revenue Lost: ${cancelled_revenue:,.2f}")




import pandas as pd

df = pd.read_excel("first_project.xlsx.xlsx")

total_cars = len(df)

sold_cars = df["Car Sale Status"].value_counts()["Sold"]
unsold_cars = df["Car Sale Status"].value_counts()["Un Sold"]

sale_percentage = (sold_cars / total_cars) * 100

total_sales = df["Sold Price-$"].sum()
total_price = df["Purchased Price-$"].sum()

total_profit = df["margin[sold_only]"].sum()
average_profit = df["margin[sold_only]"].mean()
max_profit = df["margin[sold_only]"].max()
min_profit = df["margin[sold_only]"].min()

print("Total Cars:", total_cars)
print("Sold Cars:", sold_cars)
print("Unsold Cars:", unsold_cars)
print("Sale Percentage:", sale_percentage)
print("Total Sales:", total_sales)
print("Total Purchase:", total_price)
print("Total Profit:", total_profit)
print("Average Profit:", average_profit)
print("Max Profit:", max_profit)
print("Min Profit:", min_profit)

sales_agent_profit = df.groupby("Sales Agent Name")["margin[sold_only]"].sum()

best_sales_agent = sales_agent_profit.idxmax()
best_profit = sales_agent_profit.max()

print("Best Sales Agent:", best_sales_agent)
print("Profit:", best_profit)

distributor_profit = df.groupby("Distributor Name")["margin[sold_only]"].sum()

best_distributor = distributor_profit.idxmax()
best_distributor_profit = distributor_profit.max()

print("Best Distributor:", best_distributor)
print("Profit:", best_distributor_profit)

manufacturer_profit = df.groupby("Manufacturer Name")["margin[sold_only]"].sum()

best_manufacturer = manufacturer_profit.idxmax()
best_manufacturer_profit = manufacturer_profit.max()

print("Best Manufacturer:", best_manufacturer)
print("Profit:", best_manufacturer_profit)

manufacturer_count = df["Manufacturer Name"].value_counts()

print(manufacturer_count.head())

car_type_count = df["Car Type"].value_counts()

best_car_type = car_type_count.idxmax()
car_type_number = car_type_count.max()

print("Best Car Type:", best_car_type)
print("Number of Cars:", car_type_number)

car_profit = df.groupby("Car Type")["margin[sold_only]"].sum()

print(car_profit.sort_values(ascending=False))

energy_car_type = df["Energy"].value_counts()

best_energy_car_type = energy_car_type.idxmax()
best_energy_number = energy_car_type.max()

print("Best Energy:", best_energy_car_type)
print("Number:", best_energy_number)

energy_profit = df.groupby("Energy")["margin[sold_only]"].sum()

print(energy_profit.sort_values(ascending=False))

manufactured_year_count = df["Manufactured Year"].value_counts()

best_manufactured_year = manufactured_year_count.idxmax()
best_manufactured_number = manufactured_year_count.max()

print("Best Manufactured Year:", best_manufactured_year)
print("Number of Cars:", best_manufactured_number)

location_count = df["Location"].value_counts()

print(location_count)

sold_data = df[df["Car Sale Status"] == "Sold"].copy()

average_sold_price = sold_data["Sold Price-$"].mean()

print("Average Sold Price:", average_sold_price)

import matplotlib.pyplot as plt


plt.figure(figsize=(6,6))

labels = ["Sold", "Un Sold"]
sizes = [sold_cars, unsold_cars]

plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
plt.title("Car Sale Status")
plt.show()



plt.figure(figsize=(8,5))

top10 = df["Manufacturer Name"].value_counts().head(10)

plt.bar(top10.index, top10.values)

plt.title("Top 10 Manufacturers")
plt.xlabel("Manufacturer")
plt.ylabel("Number of Cars")

plt.xticks(rotation=45)

plt.show()

plt.figure(figsize=(8,5))

car_profit = df.groupby("Car Type")["margin[sold_only]"].sum()

plt.bar(car_profit.index, car_profit.values)

plt.title("Profit by Car Type")
plt.xlabel("Car Type")
plt.ylabel("Profit")

plt.show()



plt.figure(figsize=(8,5))

energy_profit = df.groupby("Energy")["margin[sold_only]"].sum()

plt.bar(energy_profit.index, energy_profit.values)

plt.title("Profit by Energy")
plt.xlabel("Energy")
plt.ylabel("Profit")

plt.show()


plt.figure(figsize=(10,5))

top_agents = sales_agent_profit.sort_values(ascending=False).head(10)

plt.bar(top_agents.index, top_agents.values)

plt.title("Top 10 Sales Agents")
plt.xlabel("Sales Agent")
plt.ylabel("Profit")

plt.xticks(rotation=45)

plt.show()



plt.figure(figsize=(10,5))

top_location = df["Location"].value_counts().head(10)

plt.bar(top_location.index, top_location.values)

plt.title("Top 10 Locations")
plt.xlabel("Location")
plt.ylabel("Number of Cars")

plt.xticks(rotation=45)

plt.show()

plt.figure(figsize=(8,5))

plt.hist(df["Purchased Price-$"], bins=20)

plt.title("Purchased Price Distribution")
plt.xlabel("Purchased Price")
plt.ylabel("Number of Cars")

plt.show()


plt.figure(figsize=(8,5))

plt.hist(df["Sold Price-$"], bins=20)

plt.title("Sold Price Distribution")
plt.xlabel("Sold Price")
plt.ylabel("Number of Cars")

plt.show()


plt.figure(figsize=(8,5))

plt.scatter(df["Purchased Price-$"], df["Sold Price-$"])

plt.title("Purchased Price vs Sold Price")
plt.xlabel("Purchased Price")
plt.ylabel("Sold Price")

plt.show()
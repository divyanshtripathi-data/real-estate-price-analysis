import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df= pd.read_csv('data.csv')
print(df.head())
#Data cleaning
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df = df.drop_duplicates()

#Numeric columns cleaning
df["price"] = df["price"].astype(str).str.replace(',', '').astype(int)
df["area"] = df["area"].astype(str).str.replace(',', '').astype(int)
df["rate_per_sqft"] = df["rate_per_sqft"].astype(str).str.replace(',', '').astype(int)

#Categorical columns cleaning
df["status"] = df["status"].str.strip().str.lower()
df["rera_approval"] = df["rera_approval"].str.strip().str.lower().map({'approved by rera': True, 'not approved by rera': False})
df["flat_type"] = df["flat_type"].str.strip().str.lower()

# Fix spelling variants in company names
df["company_name"] = df["company_name"].str.strip().replace({"Camelliaass": "Camellias", "Cameliaas": "Camellias", "Magnoliaass": "Magnolias", "Magnoliaaa": "Magnolias"})

# Remove unrealistic BHK values (data entry errors)
df = df[df["bhk_count"] <= 10]

df = df.drop_duplicates()
# print(df)
print(df.info())

# Question 1: which is the costliest flat in the dataset
costliest_flat = df.loc[df['price'].idxmax()]
print(f"The costliest flat is a {costliest_flat['bhk_count']} BHK flat located in {costliest_flat['locality']} priced at {costliest_flat['price']/10000000} crores in {costliest_flat['society']} society.")

# Question 2: which locality has the highest average price?
locality_avg_price = df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the highest average price is {locality_avg_price}.")

# Question 3: which locality has the highest rate per sqft?
locality_avg_rate = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the highest average rate per sqft is {locality_avg_rate}.")

# Question 4: Do ready to move properties cost more than under construction properties?
ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean() 
if ready_to_move_avg_price > under_construction_avg_price:
    print(f"Ready to move properties cost more on average ({ready_to_move_avg_price:,.0f}) than under construction properties ({under_construction_avg_price:,.0f}).")
else:
    print(f"Under construction properties cost more on average ({under_construction_avg_price:,.0f}) than ready to move properties ({ready_to_move_avg_price:,.0f}).")

# Question 5: Do RERA approved properties command a price premium?
rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
rera_not_approved_avg_price = df[df['rera_approval'] == False]['price'].mean()

if rera_approved_avg_price > rera_not_approved_avg_price:
    print("RERA-approved properties command a price premium.")
else:
    print("RERA-approved properties do not command a price premium.")

# Question 6: How does area impact price?
# sns.scatterplot(data=df, x='area', y='price')
# plt.show()

# Question 7: Which BHK configuration is the most expensive?
most_expensive_bhk = df.groupby('bhk_count')['rate_per_sqft'].mean().idxmax()
print(f"The most expensive BHK configuration is {most_expensive_bhk} BHK.")

# Question 8: which property type is the costliest?
most_expensive_property_type = df.groupby('flat_type')['rate_per_sqft'].mean().idxmax()
print(f"The costliest property type is {most_expensive_property_type}.")

# Question 9: Do Certain builders price higher?
most_expensive_builder = df.groupby('company_name')['rate_per_sqft'].mean().sort_values(ascending=False).head(5)
print(f"Top 5 companies by average rate per sqft:\n{most_expensive_builder}")

# Question 10: Are larger homes more expensive per sqft?
# Hide the extreme 1% on both axes so the pattern is visible (chart only)
plot_df = df[(df['area'] <= df['area'].quantile(0.99)) & (df['rate_per_sqft'] <= df['rate_per_sqft'].quantile(0.99))]
sns.scatterplot(data=plot_df, x='area', y='rate_per_sqft', s=10, alpha=0.3)
plt.title('Area vs rate per sqft (extreme 1% hidden)')
plt.savefig('area_vs_rate.png', dpi=150, bbox_inches='tight')
plt.show()

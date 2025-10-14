# ============================================================
# 📦 Pandas Gamma Template — Useful DataFrame Utilities
# ============================================================
import pandas as pd
import numpy as np

# 🧪 Sample DataFrame
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, 30, 35, 40, 45],
    "Score": [88, 92, 95, 85, 79],
    "City": ["NY", "LA", "NY", "SF", "LA"]
})

# ============================================================
# 🕵️ 1. Data Inspection
# ============================================================
print("📋 First 5 rows:")
print(df.head())              # Top 5 rows
print("\n📋 Last 5 rows:")
print(df.tail())              # Bottom 5 rows
print("\n📊 DataFrame Info:")
print(df.info())              # Structure
print("\n📈 Summary Statistics:")
print(df.describe())          # Summary stats for numeric cols
print(f"\n📏 DataFrame Shape: {df.shape}")               # (rows, cols)
print(f"\n🏷️ Column Names: {df.columns.tolist()}")    # List of columns
print("\n🔤 Data Types:")
print(df.dtypes)              # Data types of each column
print("\n❌ Missing Values Count:")
print(df.isna().sum())        # Missing values count per column

# ============================================================
# ✨ 2. Selection & Filtering
# ============================================================
print("\n\n🎯 Single Column Selection (Name):")
print(df['Name'])                       # Select single column
print("\n🎯 Multiple Columns Selection (Name, Age):")
print(df[['Name', 'Age']])              # Select multiple columns
print("\n🔍 Filter: Age > 30:")
print(df[df['Age'] > 30])               # Filter rows
print("\n🎯 Access by label (loc[0]):")
print(df.loc[0])                        # Access by index label
print("\n🎯 Access by integer index (iloc[0]):")
print(df.iloc[0])                       # Access by integer index
print("\n🔍 Complex Filter: City='NY' AND Score>85:")
print(df[(df['City'] == 'NY') & (df['Score'] > 85)])  # Multiple conditions

# ============================================================
# 🧮 3. Aggregation & Grouping
# ============================================================
print(f"\n\n🧮 Mean Age: {df['Age'].mean()}")                 # Mean age
print(f"🧮 Max Score: {df['Score'].max()}")                # Max score
print("\n🏙️ Average Score by City:")
print(df.groupby('City')['Score'].mean()) # Average score per city
print("\n🏙️ Multi-Aggregation by City (Mean Age, Max Score):")
print(df.groupby('City').agg({'Age':'mean','Score':'max'}))  # Multi-agg

# ============================================================
# 🧼 4. Cleaning & Transformation
# ============================================================
print("\n\n🧼 Data Transformations:")
df['Name'] = df['Name'].str.upper()     # String transformation
print("✅ Names converted to uppercase")
df['Score_Squared'] = df['Score'] ** 2  # Add new calculated column
print("✅ Added Score_Squared column")
df = df.drop_duplicates()               # Remove duplicates
print("✅ Duplicates removed")
df = df.fillna({'Score': 0})            # Fill NaN
print("✅ NaN values filled")
df = df.rename(columns={'Score':'TestScore'})  # Rename columns
print("✅ 'Score' column renamed to 'TestScore'")
print("\n🧼 Transformed DataFrame:")
print(df)

# ============================================================
# 🧭 5. Sorting & Indexing
# ============================================================
print("\n\n🧭 Sorted by Age (Descending):")
df_sorted = df.sort_values(by='Age', ascending=False)
print(df_sorted)
print("\n🧭 DataFrame with Name as Index:")
df_indexed = df.set_index('Name')
print(df_indexed)

# ============================================================
# 📊 6. Joining & Merging
# ============================================================
print("\n\n📊 Creating Additional DataFrame for Merge:")
extra = pd.DataFrame({
    "Name": ["ALICE", "BOB", "CHARLIE", "DAVID", "EVE"],
    "Department": ["IT", "HR", "Finance", "IT", "HR"]
})
print(extra)
print("\n📊 Merged DataFrame (Left Join on Name):")
merged = pd.merge(df, extra, on='Name', how='left')
print(merged)

# ============================================================
# 🪄 7. Apply & Lambda Magic
# ============================================================
print("\n\n🪄 Applying Lambda Functions:")
df['Age_Double'] = df['Age'].apply(lambda x: x * 2)
print("✅ Added Age_Double column (Age * 2)")
df['City_Length'] = df['City'].map(len)
print("✅ Added City_Length column (length of city name)")
print("\n🪄 DataFrame with New Columns:")
print(df[['Name', 'Age', 'Age_Double', 'City', 'City_Length']])

# ============================================================
# 🛸 8. Exporting & Importing
# ============================================================
print("\n\n🛸 Exporting and Importing Data:")
df.to_csv('data.csv', index=False)     # Save to CSV
print("✅ DataFrame saved to 'data.csv'")
df2 = pd.read_csv('data.csv')          # Load from CSV
print("✅ DataFrame loaded from 'data.csv'")
print(f"📏 Loaded CSV Shape: {df2.shape}")

try:
    df.to_excel('data.xlsx', index=False)  # Save to Excel
    print("✅ DataFrame saved to 'data.xlsx'")
    df3 = pd.read_excel('data.xlsx')       # Load from Excel
    print("✅ DataFrame loaded from 'data.xlsx'")
    print(f"📏 Loaded Excel Shape: {df3.shape}")
except ImportError:
    print("⚠️ Excel operations require openpyxl or xlsxwriter package")

# ============================================================
# 🪙 9. Null & Outlier Handling
# ============================================================
print("\n\n🪙 Data Cleaning:")
original_shape = df.shape
df.dropna(inplace=True)                             # Drop missing rows
print(f"✅ Dropped missing rows. Shape: {original_shape} → {df.shape}")
df = df[df['Age'] < df['Age'].quantile(0.95)]       # Remove outliers (top 5%)
print(f"✅ Removed age outliers (top 5%). Final shape: {df.shape}")

# ============================================================
# 🧠 10. Bonus Tips
# ============================================================
print("\n\n🧠 Bonus Operations:")
print("🎲 Random Sample (2 rows):")
print(df.sample(2))            # Random sample of rows
print("\n🔢 Unique Value Counts per Column:")
print(df.nunique())           # Unique value counts per column
print("\n🏙️ City Value Counts:")
print(df['City'].value_counts())  # Frequency of each category
print("\n💾 Memory Usage:")
print(df.memory_usage(deep=True)) # Memory footprint

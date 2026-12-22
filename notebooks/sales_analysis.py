from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
CHART_DIR = ROOT / "visualizations"
CHART_DIR.mkdir(exist_ok=True)

files = list(DATA_DIR.glob("*.xlsx"))
if not files:
    raise FileNotFoundError("No Excel dataset found in the data folder.")

df = pd.read_excel(files[0])
df.columns = df.columns.str.strip()

print("DATASET INFORMATION")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print(df.head())
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isna().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

for col in ["Sales", "Profit", "Gross Sales", "COGS"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

print("\nTOTAL SALES")
print(df["Sales"].sum())

print("\nTOTAL PROFIT")
print(df["Profit"].sum())

print("\nSALES BY PRODUCT")
print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False))

print("\nSALES BY COUNTRY")
print(df.groupby("Country")["Sales"].sum().sort_values(ascending=False))

print("\nCORRELATION ANALYSIS")
numeric = df.select_dtypes(include="number")
correlation = numeric.corr()
print(correlation)

q1 = df["Sales"].quantile(0.25)
q3 = df["Sales"].quantile(0.75)
iqr = q3 - q1

outliers = df[
    (df["Sales"] < q1 - 1.5 * iqr)
    | (df["Sales"] > q3 + 1.5 * iqr)
]

print("\nPOTENTIAL SALES OUTLIERS:", len(outliers))

# Chart 1: Sales by Product
sales_product = df.groupby("Product")["Sales"].sum().sort_values()
sales_product.plot(kind="barh")
plt.title("Total Sales by Product")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(CHART_DIR / "sales_by_product.png", dpi=150)
plt.close()

# Chart 2: Sales by Country
sales_country = df.groupby("Country")["Sales"].sum().sort_values()
sales_country.plot(kind="barh")
plt.title("Total Sales by Country")
plt.xlabel("Sales")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(CHART_DIR / "sales_by_country.png", dpi=150)
plt.close()

# Chart 3: Monthly Sales Trend
monthly = (
    df.dropna(subset=["Date"])
    .set_index("Date")["Sales"]
    .resample("MS")
    .sum()
)
monthly.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_sales.png", dpi=150)
plt.close()

# Chart 4: Profit by Product
profit_product = df.groupby("Product")["Profit"].sum().sort_values()
profit_product.plot(kind="barh")
plt.title("Total Profit by Product")
plt.xlabel("Profit")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(CHART_DIR / "profit_by_product.png", dpi=150)
plt.close()

# Chart 5: Correlation Heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(correlation, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(CHART_DIR / "correlation_heatmap.png", dpi=150)
plt.close()

print("\nANALYSIS COMPLETED!")
print("Charts saved in:", CHART_DIR)
# Customer Churn Analysis using NumPy and Pandas

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
df = pd.read_csv("customer_churn.csv")

print("Original Dataset:")
print(df.head())

print("\nDataset Information:")
df.info()

# 2. Clean the data

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

# Remove unnecessary spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Convert TotalCharges into numeric format
if "TotalCharges" in df.columns:
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

# 3. Handle missing values

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing numerical values with the median
for col in df.select_dtypes(include=np.number).columns:
    df[col] = df[col].fillna(df[col].median())

# Fill missing categorical values with the mode
for col in df.select_dtypes(include="object").columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 4. Generate summary statistics

print("\nSummary Statistics:")
print(df.describe())

print("\nCategorical Data Summary:")
print(df.describe(include="object"))

# 5. Analyze customer churn

if "Churn" in df.columns:

    # Convert churn values into a consistent format
    df["Churn"] = df["Churn"].astype(str).str.strip().str.lower()

    # Calculate churn count and percentage
    churn_count = df["Churn"].value_counts()

    churn_percentage = (
        df["Churn"].value_counts(normalize=True) * 100
    )

    print("\nChurn Count:")
    print(churn_count)

    print("\nChurn Percentage:")
    print(churn_percentage.round(2))

    # 6. Visualize churn distribution
    sns.countplot(data=df, x="Churn")
    plt.title("Customer Churn Distribution")
    plt.xlabel("Churn")
    plt.ylabel("Number of Customers")
    plt.show()

    # 7. Analyze churn by contract type
    if "Contract" in df.columns:
        churn_contract = pd.crosstab(
            df["Contract"], df["Churn"], normalize="index"
        ) * 100

        print("\nChurn Percentage by Contract:")
        print(churn_contract.round(2))

        churn_contract.plot(kind="bar", stacked=True)
        plt.title("Churn by Contract Type")
        plt.xlabel("Contract Type")
        plt.ylabel("Percentage of Customers")
        plt.xticks(rotation=0)
        plt.show()

    # 8. Analyze churn by monthly charges
    if "MonthlyCharges" in df.columns:
        sns.boxplot(
            data=df,
            x="Churn",
            y="MonthlyCharges"
        )

        plt.title("Monthly Charges vs Customer Churn")
        plt.xlabel("Churn")
        plt.ylabel("Monthly Charges")
        plt.show()

        print("\nAverage Monthly Charges by Churn:")
        print(df.groupby("Churn")["MonthlyCharges"].mean())

    # 9. Analyze churn by tenure
    if "tenure" in df.columns:
        sns.boxplot(
            data=df,
            x="Churn",
            y="tenure"
        )

        plt.title("Customer Tenure vs Churn")
        plt.xlabel("Churn")
        plt.ylabel("Tenure (Months)")
        plt.show()

        print("\nAverage Tenure by Churn:")
        print(df.groupby("Churn")["tenure"].mean())

    # 10. Correlation analysis
    numeric_df = df.select_dtypes(include=np.number)

    correlation = numeric_df.corr()

    print("\nCorrelation Matrix:")
    print(correlation)

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Correlation Heatmap")
    plt.show()

    # 11. Identify significant patterns
    print("\nImportant Churn Patterns:")

    if "Contract" in df.columns:
        contract_churn = (
            df.groupby("Contract")["Churn"]
            .apply(lambda x: (x == "yes").mean() * 100)
        )

        print("\nChurn Rate by Contract Type:")
        print(contract_churn.round(2))

    if "MonthlyCharges" in df.columns:
        charges_churn = df.groupby("Churn")["MonthlyCharges"].mean()
        print("\nAverage Monthly Charges:")
        print(charges_churn.round(2))

    if "tenure" in df.columns:
        tenure_churn = df.groupby("Churn")["tenure"].mean()
        print("\nAverage Customer Tenure:")
        print(tenure_churn.round(2))

else:
    print("The dataset does not contain a Churn column.")
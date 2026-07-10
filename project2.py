import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
try:
    df = pd.read_csv('cleaned_dataset.csv')
    print("Dataset loaded successfully.")
    print(f"Dimensions: {df.shape[0]} rows, {df.shape[1]} columns\n")
except FileNotFoundError:
    print("Error: Could not find 'cleaned_dataset.csv'. Check the file path.")

print("--- Data Info ---")
print(df.info())

print("\n--- Descriptive Statistics ---")
summary = df.describe()
print(summary)
numeric_cols = df.select_dtypes(include=[np.number]).columns

print("\n--- Distribution Profiling ---")
for col in numeric_cols:
    skew = df[col].skew()
    mean_val = df[col].mean()
    median_val = df[col].median()
    
    print(f"\nColumn: {col}")
    print(f"  Mean: {mean_val:.2f}")
    print(f"  Median: {median_val:.2f}")
    print(f"  Skewness: {skew:.2f}")
    
    if abs(skew) < 0.5:
        print("  Distribution shape: Symmetrical")
        print("  Note: Mean is reliable for central tendency summary.")
    else:
        print("  Distribution shape: Skewed")
        print("  Note: Outliers present. Rely on the Median for central summary.")

print("\n--- Outlier Detection ---")
for col in numeric_cols:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    
    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
    print(f"  {col}: Found {len(outliers)} outlier rows outside [{lower_bound:.2f}, {upper_bound:.2f}]")

print("\nGenerating distribution plots...")
for col in numeric_cols:
    plt.figure()
    
    sns.histplot(df[col], kde=True, color="teal")
    
    plt.axvline(df[col].mean(), color='r', linestyle='--', linewidth=2, label=f"Mean ({df[col].mean():.2f})")
    plt.axvline(df[col].median(), color='b', linestyle='-', linewidth=2, label=f"Median ({df[col].median():.2f})")
    
    plt.title(f"Data Distribution: {col}")
    plt.xlabel(col)
    plt.ylabel("Count")
    plt.legend()
    plt.tight_layout()

    plt.savefig(f'{col}_distribution.png')
    plt.close()

print("All distribution charts saved as PNG images.")
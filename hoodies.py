import pandas as pd

df = pd.read_csv("Books.csv")

data = {
    "Age": [15, 16, 16, 17, 18, 18, 18, 19],
    "Height": [150, 160, 165, 170, 172, 168, 174, 180],
    "Gender": ["F", "M", "F", "M", "F", "F", "M", "M"]
}
df = pd.DataFrame(data)

print("Variable Types:")
for column in df.columns:
    if pd.api.types.is_numeric_dtype(df[column]):
        print(f"{column}: Numeric")
    else:
        print(f"{column}: Categorical")
print("\n")

print("Statistical Measures:")
for column in df.select_dtypes(include=['number']).columns:
    mean_val = df[column].mean()
    median_val = df[column].median()
    mode_val = df[column].mode().tolist()
    
    print(f"{column}:")
    print(f"  Mean = {mean_val}")
    print(f"  Median = {median_val}")
    print(f"  Mode = {mode_val}")
    print()
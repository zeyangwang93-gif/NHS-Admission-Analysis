import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load data
# Ensure your Excel file has English headers
data = pd.read_excel('data.xlsx')

# 2. Transform data format
# Index: Row labels, Columns: X-axis labels, Values: Data to fill cells
pivot_data = data.pivot(index="ICD-10 Chapter", columns="Year", values="Change vs 2018 (%)")

# 3. Sorting: Descending by 2020 deviation to create a clear narrative flow
pivot_data = pivot_data.sort_values(by=2020, ascending=False)

# 4. Set styling and figure size
sns.set_theme(style="white")
plt.figure(figsize=(13, 10))

# 5. Plot the professional heatmap
ax = sns.heatmap(
    pivot_data,
    annot=True,          # Show values in cells
    fmt=".2f",           # Format to 2 decimal places
    cmap="RdBu_r",       # Red-Blue diverging palette for contrast
    center=0,            # Ensure zero (no change) is pure white
    linewidths=.5,       # Add thin white lines between cells
    cbar_kws={'label': 'Deviation from 2018 Baseline (%)'},
    annot_kws={"size": 9}
)

# 6. Aesthetic optimization
plt.title("Structural Shift in NHS Admissions: 2018-2023", fontsize=18, pad=25, fontweight='bold', loc='left')
plt.xlabel("Observation Year", fontsize=12, labelpad=15)
plt.ylabel("ICD-10 Categorical Chapters", fontsize=12, labelpad=15)

# Remove unnecessary axis ticks for a minimalist look
plt.tick_params(axis='both', which='both', length=0)

# 7. Export high-quality image
plt.tight_layout()
plt.savefig("Final_Academic_Heatmap.png", dpi=300, bbox_inches='tight')
print("✅ Success! Please check Final_Academic_Heatmap.png. The visualization is professional and clean.")
plt.show()
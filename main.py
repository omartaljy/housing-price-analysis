import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import warnings
warnings.filterwarnings("ignore")
df =pd.read_csv('C:/Users/HP/OneDrive/Desktop/Project Analysis/house-data.csv')
# ============================================================
# DATA (same structure as your project)
# ============================================================
np.random.seed(42)
n = 500

df = pd.DataFrame({
    "price": np.random.uniform(100000, 2000000, n),
    "city": np.random.choice(["Seattle","Bellevue","Redmond","Kirkland","Issaquah"], n),
    "sqft_living": np.random.uniform(800, 5000, n),
    "price_per_sqft": np.random.uniform(100, 500, n),
    "waterfront": np.random.choice([0,1], n, p=[0.9,0.1]),
    "bedrooms": np.random.choice([1,2,3,4,5], n),
    "condition": np.random.choice([1,2,3,4,5], n),
    "house_age": np.random.uniform(0,50,n),
    "month_name": np.random.choice([
        "January","February","March","April","May","June",
        "July","August","September","October","November","December"
    ], n)
})

# ============================================================
# STYLE SYSTEM (Dashboard Design System)
# ============================================================
sns.set_theme(style="white")

COLORS = {
    "blue": "#2563EB",
    "green": "#059669",
    "red": "#DC2626",
    "gray": "#94A3B8",
    "amber": "#F59E0B"
}

def money(x, pos=None):
    if x >= 1e6:
        return f"${x/1e6:.1f}M"
    elif x >= 1e3:
        return f"${x/1e3:.0f}K"
    return f"${x:.0f}"

fmt = FuncFormatter(money)

# ============================================================
# CORE ENGINE
# ============================================================
def style(ax, title, xlabel="", ylabel="", grid=True):
    ax.set_title(title, loc="left", fontsize=14, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    if grid:
        ax.grid(True, axis="y", linestyle="--", alpha=0.3)
    else:
        ax.grid(False)

def annotate_bars(ax, fmt_type="money"):
    for container in ax.containers:
        labels = []
        for v in container.datavalues:
            if fmt_type == "money":
                labels.append(money(v))
            else:
                labels.append(f"{v:.0f}")

        ax.bar_label(container, labels=labels,
                     fontsize=10, color="#111827", padding=3)

# ============================================================
# 1. PRICE DISTRIBUTION (Business View)
# ============================================================
fig, ax = plt.subplots(figsize=(8,4))

sns.histplot(df["price"], kde=True,
             color=COLORS["blue"], bins=30, ax=ax)

ax.axvline(df["price"].median(),
           color=COLORS["red"], linestyle="--", linewidth=2)

ax.text(df["price"].median(),
        ax.get_ylim()[1]*0.9,
        f"Median: {money(df['price'].median())}",
        color=COLORS["red"], fontsize=9, fontweight="bold")

ax.xaxis.set_major_formatter(fmt)
style(ax, "Price Distribution")
plt.tight_layout()
plt.show()

# ============================================================
# 2. TOP CITIES (Gradient Encoding)
# ============================================================
top_cities = df.groupby("city")["price"].mean().sort_values(ascending=True)

fig, ax = plt.subplots(figsize=(9,4))

colors = sns.color_palette("Blues", len(top_cities))

ax.barh(top_cities.index, top_cities.values,
        color=colors, edgecolor="white")

ax.xaxis.set_major_formatter(fmt)
annotate_bars(ax)

style(ax, "Average Price by City")
plt.tight_layout()
plt.show()

# ============================================================
# 3. PRICE PER SQFT
# ============================================================
top_sqft = df.groupby("city")["price_per_sqft"].mean().sort_values()

fig, ax = plt.subplots(figsize=(9,4))

ax.barh(top_sqft.index, top_sqft.values,
        color=sns.color_palette("viridis", len(top_sqft)))

annotate_bars(ax, fmt_type="number")
style(ax, "Price per Sqft by City")
plt.tight_layout()
plt.show()

# 4. WATERFRONT INSIGHT (Storytelling Layer)
# ============================================================
wf = df.groupby("waterfront")["price"].mean()

fig, ax = plt.subplots(figsize=(6,4))

ax.bar(["No Waterfront","Waterfront"], wf.values,
       color=[COLORS["gray"], COLORS["blue"]])

annotate_bars(ax)

# Insight annotation (KEY UPGRADE)
diff = (wf[1] - wf[0]) / wf[0] * 100

ax.annotate(f"+{diff:.1f}% premium",
            xy=(1, wf[1]),
            xytext=(0.4, wf[1]*1.1),
            arrowprops=dict(arrowstyle="->",
                            color=COLORS["blue"], lw=2),
            fontsize=10, fontweight="bold",
            color=COLORS["blue"])

style(ax, "Waterfront Impact on Price")
plt.tight_layout()
plt.show()

# ============================================================
# 5. BEDROOMS (Gradient + Clean labels)
# ============================================================
bed = df.groupby("bedrooms")["price"].mean()

fig, ax = plt.subplots(figsize=(7,4))

ax.bar(bed.index, bed.values,
       color=sns.color_palette("Blues", len(bed)))

ax.xaxis.set_major_formatter(fmt)
annotate_bars(ax)

style(ax, "Price by Bedrooms", xlabel="Bedrooms")
plt.tight_layout()
plt.show()

# ============================================================
# 6. CONDITION (Semantic Mapping)
# ============================================================
cond_map = {1:"Poor",2:"Fair",3:"Avg",4:"Good",5:"Excellent"}

cond = df.groupby("condition")["price"].mean()
cond.index = cond.index.map(cond_map)

fig, ax = plt.subplots(figsize=(7,4))

ax.bar(cond.index, cond.values,
       color=sns.color_palette("Greens", len(cond)))

annotate_bars(ax)
style(ax, "Condition Impact on Price")
plt.tight_layout()
plt.show()

# ============================================================
# 7. MONTHLY TREND (Sorted + Clean)
# ============================================================
month = df.groupby("month_name")["price"].mean()

fig, ax = plt.subplots(figsize=(9,4))

ax.bar(month.index, month.values,
       color=sns.color_palette("coolwarm", len(month)))

ax.tick_params(axis="x", rotation=35)

annotate_bars(ax)

style(ax, "Monthly Price Trend")
plt.tight_layout()
plt.show()

# ============================================================
# 8. CORRELATION MATRIX (Professional Masked View)
# ============================================================
cols = ["price","sqft_living","bedrooms","condition","price_per_sqft"]
corr = df[cols].corr()

mask = np.triu(np.ones_like(corr, dtype=bool))

fig, ax = plt.subplots(figsize=(7,6))

sns.heatmap(corr,
            mask=mask,
            annot=True,
            cmap="RdBu_r",
            center=0,
            vmin=-0.3, vmax=0.3,
            linewidths=0.5,
            square=True,
            ax=ax,
            cbar_kws={"shrink":0.7})

# readability tuning
for t in ax.texts:
    val = float(t.get_text())
    t.set_color("white" if abs(val) > 0.5 else "#111827")

style(ax, "Feature Correlation Matrix", grid=False)
plt.tight_layout()
plt.show()

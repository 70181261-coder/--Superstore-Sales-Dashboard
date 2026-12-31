import matplotlib.pyplot as plt
import seaborn as sns

# Consistent Theme & Styling
sns.set_theme(style="whitegrid")
PALETTE = ["#2E86AB", "#F18F01", "#C73E1D", "#3B1F2B", "#44AF69", "#8E44AD"]
PRIMARY_COLOR = "#2E86AB"
SECONDARY_COLOR = "#F18F01"


# 1. Pie Chart
def plot_pie_chart(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    counts = df["Category"].value_counts()
    ax.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=PALETTE[:len(counts)],
        wedgeprops={"edgecolor": "white", "linewidth": 1.5}
    )
    ax.set_title("Order Share by Category (Pie Chart)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    return fig


# 2. Histogram
def plot_histogram(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.histplot(df["Sales"], bins=30, kde=True, color=PRIMARY_COLOR, ax=ax)
    ax.set_title("Distribution of Sales (Histogram)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Sales ($)")
    ax.set_ylabel("Frequency")
    fig.tight_layout()
    return fig


# 3. Line Chart
def plot_line_chart(df):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    monthly = df.set_index("Order Date").resample("ME")["Sales"].sum()
    ax.plot(monthly.index, monthly.values, color=PRIMARY_COLOR, linewidth=2, marker="o", markersize=3)
    ax.set_title("Monthly Sales Trend Over Time (Line Chart)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Order Date")
    ax.set_ylabel("Total Sales ($)")
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig


# 4. Bar Chart
def plot_bar_chart(df):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    subcat = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(10)
    sns.barplot(x=subcat.values, y=subcat.index, palette="Blues_r", hue=subcat.index, legend=False, ax=ax)
    ax.set_title("Top 10 Sub-Categories by Sales (Bar Chart)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Total Sales ($)")
    ax.set_ylabel("Sub-Category")
    fig.tight_layout()
    return fig


# 5. Scatter Plot
def plot_scatter_plot(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.scatterplot(
        data=df,
        x="Sales",
        y="Profit",
        hue="Category",
        palette=PALETTE[:df["Category"].nunique()],
        alpha=0.7,
        ax=ax
    )
    ax.axhline(0, color="red", linestyle="--", linewidth=1)
    ax.set_title("Sales vs Profit by Category (Scatter Plot)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Sales ($)")
    ax.set_ylabel("Profit ($)")
    ax.legend(title="Category", fontsize=8)
    fig.tight_layout()
    return fig


# 6. Box Plot
def plot_box_plot(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.boxplot(
        data=df,
        x="Category",
        y="Discount",
        hue="Category",
        palette=PALETTE[:df["Category"].nunique()],
        legend=False,
        ax=ax
    )
    ax.set_title("Discount Spread by Category (Box Plot)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Discount")
    fig.tight_layout()
    return fig


# 7. Heatmap (Correlation Matrix)
def plot_heatmap(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    num_cols = df[["Sales", "Quantity", "Discount", "Profit"]].corr()
    sns.heatmap(num_cols, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5, ax=ax)
    ax.set_title("Correlation Matrix of Numeric Features (Heatmap)", fontsize=12, fontweight="bold")
    fig.tight_layout()
    return fig


# 8. Area Chart
def plot_area_chart(df):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    monthly_cum = df.set_index("Order Date").resample("ME")["Sales"].sum().cumsum()
    ax.fill_between(monthly_cum.index, monthly_cum.values, color=PRIMARY_COLOR, alpha=0.35)
    ax.plot(monthly_cum.index, monthly_cum.values, color=PRIMARY_COLOR, linewidth=2)
    ax.set_title("Cumulative Sales Over Time (Area Chart)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Order Date")
    ax.set_ylabel("Cumulative Sales ($)")
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig


# 9. Count Plot
def plot_count_plot(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.countplot(
        data=df,
        x="Ship Mode",
        order=df["Ship Mode"].value_counts().index,
        hue="Ship Mode",
        palette=PALETTE[:df["Ship Mode"].nunique()],
        legend=False,
        ax=ax
    )
    ax.set_title("Orders Count by Ship Mode (Count Plot)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Ship Mode")
    ax.set_ylabel("Number of Orders")
    fig.tight_layout()
    return fig


# 10. Violin Plot
def plot_violin_plot(df):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    sns.violinplot(
        data=df,
        x="Segment",
        y="Quantity",
        hue="Segment",
        palette=PALETTE[:df["Segment"].nunique()],
        legend=False,
        ax=ax
    )
    ax.set_title("Quantity Distribution by Segment (Violin Plot)", fontsize=12, fontweight="bold")
    ax.set_xlabel("Customer Segment")
    ax.set_ylabel("Quantity")
    fig.tight_layout()
    return fig
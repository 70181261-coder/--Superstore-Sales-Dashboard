import pandas as pd
import streamlit as st
from filters import apply_filters
from charts import (
    plot_pie_chart,
    plot_histogram,
    plot_line_chart,
    plot_bar_chart,
    plot_scatter_plot,
    plot_box_plot,
    plot_heatmap,
    plot_area_chart,
    plot_count_plot,
    plot_violin_plot,
)

# Page Config
st.set_page_config(
    page_title="Superstore Sales Dashboard",
    page_icon="📊",
    layout="wide",
)


@st.cache_data
def load_data():
    df = pd.read_csv("data/superstore.csv", encoding="latin1")
    # Basic Data Cleaning
    df = df.drop_duplicates()
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")
    df = df.dropna(subset=["Order Date", "Sales", "Profit", "Category"])
    return df


df = load_data()

# Title & Description
st.title("📊 Superstore Sales Analytics Dashboard")
st.markdown(
    "Explore interactive sales, profit, discounts, and order trends across regions, categories, and customer segments. Use the sidebar filters to dynamically update all charts and KPIs."
)
st.divider()

# Apply Sidebar Filters
filtered_df = apply_filters(df)

if filtered_df.empty:
    st.warning("No records match your selected filters. Please adjust or reset the filters.")
    st.stop()

# KPI Cards at the Top
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
with kpi1:
    st.metric("Total Records", f"{len(filtered_df):,}")
with kpi2:
    st.metric("Total Sales", f"${filtered_df['Sales'].sum():,.2f}")
with kpi3:
    st.metric("Avg Profit / Order", f"${filtered_df['Profit'].mean():,.2f}")
with kpi4:
    st.metric("Highest Single Sale", f"${filtered_df['Sales'].max():,.2f}")

st.divider()

# Section 1: Time Series Trends
st.subheader("📈 Sales Trends Over Time")
col1, col2 = st.columns(2)
with col1:
    st.pyplot(plot_line_chart(filtered_df))
with col2:
    st.pyplot(plot_area_chart(filtered_df))

# Section 2: Category & Product Breakdown
st.subheader("🛒 Category & Product Breakdown")
col3, col4 = st.columns(2)
with col3:
    st.pyplot(plot_bar_chart(filtered_df))
with col4:
    st.pyplot(plot_pie_chart(filtered_df))

# Section 3: Distributions & Counts
st.subheader("📊 Distributions & Frequencies")
col5, col6 = st.columns(2)
with col5:
    st.pyplot(plot_histogram(filtered_df))
with col6:
    st.pyplot(plot_count_plot(filtered_df))

# Section 4: Spread, Relationships & Density
st.subheader("🔍 Deep Dive: Spread & Relationships")
col7, col8 = st.columns(2)
with col7:
    st.pyplot(plot_box_plot(filtered_df))
with col8:
    st.pyplot(plot_violin_plot(filtered_df))

# Section 5: Correlations & Scatter
st.subheader("🔗 Correlations & Profitability")
col9, col10 = st.columns(2)
with col9:
    st.pyplot(plot_scatter_plot(filtered_df))
with col10:
    st.pyplot(plot_heatmap(filtered_df))

# Raw Data Preview
with st.expander("View Filtered Data Table"):
    st.dataframe(filtered_df.head(50), use_container_width=True)
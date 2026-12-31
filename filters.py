import pandas as pd
import streamlit as st


def apply_filters(df):
    """
    Sidebar mein saare required filters banata hai aur filtered DataFrame return karta hai.
    """
    st.sidebar.header("Filter Dashboard")

    # Reset button logic using session_state
    if st.sidebar.button("Reset / Clear Filters", use_container_width=True):
        st.session_state.clear()
        st.rerun()

    filtered_df = df.copy()

    # 1. Date / Time Range Filter
    if "Order Date" in filtered_df.columns:
        min_date = filtered_df["Order Date"].min().date()
        max_date = filtered_df["Order Date"].max().date()
        date_range = st.sidebar.date_input(
            "Order Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
            key="date_filter"
        )
        if len(date_range) == 2:
            start_date, end_date = date_range
            filtered_df = filtered_df[
                (filtered_df["Order Date"].dt.date >= start_date)
                & (filtered_df["Order Date"].dt.date <= end_date)
            ]

    # 2. Category Filter (Dropdown)
    if "Category" in filtered_df.columns:
        categories = ["All"] + sorted(filtered_df["Category"].dropna().unique().tolist())
        selected_category = st.sidebar.selectbox(
            "Category",
            options=categories,
            index=0,
            key="category_filter"
        )
        if selected_category != "All":
            filtered_df = filtered_df[filtered_df["Category"] == selected_category]

    # 3. Multi-Select Filter (Region)
    if "Region" in filtered_df.columns:
        regions = sorted(filtered_df["Region"].dropna().unique().tolist())
        selected_regions = st.sidebar.multiselect(
            "Region (Multi-Select)",
            options=regions,
            default=regions,
            key="region_filter"
        )
        if selected_regions:
            filtered_df = filtered_df[filtered_df["Region"].isin(selected_regions)]

    # 4. Numerical Range Slider (Sales)
    if "Sales" in filtered_df.columns and not filtered_df.empty:
        min_sales = float(df["Sales"].min())
        max_sales = float(df["Sales"].max())
        sales_range = st.sidebar.slider(
            "Sales Range ($)",
            min_value=min_sales,
            max_value=max_sales,
            value=(min_sales, max_sales),
            key="sales_filter"
        )
        filtered_df = filtered_df[
            (filtered_df["Sales"] >= sales_range[0])
            & (filtered_df["Sales"] <= sales_range[1])
        ]

    # 5. Search / Text Filter (Product Name)
    if "Product Name" in filtered_df.columns:
        search_text = st.sidebar.text_input(
            "Search Product Name",
            value="",
            placeholder="e.g. Chair, Phone, Table...",
            key="search_filter"
        )
        if search_text.strip():
            filtered_df = filtered_df[
                filtered_df["Product Name"]
                .astype(str)
                .str.contains(search_text.strip(), case=False, na=False)
            ]

    return filtered_df
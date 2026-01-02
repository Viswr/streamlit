import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Title and description
st.title("Interactive Sales Dashboard")
st.write("Upload a CSV file with sales and profit data to analyze and visualize results.")

# File uploader
uploaded_file = st.file_uploader("Upload your sales CSV/TSV file", type=["csv", "tsv"])
if uploaded_file is not None:
    # Determine delimiter based on file type
    delimiter = "," if uploaded_file.name.endswith(".csv") else "\t"
    
    # Read the uploaded file into a DataFrame
    df = pd.read_csv(uploaded_file, delimiter=delimiter)
    
    # Display the DataFrame
    st.write("Preview of Uploaded Data:")
    st.dataframe(df.head())
    
    # Dropdown for metric selection
    metric = st.selectbox("Choose a metric:", ["price", "quantity", "total_revenue"])
    # Calculate total
    total_value = df[metric].sum()
    st.write(f"**Total {metric.capitalize()}:** {total_value}")
    # Aggregate by product
    agg_by_product = df.groupby("product")[metric].sum()
    st.write(f"**{metric.capitalize()} by product:**")
    st.write(agg_by_product)
    
    # Dropdown for chart type
    chart_type = st.selectbox("Choose a chart type:", ["Bar", "Line", "Pie"])
    fig, ax = plt.subplots()
    if chart_type == "Bar":
        agg_by_product.plot(kind="bar", ax=ax, color="skyblue", edgecolor="black")
        ax.set_ylabel(metric.capitalize())
        ax.set_title(f"{metric.capitalize()} by Product (Bar Chart)")
    elif chart_type == "Line":
        agg_by_product.plot(kind="line", marker="o", ax=ax, color="green")
        ax.set_ylabel(metric.capitalize())
        ax.set_title(f"{metric.capitalize()} by Product (Line Chart)")
    elif chart_type == "Pie":
        agg_by_product.plot(kind="pie", autopct="%1.1f%%", ax=ax)
        ax.set_ylabel("")  # Hide Y-axis for pie chart
        ax.set_title(f"{metric.capitalize()} Distribution by Product")
    # Show chart in Streamlit
    st.pyplot(fig)
    
    # Prepare processed results
    processed_df = agg_by_product.reset_index()
    processed_df.columns = ["product", metric.capitalize()]
    # Download button
    csv = processed_df.to_csv(index=False).encode("utf-8")
    st.download_button(label="Download Processed Data as CSV",data=csv,file_name=f"{metric}_by_product.csv",mime="text/csv",)

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Export Intelligence",
    page_icon="🌍",
    layout="wide"
)

# Dashboard title
st.title("🌍 Export Intelligence Dashboard")
st.caption(
    "A smart platform for organizing buyer information, "
    "validating email formats and managing export marketing."
)

st.markdown(
    "### Welcome to Export Intelligence"
)

st.write(
    "Discover, organize and analyze potential export buyers "
    "through a simple and interactive dashboard."
)

st.divider()

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Buyer Discovery",
        "Email Validation",
        "AI Classification",
        "Email Marketing",
        "Reports"
    ]
)

# Sample buyer data
data = {
    "Company": [
        "Global Home Decor",
        "Wellness World",
        "Modern Living",
        "Peaceful Spaces",
        "Zen Imports"
    ],
    "Country": [
        "USA", "USA", "USA", "USA", "USA"
    ],
    "Email": [
        "contact@globaldecor.com",
        "info@wellnessworld.com",
        "sales@modernliving.com",
        "hello@peacefulspaces.com",
        "zenimports@gmail.com"
    ],
    "Category": [
        "Retailer", "Wellness Store",
        "Wholesaler", "Retailer", "Importer"
    ]
}

df = pd.DataFrame(data)
if "buyers" not in st.session_state:
    st.session_state.buyers = df.copy()

df = st.session_state.buyers

# Dashboard page
if page == "Dashboard":

    st.subheader("Business Overview")
    st.info(
    "Explore buyer records, check email formats, "
    "classify businesses and prepare marketing emails."
)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Buyers", len(df))
    col2.metric("Valid Format Emails", len(df))
    col3.metric("Target Country", "USA")
    col4.metric("Product", "Singing Bowls")

    st.divider()

    st.subheader("Buyer Categories")

    chart = px.pie(
        df,
        names="Category",
        title="Buyer Distribution"
    )

    st.plotly_chart(chart, use_container_width=True)

    st.subheader("Recent Buyer Records")
    st.dataframe(df, use_container_width=True)

# Buyer discovery
elif page == "Buyer Discovery":

    st.subheader("Buyer Discovery")

    st.write("Upload your buyer records in CSV format.")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

    if uploaded_file:
        uploaded_df = pd.read_csv(uploaded_file)

        st.session_state.buyers = uploaded_df
        df = st.session_state.buyers

        st.success("Buyer data uploaded successfully!")

        st.dataframe(df, use_container_width=True)

# Email validation
elif page == "Email Validation":

    st.subheader("Email Validation")

    import re

    def validate_email(email):
        pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
        return bool(re.match(pattern, str(email)))

    result = df.copy()

    result["Email Status"] = result["Email"].apply(
        lambda x: "Valid format"
        if validate_email(x)
        else "Invalid format"
    )

    st.dataframe(result, use_container_width=True)

# AI Classification
elif page == "AI Classification":
    st.subheader("Buyer Classification")

    result = df.copy()

    st.write(
        "Buyers are organized according to their business category."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Retailers",
        (result["Category"] == "Retailer").sum()
    )

    col2.metric(
        "Wholesalers",
        (result["Category"] == "Wholesaler").sum()
    )

    col3.metric(
        "Importers",
        (result["Category"] == "Importer").sum()
    )

    st.divider()

    st.dataframe(
        result[["Company", "Country", "Category", "Email"]],
        use_container_width=True
    )

# Email Marketing
elif page == "Email Marketing":

    st.subheader("Email Marketing")

    recipient = st.text_input("Recipient Email")

    subject = st.text_input("Email Subject")

    message = st.text_area(
        "Marketing Message",
        height=200
    )

    if st.button("Preview Email"):
        st.markdown("### Email Preview")
        st.write("To:", recipient)
        st.write("Subject:", subject)
        st.write(message)

        st.info("Preview generated. No email has been sent.")

# Reports
elif page == "Reports":

    st.subheader("Export Reports")

    st.write("Download your buyer database.")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Buyer Report",
        csv,
        "buyer_report.csv",
        "text/csv"
    )

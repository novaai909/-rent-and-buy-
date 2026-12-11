
import streamlit as st
from supabase import create_client, Client

st.set_page_config(
    page_title="RENT & BUY",
    page_icon="🛍️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f4f7f5;
}
.main-title {
    color: #174b3b;
    font-size: 38px;
    font-weight: 800;
}
.subtitle {
    color: #64748b;
    font-size: 17px;
}
div.stButton > button {
    background: #176b4a;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def connect_supabase():
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)

st.markdown(
    '<div class="main-title">RENT & BUY 🛍️</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Buy Smart. Rent Easy. Sell Anything.</div>',
    unsafe_allow_html=True
)

st.divider()

search = st.text_input(
    "🔎 Search products",
    placeholder="Search mobile, laptop, furniture..."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.button("🛒 BUY PRODUCTS", use_container_width=True)

with col2:
    st.button("🏠 RENT PRODUCTS", use_container_width=True)

with col3:
    st.button("➕ SELL YOUR PRODUCT", use_container_width=True)

st.divider()
st.subheader("Explore Categories")

categories = [
    "📱 Electronics",
    "🛋️ Furniture",
    "📚 Books",
    "🚲 Sports",
    "👕 Fashion",
    "🏠 Home Appliances"
]

cols = st.columns(3)
for i, category in enumerate(categories):
    with cols[i % 3]:
        st.button(category, use_container_width=True)

st.divider()
st.subheader("Latest Products")

try:
    supabase: Client = connect_supabase()

    response = (
        supabase.table("products")
        .select("*")
        .eq("status", "active")
        .order("created_at", desc=True)
        .execute()
    )

    products = response.data

    if search:
        products = [
            p for p in products
            if search.lower() in p["name"].lower()
        ]

    if products:
        cols = st.columns(3)

        for i, product in enumerate(products):
            with cols[i % 3]:
                st.markdown("### " + product["name"])
                st.write(product["category"])
                st.write("₹" + str(product["price"]))
                st.caption(
                    "Listing: " + product["listing_type"].upper()
                )
    else:
        st.info("No products listed yet. Be the first to list a product!")

    st.success("Database connected successfully!")

except Exception as e:
    st.error("Database connection failed. Please check Secrets and settings.")
    st.caption(str(e))

st.divider()
st.caption("© 2026 RENT & BUY | Marketplace")

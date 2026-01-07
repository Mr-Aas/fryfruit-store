import streamlit as st
from PIL import Image
import base64
import os

# Page Configuration
st.set_page_config(
    page_title="Istkhar Kirana Store",
    page_icon="🥥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Function to encode image to base64 for CSS background
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# --- Custom CSS for Professional UI ---
# Load background image
try:
    back_img_ext = "png"
    back_img_path = "assets/background_gold.png"
    if os.path.exists(back_img_path):
        bin_str = get_base64_of_bin_file(back_img_path)
        background_style = f"""
            <style>
            .stApp {{
                background-image: url("data:image/{back_img_ext};base64,{bin_str}");
                background-size: cover;
                background-attachment: fixed;
            }}
            </style>
        """
        st.markdown(background_style, unsafe_allow_html=True)
except Exception as e:
    pass # Fallback to default if image fails

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    /* Navbar Styling */
    .navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background-color: rgba(44, 62, 80, 0.95);
        padding: 15px 40px;
        border-radius: 10px;
        margin-bottom: 20px;
        border-bottom: 2px solid #d4af37;
    }
    
    .nav-brand {
        color: #d4af37;
        font-size: 1.5rem;
        font-weight: bold;
        text-decoration: none;
    }

    .nav-links {
        display: flex;
        gap: 20px;
    }

    .nav-item {
        color: white;
        text-decoration: none;
        font-size: 1rem;
        transition: color 0.3s;
    }

    .nav-item:hover {
        color: #d4af37;
    }
    
    .login-btn {
        background-color: #d4af37;
        color: #2c3e50;
        padding: 8px 20px;
        border-radius: 20px;
        text-decoration: none;
        font-weight: bold;
        transition: all 0.3s;
    }
    
    .login-btn:hover {
        background-color: white;
        box-shadow: 0 0 10px #d4af37;
    }

    /* Main Header */
    .main-header {
        background: rgba(255, 255, 255, 0.9);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        backdrop-filter: blur(4px);
        margin-bottom: 2rem;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-bottom: 3px solid #d4af37;
    }

    .main-title {
        color: #2c3e50;
        font-size: 3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }

    .welcome-text {
        color: #555;
        font-size: 1.2rem;
        font-style: italic;
    }

    /* Product Card Styling */
    .product-card {
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        text-align: center;
        height: 100%;
        border: 1px solid #f0f0f0;
        margin-bottom: 20px;
    }

    .product-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.15);
        border-color: #d4af37;
    }

    .product-name {
        font-size: 1.25rem;
        font-weight: 600;
        color: #333;
        margin-top: 15px;
        margin-bottom: 10px;
    }

    .product-price {
        color: #d4af37; /* Gold color for price */
        font-size: 1.1rem;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .product-desc {
        color: #666;
        font-size: 0.9rem;
        line-height: 1.4;
    }
    
    .buy-btn {
        background-color: #2c3e50;
        color: white;
        padding: 8px 20px;
        border-radius: 20px;
        text-decoration: none;
        font-size: 0.9rem;
        transition: background-color 0.3s;
        display: inline-block;
        margin-top: 10px;
    }
    
    .buy-btn:hover {
        background-color: #d4af37;
        color: white;
    }

    /* Remove default streamlit padding at top */
    .block-container {
        padding-top: 1rem;
    }
    
    /* Image styling within cards to ensure consistency */
    .card-img {
        width: 100%;
        border-radius: 10px;
        height: 200px;
        object-fit: cover;
    }
</style>
""", unsafe_allow_html=True)

# --- Navbar ---
st.markdown("""
<div class="navbar">
    <div class="nav-brand">ISTKHAR KIRANA</div>
    <div class="nav-links">
        <a href="#" class="nav-item">Home</a>
        <a href="#" class="nav-item">Shop</a>
        <a href="#" class="nav-item">Contact</a>
        <a href="#" class="nav-item">Cart 🛒</a>
    </div>
    <a href="#" class="login-btn">Login / Sign Up</a>
</div>
""", unsafe_allow_html=True)

# --- Header Section ---
col1, col2 = st.columns([1, 2])

with col1:
    try:
        image_path = "assets/owner_welcome.png"
        st.image(image_path, use_container_width=True)
    except FileNotFoundError:
        st.warning("Owner image not found. Please verify assets.")

with col2:
    st.markdown("""
        <div class="main-header">
            <h1 class="main-title">ISTKHAR KIRANA STORE</h1>
            <p class="welcome-text">"Premium Dry Fruits & Spices at Wholesale Prices"</p>
            <hr style="width: 50%; margin: 15px auto; border-top: 2px solid #ddd;">
            <p style="text-align: left; color: #444; line-height: 1.6;">
                Welcome to our digital storefront! We bring you the finest selection of quality almonds, 
                cashews, pistachios, and exotic spices sourced directly from the best farms. 
                Experience the taste of purity and tradition with every purchase.
            </p>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("<h2 style='text-align: center; color: white; text-shadow: 2px 2px 4px #000; margin-bottom: 30px;'>Our Premium Selection</h2>", unsafe_allow_html=True)

# --- Product Data ---
# Helper to read local image as base64 for embedding (solves some path issues in mixed content)
def get_img_src(path, fallback_url):
    if os.path.exists(path):
        return f"data:image/png;base64,{get_base64_of_bin_file(path)}"
    return fallback_url

products = [
    {
        "name": "California Almonds (Badam)",
        "price": "₹800 / kg",
        "desc": "Premium quality, crunchy and sweet California almonds.",
        "image_path": "assets/product_almonds.png",
        "fallback_image": "https://images.unsplash.com/photo-1623340578891-628b6d393439?auto=format&fit=crop&q=80&w=400"
    },
    {
        "name": "Jumbo Cashews (Kaju)",
        "price": "₹1100 / kg",
        "desc": "Whole W320 grade cashew nuts. Creamy, sweet, and perfect.",
        "image_path": "assets/product_cashews.png",
        "fallback_image": "https://images.unsplash.com/photo-1543169176-78e207908c69?auto=format&fit=crop&q=80&w=400"
    },
    {
        "name": "Iranian Pistachios (Pista)",
        "price": "₹1400 / kg",
        "desc": "Naturally opened, roasted and salted pistachios from Iran.",
        "image_path": "assets/product_pistachios.png",
        "fallback_image": "https://images.unsplash.com/photo-1558239019-33e5079427e0?auto=format&fit=crop&q=80&w=400"
    },
    {
        "name": "Afghan Raisins (Kishmish)",
        "price": "₹400 / kg",
        "desc": "Long, sweet green raisins. seedless and naturally dried.",
        "image_path": "assets/product_raisins.png",
        "fallback_image": "https://images.unsplash.com/photo-1595413667199-e6ba68731175?auto=format&fit=crop&q=80&w=400"
    },
    {
        "name": "Premium Walnuts (Akhrot)",
        "price": "₹1250 / kg",
        "desc": "Kashmiri walnuts with soft shell. High Omega-3 content.",
        "image_path": "assets/product_walnuts.png", 
        "fallback_image": "https://images.unsplash.com/photo-1558961363-23df7a697693?auto=format&fit=crop&q=80&w=400"
    },
    {
        "name": "Dried Figs (Anjeer)",
        "price": "₹1600 / kg",
        "desc": "Large, chewy dried figs packed with fiber and calcium.",
        "image_path": "assets/product_figs.png",
        "fallback_image": "https://images.unsplash.com/photo-1605663733300-47b2ae60f9de?auto=format&fit=crop&q=80&w=400"
    },
    {
        "name": "Medjool Dates (Khajoor)",
        "price": "₹1200 / kg",
        "desc": "King of dates. Large, moist, and caramel-like sweetness.",
        "image_path": "assets/product_dates.png",
        "fallback_image": "https://images.unsplash.com/photo-1559181567-c3190ca9959b?auto=format&fit=crop&q=80&w=400"
    },
    {
        "name": "Cardamom (Elaichi)",
        "price": "₹3500 / kg",
        "desc": "Bold green cardamom pods with intense aroma.",
        "image_path": "assets/product_cardamom.png",
        "fallback_image": "https://images.unsplash.com/photo-1550953250-9af3e324024c?auto=format&fit=crop&q=80&w=400"
    }
]

# --- Product Grid Display ---
cols = st.columns(4)

for i, product in enumerate(products):
    col = cols[i % 4]
    with col:
        display_img = get_img_src(product['image_path'], product['fallback_image'])
        st.markdown(f"""
        <div class="product-card">
            <img src="{display_img}" class="card-img">
            <div class="product-name">{product['name']}</div>
            <div class="product-price">{product['price']}</div>
            <div class="product-desc">{product['desc']}</div>
            <a href="#" class="buy-btn">Add to Cart</a>
        </div>
        """, unsafe_allow_html=True)
        st.write("") # Spacer

# --- Footer ---
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #333; padding: 20px; background-color: rgba(255,255,255,0.8); border-radius: 10px;">
    <strong>Istkhar Kirana Store</strong><br>
    Main Market Road, Near City Center<br>
    Contact: +91 98765 43210 | Email: contact@istkharkirana.com<br>
    <small>© 2024 Istkhar Kirana Store. All rights reserved.</small>
</div>
""", unsafe_allow_html=True)

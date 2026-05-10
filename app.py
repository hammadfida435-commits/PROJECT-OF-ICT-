import streamlit as st

# Page Configuration
st.set_page_config(page_title="Mechanical Toolkit", page_icon="⚙️")

# --- Developer Information (Requirement) ---
st.sidebar.title("Developer Details")
st.sidebar.markdown(f"""
**Name:** MUHAMMAD HAMMAD FIDA  
**Roll Number:** 25-ME-003
""")

st.title("⚙️ Mechanical Unit Converter & Density Checker")
st.write("Project by: **MUHAMMAD HAMMAD FIDA** (25-ME-003)")

# --- Section 1: Mechanical Unit Converter ---
st.header("1. Unit Converter")
col1, col2 = st.columns(2)

with col1:
    val = st.number_input("Enter Value:", value=1.0)
    option = st.selectbox("Select Conversion:", [
        "Force: Newtons to Pounds (lbf)",
        "Pressure: Pascal to Bar",
        "Torque: Nm to lb-ft",
        "Power: Watts to Horsepower (hp)"
    ])

with col2:
    if "Force" in option:
        res = val * 0.224809
        u = "lbf"
    elif "Pressure" in option:
        res = val / 100000
        u = "Bar"
    elif "Torque" in option:
        res = val * 0.73756
        u = "lb-ft"
    else:
        res = val / 745.7
        u = "hp"
    
    st.metric("Converted Value", f"{res:.4f} {u}")

st.divider()

# --- Section 2: Material Density Checker ---
st.header("2. Material Density Checker")
materials = {
    "Steel": 7850,
    "Aluminum": 2700,
    "Copper": 8960,
    "Titanium": 4500,
    "Cast Iron": 7200
}

mat_choice = st.selectbox("Select a Mechanical Material:", list(materials.keys()))
rho = materials[mat_choice]

st.info(f"The density of **{mat_choice}** is **{rho} kg/m³**.")

# Mass Calculation Logic
st.subheader("Mass Estimation")
vol = st.number_input("Enter Volume (m³):", min_value=0.0, value=1.0)
mass = vol * rho
st.success(f"The estimated mass for {vol} m³ of {mat_choice} is **{mass:,.2f} kg**")

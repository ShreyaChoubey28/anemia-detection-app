import streamlit as st

# Page config
st.set_page_config(page_title="Anemia Detection App", page_icon="🩸", layout="centered")

# Title
st.title("🩸 Anemia Detection App")
st.markdown("### Enter Patient Details")

# Styling
st.markdown("""
    <style>
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

# Inputs
name = st.text_input("👤 Name")
age = st.number_input("🎂 Age", min_value=1, max_value=120, value=20)
gender = st.selectbox("⚧ Gender", ["Male", "Female"])
hemoglobin = st.number_input("🧪 Hemoglobin (g/dL)", min_value=1.0, max_value=20.0, value=12.0)

# Button
if st.button("🔍 Check Anemia"):

    if name == "":
        st.warning("Please enter name")
    else:
        if gender == "Male":
            if hemoglobin < 13:
                st.error(f"{name}, Anemia Detected ❗")
            else:
                st.success(f"{name}, You are Normal ✅")

        elif gender == "Female":
            if hemoglobin < 12:
                st.error(f"{name}, Anemia Detected ❗")
            else:
                st.success(f"{name}, You are Normal ✅")

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit")
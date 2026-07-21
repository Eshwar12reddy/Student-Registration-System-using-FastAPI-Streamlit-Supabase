import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="Student Registration System",
    page_icon="🎓",
    layout="centered"
)

# Backend URL
BACKEND_URL = "https://student-registration-system-using.onrender.com/student"


# Custom CSS
st.markdown(
    """
    <style>
    .main {
        background-color: #f7f9fc;
    }

    .title {
        text-align: center;
        color: #1f4e79;
        font-size: 40px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        color: #555;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .card {
        background-color: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    }

    .stButton button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
        padding: 10px;
    }

    .stButton button:hover {
        background-color: #0d5c91;
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# Header
st.markdown(
    '<div class="title">🎓 Student Registration System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">FastAPI + Streamlit + Supabase Integration</div>',
    unsafe_allow_html=True
)


# Form
st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("📝 Enter Student Details")


name = st.text_input(
    "👤 Student Name",
    placeholder="Enter your name"
)


age = st.number_input(
    "🎂 Age",
    min_value=18,
    max_value=60,
    value=18
)


department = st.selectbox(
    "🏢 Department",
    [
        "AI&DS",
        "CSE",
        "ECE",
        "EEE"
    ]
)


st.markdown("</div>", unsafe_allow_html=True)


st.write("")


# Submit Button
if st.button("🚀 Register Student"):

    if name == "":
        st.warning("Please enter student name")

    else:

        data = {
            "name": name,
            "age": age,
            "department": department
        }

        try:

            response = requests.post(
                BACKEND_URL,
                json=data
            )


            if response.status_code == 200:

                result = response.json()

                if result.get("success"):

                    st.success(
                        "✅ Student Registered Successfully!"
                    )

                else:

                    st.error(
                        "❌ Database Error"
                    )

                with st.expander("📌 View API Response"):
                    st.json(result)


            else:

                st.error(
                    f"❌ API Failed: {response.status_code}"
                )

                with st.expander("Error Details"):
                    st.write(response.text)


        except requests.exceptions.ConnectionError:

            st.error(
                "❌ Cannot connect to backend server"
            )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )


# Footer
st.markdown(
    """
    <hr>
    <center>
    Built by mani ❤️
    </center>
    """,
    unsafe_allow_html=True
)

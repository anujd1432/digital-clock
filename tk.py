import streamlit as st
from time import strftime

st.set_page_config(page_title="Digital Clock", layout="centered")

# Auto refresh every 1 second using JS
st.markdown("""
    <script>
        setTimeout(function(){
            window.location.reload(1);
        }, 1000);
    </script>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>Digital Clock</h1>", unsafe_allow_html=True)

string = strftime('%H:%M:%S %p<br>%D')
st.markdown(
    f"<h2 style='text-align:center; font-size:70px;'>{string}</h2>",
    unsafe_allow_html=True
)

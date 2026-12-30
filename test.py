import streamlit as st

def home():
    st.title("Hello World!")
    st.header("1. Text")
    st.subheader("This is a subheader")
    st.write("halo aku ai")
    st.markdown("Aku itu **tebal** and *italic*")


    st.header("3. input")
    name = st.text_input("What is your name?: ")
    colors = st.selectbox("What is your favorite color?: ", ["Red", "Green", "Blue"])
    agree = st.checkbox("Do you agree with the terms and conditions?")  

    if st.button("Submit"):
        st.success(f"Hi {name}, you choose {colors} as your favorite color.")
        st.write("You agreed with the terms and conditions." if agree else "You did not agree with the terms and conditions.")

    st.header("4. Layout")
    left, right = st.columns(2)
    left.write("Left column")
    left.slider("Seberapa keren aku", min_value=0, max_value=5, value=3)
    right.write("Right column")

def slidepage():
    st.header("2. slider")
    age = st.slider("How old are you?: ", min_value=0, max_value=100, value=25, step=1)
    st.write("Your age is: ", age)

st.sidebar.title("My Ai Kisaah")
st.sidebar.write("ini adalahh Ai Gueh")

home_page = st.Page(
    home,
    title="Home",
    icon="🏠",
    default=True
)
slider_page = st.Page(slidepage, title="Slider", icon="🙂")

page = st.navigation([home_page, slider_page], position="hidden")
st.sidebar.page_link(home_page)
st.sidebar.page_link(slider_page)

page.run()
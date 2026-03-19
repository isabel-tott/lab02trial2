# This creates the main landing page for the Streamlit application.
# Contains an introduction to the project and guide users to other pages.

# Import Streamlit
import streamlit as st

# st.set_page_config() is used to configure the page's appearance in the browser tab.
# It's good practice to set this as the first Streamlit command in your script.
st.set_page_config(
    page_title="Homepage",  # The title that appears in the browser tab
    page_icon="🏠",         # An emoji that appears as the icon in the browser tab
)

# WELCOME PAGE TITLE
st.title("Web Development Lab 02! 📊")
st.header("CS 1301")
st.header("Web Development - Section A")
st.header("Isabel Tott")

# INTRODUCTORY TEXT
st.write("""
Welcome to my Streamlit Web Development Lab 02 app! This application is designed to collect and visualize data.
You can navigate to the different pages using the sidebar on the left. The following pages are:


- **Survey Page**: Input how many minutes you exercised every day this week!
- **Visuals Page**: See the graphical display of your logged minutes of exercise every day!

This project is part of CS 1301's Lab 2.
""")

# OPTIONAL: ADD AN IMAGE
# 1. Navigate to the 'images' folder in your Lab02 directory.
# 2. Place your image file (e.g., 'welcome_image.png') inside that folder.
# 3. Uncomment the line below and change the filename to match yours.
#
# st.image("images/welcome_image.png")

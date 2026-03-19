# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.

import streamlit as st
import pandas as pd
import json # The 'json' module is needed to work with JSON files.
import os   # The 'os' module helps with file system operations.

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")


# DATA LOADING
# A crucial step is to load the data from the files.
# It's important to add error handling to prevent the app from crashing if a file is empty or missing.

st.divider()
st.header("Load Data")

csv_data = None
json_data = None #for later on when we want to add will use not None

# TO DO:
# 1. Load the data from 'data.csv' into a pandas DataFrame.
#    - Use a 'try-except' block or 'os.path.exists' to handle cases where the file doesn't exist.
# 2. Load the data from 'data.json' into a Python dictionary.
#    - Use a 'try-except' block here as well.

#loading csv:
if os.path.exists("data.csv"):
    try:
        csv_data=pd.read_csv("data.csv")
        st.success("CSV data successfully loaded.")
    except:
        st.error("Error loading CSV data.")
else:
    st.warning("data.csv not found.")

#loading json
if os.path.exists("data.json"):
    try:
        jsonFile=open("data.json")
        json_data=json.load(jsonFile)
        jsonFile.close()
        jsonDataFile=pd.DataFrame(json_data)
        st.success("JSON data successfully loaded.")
    except:
        st.error("Error loading JSON data.")
else:
    st.warning("data.json not found.")

# GRAPH CREATION
# The lab requires you to create 3 graphs: one static and two dynamic.
# You must use both the CSV and JSON data sources at least once.

st.divider()
st.header("Graphs")

# GRAPH 1: STATIC GRAPH
st.subheader("Graph 1: Static Bar Chart - CSV") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create a static graph (e.g., bar chart, line chart) using st.bar_chart() or st.line_chart().
# - Use data from either the CSV or JSON file.
# - Write a description explaining what the graph shows.

if csv_data is not None:
    st.write("This bar chart shows the minutes of exercise per day of the week, Monday through Sunday.")
    st.bar_chart(csv_data.iloc[:, :7])
else:
    st.warning("CSV data is not available.")

# GRAPH 2: DYNAMIC GRAPH
st.subheader("Graph 2: Dynamic Scatter Plot - CSV") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TODO:
# - Create a dynamic graph that changes based on user input.
# - Use at least one interactive widget (e.g., st.slider, st.selectbox, st.multiselect).
# - Use Streamlit's Session State (st.session_state) to manage the interaction.
# - Add a '#NEW' comment next to at least 3 new Streamlit functions you use in this lab.
# - Write a description explaining the graph and how to interact with it.
import altair as alt
if csv_data is not None:
    if "day1" not in st.session_state:
        st.session_state.day1 = csv_data.columns[0]
    if "day2" not in st.session_state:
        st.session_state.day2 = csv_data.columns[1]
    if "color" not in st.session_state:
        st.session_state.color = 50
    day1 = st.selectbox("Selected day 1", csv_data.columns, index=csv_data.columns.get_loc(st.session_state.day1)) #NEW
    day2 = st.selectbox("Selected day 2", csv_data.columns, index=csv_data.columns.get_loc(st.session_state.day2))
    color = st.slider("Choose a value to color your selected data points", 0, int(csv_data[day1].max()), st.session_state.color) #NEW

    st.session_state.day1=day1
    st.session_state.day2=day2
    st.session_state.color = color

    dataFile = csv_data[[day1, day2]].copy()
    dataFile["color"] = dataFile[day1].apply(lambda v: "Above Value" if v >= color else "Below Value")
        
    st.write("This scatter plot updates based off of the days you select and will provide a color for those days based off of whether they are above the threshold.")
    st.altair_chart(alt.Chart(dataFile).mark_circle(size=100).encode(x=day1, y=day2, color="color", tooltip=[day1,day2,"color"]).interactive(), use_container_width=True)

else:
    st.warning("CSV data is not available.")

# GRAPH 3: DYNAMIC GRAPH
st.subheader("Graph 3: Dynamic Area Chart - JSON") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create another dynamic graph.
# - If you used CSV data for Graph 1 & 2, you MUST use JSON data here (or vice-versa).
# - This graph must also be interactive and use Session State.
# - Remember to add a description and use '#NEW' comments.
if json_data is not None:
    dataPoints = json_data.get("data_points", [])
    dataFile = pd.DataFrame(dataPoints)

    if not dataFile.empty:
        dataFile = dataFile.set_index("label")
        if "selected_days" not in st.session_state:
            st.session_state.selected_days = dataFile.index.tolist()

        chartType = st.radio("Choose chart type", ["Area chart", "Line chart"]) #NEW
        selectedDays = st.multiselect("Select days to display", options=dataFile.index.tolist(), default=st.session_state.selected_days) #NEW
        st.session_state.selected_days = selectedDays
    
        filteredDataFile = dataFile.loc[selectedDays]
        st.write(f"This is an {chartType.lower()} that is displaying data for the days you selected:")

        if chartType == "Area chart":
            st.area_chart(filteredDataFile["value"])
        else:
            st.line_chart(filteredDataFile["value"])
    else:
        st.warning("No data points in the JSON are available.")
else:
    st.warning("JSON data is not available.")

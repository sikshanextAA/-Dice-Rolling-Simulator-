# dice_app.py

import streamlit as st
import random
import time

# --- Page Configuration ---
st.set_page_config(
    page_title="Dice Rolling Simulator",
    page_icon="🎲",
    layout="centered"
)

# --- Session State Initialization ---
# This helps store the results so they don't disappear
if 'rolls' not in st.session_state:
    st.session_state.rolls = []
    st.session_state.total = 0

# --- Title and Header ---
st.title("🎲 Dice Rolling Simulator")
st.write("Choose your dice and click the button to roll!")

# --- User Input Controls ---
st.header("Settings")

# Use columns for a clean layout
col1, col2 = st.columns(2)

with col1:
    # Slider for the number of dice
    num_dice = st.slider("Number of Dice", 1, 10, 2) # min, max, default

with col2:
    # Selectbox for the number of sides on each die
    num_sides = st.selectbox("Number of Sides", (4, 6, 8, 10, 12, 20, 100))

# --- Roll Button and Logic ---
if st.button("Roll the Dice!", type="primary", use_container_width=True):
    # Clear previous results
    st.session_state.rolls = []
    st.session_state.total = 0
    
    # Simulate rolling each die
    for i in range(num_dice):
        roll = random.randint(1, num_sides)
        st.session_state.rolls.append(roll)
    
    # Calculate the total
    st.session_state.total = sum(st.session_state.rolls)
    
    # Add a fun celebration for a critical success (max roll)
    if st.session_state.total == num_dice * num_sides:
        st.balloons()


# --- Display Results ---
if st.session_state.rolls: # Only show this section if a roll has happened
    st.header("Results")
    
    # A dictionary to map numbers to dice face emojis (for D6)
    dice_emojis = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}

    # Display the individual dice rolls
    roll_display = ""
    for roll in st.session_state.rolls:
        # Use emoji if it's a 6-sided die, otherwise just use the number
        if num_sides == 6:
            roll_display += dice_emojis.get(roll, f" {roll} ") + " "
        else:
            roll_display += f"[{roll}] "
            
    st.subheader(f"You rolled: {roll_display}")

    # Display the total sum using a prominent metric display
    st.metric(label="Total Sum", value=st.session_state.total)
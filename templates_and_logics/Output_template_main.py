import streamlit as st
from templates_and_logics.Output_template_skills import display_output_template_skills  # Import skills_page function
from templates_and_logics.Output_template_jobs import display_output_template_jobs    # Import job_page function

def display_output_main():
    # Streamlit app configuration (only set once)
    st.set_page_config(page_title="Output_Main", layout="wide")

    # Custom CSS to center the radio button navbar
    st.markdown(
        """
        <style>
            .centered-navbar {
                display: flex;
                justify-content: center; 
                align-items: center;   
                margin-bottom: 20px;   
            }
    
            .stRadio > label {
                display: none; 
            }
    
            .stRadio > div {
                display: flex;
                justify-content: center;
                gap: 20px; 
            }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Center the navigation bar
    st.markdown('<div class="centered-navbar">', unsafe_allow_html=True)
    nav_option = st.radio(
        "Navigation Menu",
        ["Recommended Skills", "Jobs Opportunities"],
        horizontal=True,
        label_visibility="collapsed"  # Hide the label to remove extra text
    )
    st.markdown('</div>', unsafe_allow_html=True)


    # Page 1: Recommended Skills
    if nav_option == "Recommended Skills":
        display_output_template_skills()  # Call skills_page function from test.py

    # Page 2: Job Listings
    elif nav_option == "Jobs Opportunities":
        display_output_template_jobs()  # Call job_page function from test2.py

import streamlit as st
from templates_and_logics.Input_template_with_backend_logic import display_input_template  # Import the input page logic
from templates_and_logics.Output_template_main import display_output_main  # Import the output page logic
from openai import OpenAI
import ast




# Initialize session state variables
if "show_output" not in st.session_state:
    st.session_state.show_output = False
    st.session_state.response = ""
    st.session_state.interests_keywords = None
    st.session_state.skills_keywords = None

    st.session_state.expected_skills = ""

    st.session_state.missing_skills = ""
    st.session_state.generated_skills_list = None
    st.session_state.generated_jobs_list = None

# Decide which page to show
if not st.session_state.show_output:
    display_input_template()
else:
    display_output_main()

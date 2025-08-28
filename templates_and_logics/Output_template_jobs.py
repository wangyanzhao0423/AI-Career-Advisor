import streamlit as st
import pandas as pd


def display_output_template_jobs():

    # Custom CSS for styling
    st.markdown(
        """
        <style>
            body {
                background-color: #f0f2f6;
            }
            .card {
                background-color: #ffffff;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
                padding: 20px;
                margin: 10px auto;
                width: 60%;
                text-align: center;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                transition: transform 0.2s ease-in-out;
            }

            .card:hover {
                transform: translateY(-5px);
                box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);

            }


            .card-title {
                font-size: 24px;
                color: #333333;
                margin-bottom: 10px;
            }
            .card-description {
                font-size: 16px;
                color: #666666;
                margin-bottom: 20px;
            }
            .card-button {
                display: inline-block;
                background-color: #e89f46;
                color: #ffffff;
                font-size: 16px;
                font-weight: bold;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                text-decoration: none;
                cursor: pointer;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            .card-button:hover {
                transform: translateY(-3px);
                box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
                background-color: #005a9e;
            }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Page Header
    st.markdown(
        """
        <h1 style="text-align: center;">🚀 Job Opportunities(Apply Now!)</h1>
        """,
        unsafe_allow_html=True
    )

    # Display each job as a styled card
    for job in st.session_state.generated_jobs_list:
        st.markdown(
            f"""
            <div class="card">
                <div class="card-title">{job['job_title']}</div>
                <div class="card-description">{job['job_description']}</div>
                <a class="card-button" href="{job['application_link']}" target="_blank">Apply Here</a>
            </div>
            """,
            unsafe_allow_html=True
        )


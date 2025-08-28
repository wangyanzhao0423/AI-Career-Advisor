import streamlit as st
from templates_and_logics.helper import get_keywords, get_expected_skills, find_missing_skills, generate_skills_sugg_with_gpt, gpt_job_search



def display_input_template():


    st.markdown(
        """
        <style>
            /* Animation */
            @keyframes titleAnimation {
                0% { transform: translateY(-50px); opacity: 0; }
                20%, 80% { transform: translateY(0); opacity: 1; }
                100% { transform: translateY(50px); opacity: 0; }
            }

            /* General Styling */
            body {
                font-family: 'Helvetica Neue', sans-serif;
                background-color: #f5f8fc;
            }

            .container {
                text-align: center;
                padding: 60px 20px;
            }

            /* Animated Title */
            .animated-title {
                font-weight: bold;
                color: #1C1F3B;
                margin: 0;
                animation: titleAnimation 10s ease forwards infinite;
            }

            /* Subtext Styling */
            .subtext {
                font-size: 1.3em;
                color: #4A4A4A;
            }

            .highlight {
                color: #0078D7;
                font-weight: bold;
            }

        </style>

        <!-- Main Container -->
        <div class="container">
            <h1 class="animated-title" style="font-size: 48px; margin-top: 200px; margin-bottom: 100px;">
                Your <span class="highlight">AI Career Advisor</span> delivering tailored <span class="highlight"> insights </span>
            </h1>
            <p class="subtext">
                We analyze your skills and interests using over <span class="highlight">1.3 million</span> real-time job information on LinkedIn.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Add a bit of space before the input field
    st.write("---")

    # Add a note or tip below the text area
    st.info("Tip: Enter your skills and interest below. A paragraph, bullet points, or even a quick list—anything works! ")

    # Provide a placeholder hint in the text area
    user_input = st.text_area(
        "Your Interest and Skills:",
        placeholder="e.g., I am a detail-oriented professional with a strong foundation in data science, machine learning, and optimization. My expertise includes predictive modeling, feature selection, and data analysis, leveraging advanced algorithms such as XGBoost, LSTM, and support vector machines. I have hands-on experience with Python libraries like scikit-learn, Pandas, and Matplotlib, and I excel in tackling real-world problems through data-driven solutions. I am passionate about advancing my knowledge in financial data analysis, natural language processing, and scalable AI models. My professional development interests include exploring the intersection of machine learning and quantitative research, particularly in commodities markets and sentiment analysis. I strive to enhance my technical skills while staying committed to building impactful, innovative solutions in dynamic, data-rich environments.?",
        height=300,
    )
    # Use columns to position the submit button nicely
    col1, col2, col3, col4, col5 = st.columns([1, 1, 2, 1, 1])  # Adjust column ratios for proper centering
    with col3:
        if st.button("Submit", type="primary"):
            if user_input.strip():
                # Simulate backend call or set session state here
                st.session_state.interests_keywords, st.session_state.skills_keywords = get_keywords(user_input)
                st.session_state.expected_skills = get_expected_skills(st.session_state.interests_keywords)
                st.session_state.missing_skills = find_missing_skills(st.session_state.expected_skills, st.session_state.skills_keywords)


                st.session_state.generated_skills_list = generate_skills_sugg_with_gpt(st.session_state.missing_skills)
                print(type(st.session_state.generated_skills_list))
                st.session_state.generated_jobs_list = gpt_job_search(st.session_state.skills_keywords)
                print(type(st.session_state.generated_jobs_list))
                # st.session_state.response =

                st.session_state.show_output = True
                st.rerun()
            else:
                st.warning("Please enter a question before submitting!")
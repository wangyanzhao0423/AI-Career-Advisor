import streamlit as st

def display_output_template_skills():
    # Ensure necessary session state variables exist
    if "generated_skills_json" not in st.session_state:
        st.session_state.answer = "No answer available."


    # Page Header
    st.markdown(
        """
        <h1 style="text-align: center;">🚀 Skill Development Suggestions</h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    # Custom CSS for styling
    def load_css():
        st.markdown(
            """
            <style>
                .custom-box {
                    border: 1px solid #ddd;
                    border-radius: 12px;
                    margin-top:50px;
                    padding: 20px;
                    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                    background-color: #fff;
                    height: 200px;
                    transition: transform 0.2s ease-in-out;
                    text-align: center;
                }
                .custom-box:hover {
                    transform: translateY(-5px);
                    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
                }
                .custom-box h3 {
                    color: #2E4C8C;
                    margin-bottom: 10px;
                    font-weight: bold;
                }
                .custom-box p {
                    color: #555;
                    font-size: 14px;
                    margin-bottom: 10px;
                }
                .custom-box a {
                    color: #0F9D58;
                    font-weight: bold;
                    text-decoration: none;
                }
            </style>
            """,
            unsafe_allow_html=True
        )

    # Load custom CSS
    load_css()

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
            <p class="subtext">
                Based on your current skills and interests, we compared them with those in the related field and recommend developing these skills to improve your <span class="highlight">opportunities</span>.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Display in two-column layout
    col1, col2 = st.columns(2, gap="large")

    for idx, data in enumerate(st.session_state.generated_skills_list):
        content = f"""
        <div class="custom-box">
            <h3>{data['skill']}</h3>
            <p>{data['suggestion']}</p>
            <a href="{data['resource_link']}" target="_blank">{data['resource']} &#10132;</a>
        </div>
        """
        if idx % 2 == 0:
            col1.markdown(content, unsafe_allow_html=True)
        else:
            col2.markdown(content, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(
        """
        <div style="text-align: center;">
            <p style="background-color: #d9edf7; color: #31708f;
                      font-family: Arial, sans-serif; padding: 10px;
                      border-radius: 5px;">
                Click on the resource links to explore opportunities for skill development!
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Optionally add a button to go back to the input page
    if st.button("Ask another question"):
        st.session_state.show_output = False
        st.rerun()

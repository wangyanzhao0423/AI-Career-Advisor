# AI Career Advisor(class project as of DEC 2024) 🚀

An intelligent career guidance system that helps users discover suitable job opportunities and identify skill gaps using advanced AI and machine learning techniques.

## 📺 Demo Video

🎥 **Watch the project demo**: [https://youtu.be/fHk-PBstDsk](https://youtu.be/fHk-PBstDsk)

## 🌟 Features

- **Personalized Job Recommendations**: Get tailored job suggestions based on your interests and skills
- **Skill Gap Analysis**: Identify missing skills for your target career path
- **AI-Powered Insights**: Leverage GPT-4 and advanced NLP models for intelligent recommendations
- **Interactive Web Interface**: User-friendly Streamlit application with modern UI design
- **Semantic Job Matching**: Find relevant opportunities using embeddings and similarity matching

## 🛠️ Technology Stack

- **Frontend**: Streamlit with custom CSS styling
- **AI/ML**: 
  - OpenAI GPT-4 for natural language processing
  - Sentence Transformers for semantic embeddings
  - Scikit-learn for similarity calculations
  - PyTorch for deep learning operations
- **Data Processing**: Pandas, NumPy
- **Backend Logic**: Python with modular template system

## 📁 Project Structure

```
Final_Project_ITP459/
├── streamlit_app.py                    # Main Streamlit application
├── model_and_embedding/
│   ├── df_combined.csv                 # Job dataset (excluded from Git - 1.5GB)
│   └── job_summary_embeddings.npy      # Pre-computed job embeddings (excluded from Git - 2GB+)
├── templates_and_logics/
│   ├── Input_template_with_backend_logic.py   # Input page logic
│   ├── Output_template_main.py                # Main output page
│   ├── Output_template_jobs.py                # Job recommendations page
│   ├── Output_template_skills.py              # Skills analysis page
│   └── helper.py                              # Core AI/ML functions
└── README.md
```

**Note**: Both `df_combined.csv` (1.5GB) and `job_summary_embeddings.npy` (2GB+) files are excluded from the repository due to their large sizes exceeding GitHub's 100MB limit. You'll need to provide these files locally to run the application.

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3.8+ installed on your system.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/wangyanzhao0423/AI-Career-Advisor.git
   cd AI-Career-Advisor
   ```

2. **Install required dependencies**:
   ```bash
   pip install streamlit
   pip install openai
   pip install transformers
   pip install sentence-transformers
   pip install scikit-learn
   pip install pandas
   pip install numpy
   pip install torch
   pip install tqdm
   ```

3. **Set up API Keys**:
   - **OpenAI API**: Get your API key from [OpenAI](https://platform.openai.com/)
   - **Bing Search API**: Get your API key from [Microsoft Azure](https://azure.microsoft.com/en-us/services/cognitive-services/bing-web-search-api/)
   - Update both API keys in `templates_and_logics/helper.py`:
     ```python
     my_api_key = "YOUR_OPENAI_API_KEY_HERE"  # Line 18 and 176
     BING_API_KEY = 'YOUR_BING_API_KEY_HERE'  # Line 172
     ```

4. **Generate Embeddings File** (Required):
   The `job_summary_embeddings.npy` file is not included in the repository due to its large size (2+ GB). You'll need to generate it locally:
   ```python
   # This process will create the embeddings file in model_and_embedding/
   # Run the embedding generation function from helper.py
   # (Specific implementation depends on your dataset and embedding model)
   ```

### Running the Application

1. **Start the Streamlit app**:
   ```bash
   streamlit run streamlit_app.py
   ```

2. **Open your browser** and navigate to `http://localhost:8501`

## 💡 How It Works

1. **Input Collection**: Users provide information about their interests, current skills, and career goals
2. **Keyword Extraction**: AI extracts relevant keywords from user input using GPT-4
3. **Skill Analysis**: System identifies expected skills for target roles and finds skill gaps
4. **Job Matching**: Uses semantic similarity to match user profile with job opportunities
5. **Recommendations**: Provides personalized job suggestions and skill development advice

## 🔧 Core Components

### Input Template (`Input_template_with_backend_logic.py`)
- Modern, animated UI for collecting user information
- Real-time processing of user inputs
- Integration with backend AI logic

### Helper Functions (`helper.py`)
- **`summarize_to_keywords()`**: Extract keywords using GPT-4
- **`get_expected_skills()`**: Determine required skills for job roles
- **`find_missing_skills()`**: Identify skill gaps
- **`gpt_job_search()`**: AI-powered job recommendations

### Output Templates
- **Main Output**: Overview of recommendations and analysis
- **Jobs Page**: Detailed job listings with match scores
- **Skills Page**: Skill gap analysis and improvement suggestions

## 🎯 Use Cases

- **Job Seekers**: Find relevant opportunities based on current skills
- **Career Changers**: Identify skill requirements for new career paths
- **Students**: Understand industry demands and prepare accordingly
- **Professionals**: Discover growth opportunities and skill development areas

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👥 Team

- **Developer**: David Wang (wangyanzhao0423)
- **Course**: ITP 459 Final Project

## 🙏 Acknowledgments

- OpenAI for GPT-4 API
- Hugging Face for transformer models
- Streamlit for the web framework
- The open-source community for various ML libraries

---

**Ready to discover your next career opportunity? Try the AI Career Advisor today!** 🌟

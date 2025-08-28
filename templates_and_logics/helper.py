# Load model directly
from transformers import AutoTokenizer, AutoModelForCausalLM
from openai import OpenAI
import ast
import numpy as np
from sentence_transformers import SentenceTransformer
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import os
import re
import torch
from tqdm import tqdm


def summarize_to_keywords(input_text, task_type, num_keywords=5 ):

  my_api_key = "YOUR_OPENAI_API_KEY_HERE"  # Replace with your actual OpenAI API key
  client = OpenAI(api_key=my_api_key)

  completion = client.chat.completions.create(
    model="gpt-4o",
    messages=[
      {"role": "system", "content": f"Summarize the following text into a list of {num_keywords} {task_type} keywords. Respond with a python list (but not surronded with ```python ```). "},
      {"role": "user", "content": input_text}
    ]
  )
  response = completion.choices[0].message.content

  return ast.literal_eval(response)



def get_keywords(user_input):
  # Get summarized keywords
  interests_keywords = summarize_to_keywords(user_input,"interests")

  # Get summarized keywords
  skills_keywords = summarize_to_keywords(user_input, "skills", num_keywords=20)


  return interests_keywords, skills_keywords



# Get the absolute path of the current file (helper.py)
current_dir = os.path.dirname(os.path.abspath(__file__))

# Construct the absolute path to the embeddings file
embeddings_path = os.path.join(current_dir, "../model_and_embedding/job_summary_embeddings.npy")
# Construct the absolute path to the CSV file
csv_path = os.path.join(current_dir, "../model_and_embedding/df_combined.csv")


# Load the embeddings
document_embeddings = np.load(embeddings_path)
# Load the CSV file
df_combined = pd.read_csv(csv_path)

documents = df_combined["job_summary"].tolist()
embedding_model = SentenceTransformer('all-MiniLM-L6-v2', device='cuda' if torch.cuda.is_available() else 'cpu')


# Define a function to find top N similar sentences in the doc for a given query
def find_top_similar_sentences(query, doc_embeddings, doc_sentences, model, top_n=5):
    # Encode the query
    query_emb = model.encode([query])

    # Compute cosine similarities
    similarities = cosine_similarity(query_emb, doc_embeddings)[0]

    # Get top N indices
    top_indices = np.argsort(similarities)[::-1][:top_n]

    # Return the top matches
    results = []
    for idx in top_indices:
        results.append({
            'sentence': doc_sentences[idx],
            'similarity': similarities[idx]
        })
    return results


def get_expected_skills(interests_keywords):
    # Find the relavent info and store in result (dict)
    # obtain the total expected skills
    result = []
    expected_skills = ""
    for keyword in interests_keywords:
        query_phrase = keyword
        top_matches = find_top_similar_sentences(query_phrase, document_embeddings, documents, embedding_model, top_n=5)

        for match in top_matches:
            matching_row = df_combined[df_combined['job_summary'] == match['sentence']]
            job_title = matching_row["job_title"].values[0]
            # company_name = matching_row["company_name"].values[0]
            job_link = matching_row["job_link"].values[0]
            job_skills = matching_row["job_skills"].values[0]

            result.append({
                'job_summary': match['sentence'],
                'job_title': job_title,
                'job_skills': job_skills,
                'job_link': job_link,
                'similarity_score': match['similarity'],
            })
            expected_skills += job_skills

    return expected_skills


# Single keyword to use as the query
single_keyword = "machine learning"  # Replace this with your desired keyword

# Find top similar sentences for the keyword
top_similar_sentences = find_top_similar_sentences(
    query=single_keyword,
    doc_embeddings=document_embeddings,
    doc_sentences=documents,
    model=embedding_model,
    top_n=5  # Number of top similar results you want
)


def find_missing_skills(expected_skills, skills_keywords):
    # make the expected_skills into set
    expected_skills_set = set(expected_skills.split(","))
    # Make the skills keywords into set
    skills_keywords_set = set(skills_keywords)
    # makt the missing_skill_set to string
    # Do subtraction
    missing_skills = expected_skills_set - skills_keywords_set
    missing_skills = ", ".join(missing_skills)

    return missing_skills

# Load model directly
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import transformers
import torch
import bitsandbytes
print("CUDA available:", torch.cuda.is_available())
print("Device name:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")


sugg_generation_tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3.2-3B-Instruct")
sugg_generation_model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3.2-3B-Instruct", device_map='auto', torch_dtype=torch.float16)

# Ensure the tokenizer has a padding token
if sugg_generation_tokenizer.pad_token is None:
    sugg_generation_tokenizer.pad_token = sugg_generation_tokenizer.eos_token  # Use EOS token as padding if no PAD token


generate_text_pipeline = transformers.pipeline(
    model = sugg_generation_model,
    tokenizer = sugg_generation_tokenizer,
    return_full_text = True, # This returns the processed input along with the generated output
    task = 'text-generation',
    temperature = 0.1,
    max_new_tokens = 512,
    repetition_penalty = 1.1  # output will keep on repeating without this
)



"""------------------------------------------------------------------------------------------------------------------------------BING_POWERED_API_AND_ENDPOINT_SETUP------------------------------------------------------------------------------------------------------------------------------"""

import requests
import json
# Step 1: Set up API keys
BING_API_KEY = 'YOUR_BING_API_KEY_HERE'
BING_ENDPOINT = "https://api.bing.microsoft.com/v7.0/search"

# Step 2: Initialize OpenAI Client
my_api_key = "YOUR_OPENAI_API_KEY_HERE"
client = OpenAI(api_key=my_api_key)




"""-----------------------------------------------------------------------------BING_POWERED_SKILLS_SEARCH----------------------------------------------------------------------------------------------------------------------------------------"""
number_of_skills = 10

#step 3
def extract_important_skills(missing_skills):
    """
    Use GPT-4 to extract the 5 most important skills from a list of missing skills.
    """
    print("Extracting 5 most important skills with GPT-4...")
    prompt = f"""
    You are a career advisor. I will provide you a list of missing skills, and you will identify the {number_of_skills} most important skills for career development.

    Missing skills:
    {missing_skills}

    Provide only the list of {number_of_skills} most important skills, one per line, no explanations.
    """

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are an expert career advisor."},
            {"role": "user", "content": prompt}
        ]
    )

    # Access the response data correctly
    skills_response = response.choices[0].message.content.strip()
    important_skills = [line.strip() for line in skills_response.split("\n") if line]
    return important_skills

# Step 4: Bing Search to fetch resources
def bing_search(query, max_results=3):
    """
    Use Bing Search API to fetch resources for a given query.
    """
    headers = {"Ocp-Apim-Subscription-Key": BING_API_KEY}
    params = {"q": query, "count": max_results}

    response = requests.get(BING_ENDPOINT, headers=headers, params=params)
    response.raise_for_status()

    search_results = response.json()
    if "webPages" in search_results:
        page = search_results["webPages"]["value"][0]  # Take the first result
        return {
            "title": page["name"],
            "url": page["url"],
            "snippet": page["snippet"]
        }
    return {"title": "No resource found", "url": "", "snippet": ""}

# Step 5: Use GPT-4 to generate structured suggestions
def generate_suggestions_with_gpt(important_skills, resources):
    """
    Use GPT-4 to generate career suggestions based on important skills and real resources.
    """
    print("Generating structured suggestions with GPT-4...")
    resource_context = "\n".join(
        f"For the skill '{skill}', use this resource: {resources[skill]['title']} ({resources[skill]['url']})"
        for skill in important_skills if resources[skill]["url"]
    )

    prompt = f"""
    You are an expert career advisor. Based on the following top {number_of_skills} skills and their corresponding resources, generate structured suggestions for career development:

    Skills and Resources:
    {resource_context}

    Provide the response as JSON with this structure:
    [
        {{
            "skill": "",
            "suggestion": "",
            "resource": "",
            "resource_link": ""
        }},
        ...
    ]
    """

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are an expert career advisor."},
            {"role": "user", "content": prompt}
        ]
    )

    gpt_response = response.choices[0].message.content.strip()

    # Parse the response to ensure it's valid JSON
    try:
        return json.loads(gpt_response)
    except json.JSONDecodeError as e:
        print("Failed to parse GPT response as JSON:", e)
        print("GPT Response Content:", gpt_response)
        return None

# Step 6: Main Workflow
def generate_skills_sugg_with_gpt(missing_skills):
    """
    Complete workflow to generate career suggestions using GPT-4 and Bing API.
    """
    # Step 1: Extract top 5 skills using GPT-4
    important_skills = extract_important_skills(missing_skills)
    print(f"Top {number_of_skills} important skills: {important_skills}")

    # Step 2: Search Bing for resources
    print("\nFetching resources from Bing...")
    resources = {}
    for skill in important_skills:
        query = f"best online courses or tutorials to learn {skill}"
        resources[skill] = bing_search(query)
        print(f"Fetched resource for '{skill}': {resources[skill]['title']} ({resources[skill]['url']})")

    # Step 3: Generate final suggestions using GPT-4
    suggestions = generate_suggestions_with_gpt(important_skills, resources)
    return suggestions


"""------------------------------------------------------------------------------------------------------------------------------BING_POWERED_SKILLS_SEARCH_END------------------------------------------------------------------------------------------------------------------------------"""



"""------------------------------------------------------------------------------------------------------------------------------BING_POWERED_JOB_SEARCH----------------------------------------------------------------------------------------------------------------------------------------"""



def bing_search_for_job(query, max_results=5):
    """
    Query the Bing Search API for real-time results.
    """
    headers = {"Ocp-Apim-Subscription-Key": BING_API_KEY}
    params = {"q": query, "count": max_results}

    response = requests.get(BING_ENDPOINT, headers=headers, params=params)
    response.raise_for_status()

    results = response.json()
    search_results = []
    if "webPages" in results:
        for page in results["webPages"]["value"]:
            search_results.append({
                "title": page["name"],
                "url": page["url"],
                "snippet": page["snippet"]
            })
    return search_results


def extract_json_from_response(gpt_response):
    """
    Extract valid JSON from GPT response using regex.
    """
    try:
        json_match = re.search(r"\[.*\]", gpt_response, re.DOTALL)
        if json_match:
            json_data = json.loads(json_match.group())
            return json_data
        else:
            raise ValueError("No valid JSON found in the GPT response.")
    except Exception as e:
        print("Error extracting JSON:", e)
        return {
            "error": "Failed to extract JSON from GPT response.",
            "raw_response": gpt_response
        }


def gpt_refine_results(keywords, location, search_results):
    """
    Use GPT-4 to format real-time search results into a structured job listing.
    """

    formatted_results = "\n".join(
        f"Title: {res['title']}\nURL: {res['url']}\nSnippet: {res['snippet']}"
        for res in search_results
    )

    prompt = f"""
    I searched the internet for job postings related to {" ".join(keywords)} in {location}.
    Below are the real-time search results:

    {formatted_results}

    Please format this data into a structured JSON format with the following fields:
    "job_title", "job_description", "application_link".
    Limit the response to 5 jobs.
    Ensure the response is a valid JSON object.
    """

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are an assistant that processes and formats job search results."},
            {"role": "user", "content": prompt},
        ]
    )

    # Capture GPT response
    gpt_response = response.choices[0].message.content.strip()

    # Log the GPT response for debugging
    print("\n--- Raw GPT-4 Response ---\n")
    print(gpt_response)

    # Extract and parse JSON
    return extract_json_from_response(gpt_response)


def gpt_job_search(skill_keywords):
    """
    Perform a real-time job search using Bing API and GPT-4 to format results.
    """

    location = "United States"

    query = f"site:linkedin.com jobs {' '.join(skill_keywords)} {location}"
    print(f"Searching Bing for: '{query}'...")
    search_results = bing_search_for_job(query)

    if not search_results:
        return "No job listings found in real-time Bing search."

    print("Refining results with GPT-4...")
    refined_results = gpt_refine_results(skill_keywords, location, search_results)
    return refined_results



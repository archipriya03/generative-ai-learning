# 🎬 Movie Information Extractor

A Generative AI project that extracts useful and structured information from unstructured movie descriptions using Python, LangChain, Groq LLM and Pydantic.

The project demonstrates two approaches to movie information extraction:
- Text-based information extraction.
- Structured information extraction using Pydantic.

## 🚀 Features

- Extracts movie name and release year.
- Identifies movie genres and director.
- Extracts cast information.
- Identifies movie language.
- Generates a concise movie summary.
- Extracts movie ratings when available.
- Uses Pydantic for structured output validation.
- Provides interactive Streamlit interfaces.
- Uses Groq LLM for fast AI-powered responses.

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain Core
- Groq API
- GPT-OSS 120B
- Pydantic
- Streamlit
- Python Dotenv

## 📂 Project Structure

```text
movie_information_extractor/
│
├── core.py
├── uiCore.py
├── json_core.py
├── UI_json_core.py
└── README.md
```

## 📌 Project Files

### 1. core.py
Extracts movie-related information from unstructured text using LangChain and Groq.

### 2. uiCore.py
Provides a Streamlit-based user interface for extracting movie information and displaying the generated summary.

### 3. json_core.py
Uses PydanticOutputParser to extract movie information into a predefined structured format.

The Pydantic model contains:
- Movie Name
- Release Year
- Genre
- Director
- Cast
- Language
- Summary
- Rating

### 4. UI_json_core.py
Provides a Streamlit interface for the Pydantic-based movie information extractor.

Users can enter a movie description and view the extracted structured information through a web interface.

## ⚙️ Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/archipriya03/generative-ai-learning.git
```

### 2. Navigate to the project directory

```bash
cd generative-ai-learning
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

**Note:** Never upload your `.env` file or expose your API keys on GitHub.

## ▶️ How to Run

Run the Python-based extractor:

```bash
uv run python movie_information_extractor/core.py
```

Run the Pydantic structured output extractor:

```bash
uv run python movie_information_extractor/json_core.py
```

Run the Streamlit movie extractor:

```bash
uv run streamlit run movie_information_extractor/uiCore.py
```

Run the Streamlit Pydantic UI:

```bash
uv run streamlit run movie_information_extractor/UI_json_core.py
```

## 🎥 Project Demo

Watch the UI demonstration:

[▶ View Movie Information Extractor Demo](Screen%20Recording%202026-11-27%20232701.mp4)


## 🎯 Learning Objectives

- Understand LangChain ChatPromptTemplate.
- Learn how to integrate Groq LLM with LangChain.
- Work with structured prompts and output parsers.
- Understand Pydantic models and data validation.
- Convert unstructured text into structured information.
- Build interactive AI applications using Streamlit.

## 👩‍💻 Author

**Archi Priya**

Generative AI Learning Journey | Python | LangChain | Groq | Pydantic | Streamlit

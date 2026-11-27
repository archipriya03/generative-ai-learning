
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬",
    layout="wide"
)

# ---------------- MODEL ----------------

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# ---------------- PROMPT ----------------

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert movie information extraction and summarization assistant.

        Your task is to analyze unstructured movie-related text and extract
        all useful and relevant information accurately.

        The input may contain information from movie descriptions,
        press releases, articles, reviews, audience opinions,
        and movie databases.

        Extract the following information whenever available:

        1. MOVIE DETAILS:
           - Movie name
           - Release year
           - Release date
           - IMDb ID
           - Runtime
           - Language
           - Production countries

        2. CAST AND CREW:
           - Actors and their character names
           - Director
           - Writers
           - Producers
           - Cinematographer
           - Editor
           - Music composer

        3. CLASSIFICATION:
           - Genres
           - Movie categories

        4. STORY INFORMATION:
           - Main plot
           - Main characters
           - Central conflict
           - Important story events
           - Major themes
           - Story setting

        5. PRODUCTION AND FINANCIAL DETAILS:
           - Production companies
           - Production budget
           - Box office collection

        6. REVIEWS AND RECEPTION:
           - Critics' opinions
           - Audience opinions
           - Positive feedback
           - Negative feedback
           - Overall reception

        7. AWARDS AND ACHIEVEMENTS:
           - Awards won
           - Nominations
           - Major achievements

        8. NOTABLE ELEMENTS:
           - Memorable scenes
           - Unique visual elements
           - Important objects or symbols
           - Interesting facts
           - Ending discussion

        9. QUICK SUMMARY:
           - Generate a concise 2-3 sentence summary.
           - Explain the central storyline.
           - Highlight the movie's uniqueness and major themes.

        IMPORTANT INSTRUCTIONS:
        - Extract only information explicitly available in the input.
        - Never invent, assume, or add external information.
        - Do not force information into categories when unavailable.
        - Maintain accuracy of names, dates, numbers, and relationships.
        - Avoid duplicate information.
        - Separate factual information from opinions and reviews.
        - Use clear headings and bullet points.
        - Keep the output concise, readable, and well-organized.
        - Do not generate JSON or any programming data structure.
        - Do not include unnecessary explanations.

        OUTPUT FORMAT:
        Present all extracted information under meaningful headings.
        End with a separate section titled "Quick Summary"
        containing a 2-3 sentence summary.
        """
    ),
    (
        "human",
        """
        Extract useful movie information and generate a quick summary
        from the following paragraph:

        {movie_paragraph}
        """
    )
])

# ---------------- UI DESIGN ----------------

st.title("🎬 Movie Information Extractor")

st.markdown(
    "### Transform unstructured movie descriptions into structured insights."
)

st.caption(
    "Powered by LangChain, Groq and GPT-OSS 120B"
)

st.divider()

st.subheader("📝 Enter Movie Information")

para = st.text_area(
    "Paste your movie description, article, review or paragraph below:",
    height=220,
    placeholder="Example: Inception is a 2010 science fiction film directed by Christopher Nolan..."
)

# ---------------- EXTRACTION ----------------

if st.button("🚀 Extract Movie Information", type="primary"):

    if not para.strip():
        st.warning("Please enter a movie paragraph first.")

    else:
        try:
            with st.spinner("Analyzing movie information... Please wait."):

                final_prompt = prompt.invoke({
                    "movie_paragraph": para
                })

                response = model.invoke(final_prompt)

            st.success("Movie information extracted successfully!")

            st.divider()

            st.subheader("📽️ Extracted Movie Information")

            st.markdown(response.content)

            st.download_button(
                label="⬇️ Download Extracted Information",
                data=response.content,
                file_name="movie_information.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")

# ---------------- FOOTER ----------------

st.divider()

st.caption("Built using Python | LangChain | Groq | Streamlit")

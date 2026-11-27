
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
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

# ---------------- PYDANTIC MODEL ----------------

class MovieInfo(BaseModel):
    movie_name: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    language: Optional[str]
    summary: str
    rating: Optional[float]


parser = PydanticOutputParser(pydantic_object=MovieInfo)

# ---------------- PROMPT ----------------

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """Extract movie information from the paragraph.

        Follow these format instructions:
        {format_instructions}
        """
    ),
    ("human", "{paragraph}")
])

# ---------------- UI DESIGN ----------------

st.title("🎬 Movie Information Extractor")

st.markdown(
    "### Extract structured movie information using Generative AI."
)

st.caption("Powered by LangChain | Groq | Pydantic")

st.divider()

st.subheader("📝 Enter Movie Information")

para = st.text_area(
    "Paste your movie description or paragraph below:",
    height=220,
    placeholder="Example: Inception is a 2010 science fiction movie directed by Christopher Nolan..."
)

# ---------------- EXTRACTION ----------------

if st.button("🚀 Extract Movie Information", type="primary"):

    if not para.strip():
        st.warning("Please enter a movie paragraph first.")

    else:
        try:
            with st.spinner("Extracting movie information..."):

                final_prompt = prompt.invoke({
                    "paragraph": para,
                    "format_instructions": parser.get_format_instructions()
                })

                response = model.invoke(final_prompt)

                # Convert the model response into a Pydantic object
                result = parser.parse(response.content)

            st.success("Movie information extracted successfully!")

            st.divider()

            st.subheader("📽️ Extracted Movie Information")

            st.write(result)

        except Exception as e:
            st.error(f"Something went wrong: {e}")

# ---------------- FOOTER ----------------

st.divider()

st.caption("Built using Python | LangChain | Groq | Pydantic | Streamlit")

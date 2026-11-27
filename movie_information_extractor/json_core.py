
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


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

para = input("Give your paragraph: ")

final_prompt = prompt.invoke({
    "paragraph": para,
    "format_instructions": parser.get_format_instructions()
})

response = model.invoke(final_prompt)

# Convert the model response into a Pydantic object
result = parser.parse(response.content)

print(result)

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint , ChatHuggingFace

load_dotenv()
# define the model
llm = HuggingFaceEndpoint( repo_id = "google/gemma-2-2b-it", task="text-generation")
model = ChatHuggingFace(llm = llm)

class person(BaseModel):
    name : str = Field(description="Name of the person")
    age : int = Field(gt = 18 , description="age of the person")
    city : str = Field(description="Name of the city the person belongs to ")
    # name : str = Field(description="Name of the person")

parser = PydanticOutputParser(pydantic_object=person)

template = PromptTemplate(
    template = "generate the name , city and age if the fictional {place} person \n {format_instructions}",
    input_variables=['place'],
    partial_variables=  {'format_instructions' : parser.get_format_instructions()}
)
chain = template|model|parser 
final_res = chain.invoke({'place' : 'india'})
print(final_res)

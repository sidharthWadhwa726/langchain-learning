from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task = 'text-generation'
)
model = ChatHuggingFace(llm = llm)


# 1st prompt -> detailed report
template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)
template2 = PromptTemplate(
    template = "write a 5 line summary of the text .\n{text}",
    input_variables= ['text']
)
parser = StrOutputParser()
chain = template1|model|parser|template2| model|parser
res = chain.invoke({'topic' : 'black hole'})
print(res)

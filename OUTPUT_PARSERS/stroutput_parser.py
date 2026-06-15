from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task = 'text-generation'
)
model = ChatHuggingFace(llm = llm)

# 1st prompt 
template1 = PromptTemplate(
    template='write a detailed report on {topic}',
    input_variables= ['topic']
)
# 2nd prompt 
template2 = PromptTemplate(
    template = 'write a 5 line summary on the following text .\n {text}',
    input_variables=['text']
)

Prompt1 = template1.invoke({'topic' : 'black hole'})
res1 = model.invoke(Prompt1)
prompt2 = template2.invoke({'text' : res1.content})
res2 = model.invoke(prompt2)
print(res2.content)


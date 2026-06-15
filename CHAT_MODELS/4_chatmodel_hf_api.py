# now the models we have use used before are closed source model and are paid 
# but there are many models that are free and open source 
# that are available on the hugging face library 
# it has 2 methods that are inference api calling and dowloading the mdoel on your local machine 
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
    task = 'text-generation'
)
model  = ChatHuggingFace(llm = llm)
result = model.invoke("what is the capital of India")
print(result.content)
# so this method is by calling the api on the machine 

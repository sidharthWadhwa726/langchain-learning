from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
llm = GoogleGenerativeAI(model = 'gemini-1.5-pro')
result = llm.invoke("What is the capital of India")
print(result)
# but nowadayas we are not using llms but we using chat models
# as they are more relevant and task specific 

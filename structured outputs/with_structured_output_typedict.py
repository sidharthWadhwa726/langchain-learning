from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 
from typing import TypedDict

load_dotenv()
model = ChatOpenAI()
# model is an instacne of the chat open ai 

# .we have to define the schema in which we want
# Schema 
class Review(TypedDict):
    summary : str 
    sentiment : str 

structured_model = model.with_structured_output(Review)
# in this way we are telling teh model that give the ans in this format that is written in the review class


result = structured_model.invoke("""The hardware is great , but the software feels bloated. 
There are too many pre-installed apps that I can't remove .
Also , the UI looks outdated compared to other brands .
Hoping for a software update to fix this .                     
""")
print(result)
print(result['summary'])
print(result['sentiment'])
 
# when we call the function that is model.invoke in the new way , then behind the scenes the prompt is generated that can tell the model that
# you have to generate the summary and you have to generate the sentiment of the review that is by apending the forward text that we have given 
# then the llm is trained on returning the json output then it will give the json output and that will be seen as a dictionary in the pyhtn 



# If there is ambiguity in the sentence to tell the summary and sentiment then instead of this we can give the annotated structured output 

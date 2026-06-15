# in the query we are giving only 1 line to ans to the model but in the docs we are going to give the paragraph or the set of the sentences 
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large', dimension = 32)
# as the size of teh dimensions increses , the context in it also increses or you can say it carries more contextual meaning 
result = embedding.embed_query("Delhi is the capital of India")
# print(result)
print(str(result))
# we have to search why awe are using str instead of simple print here 
# Ans -> 

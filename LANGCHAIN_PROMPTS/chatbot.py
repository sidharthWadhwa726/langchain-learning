from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()
# this loads the environmeent variables in your env file into your program 
# that is your api keys 
model = ChatOpenAI()
# print(model.model_name)  


# first the model is not remeber the previous chats 
# it means that the llms are stateless 
# so to remember the chat we are making the chat history 
chat_history = []
while True: 
    user_input = input("You: ")
    chat_history.append(user_input)
    if user_input == 'exit':
        break
    result = model.invoke(user_input)
    chat_history.apppend(result.content)
    print("AI: ", result.content)
    
# so by this we are not telling him the exact message given by whom so it starts hallucinating in the large conversations 
# so we will use the dictionary to keep the track of the messages sended by whom 

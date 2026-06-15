from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder
# Load model
llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-1.5B-Instruct",
    task="text-generation",
    pipeline_kwargs={
        "temperature": 0.5,
        "max_new_tokens": 100,
        "return_full_text": False
    }
)

chat_model = ChatHuggingFace(llm=llm)
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

chain = prompt | chat_model
store = {}
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chat_with_memory = RunnableWithMessageHistory(chain,get_session_history,input_messages_key="input",history_messages_key="history",)
print("Chat started (type 'exit')\n")
# name = input("what is your name ?")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    response = chat_with_memory.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": "sidharth"}}
    )

    print("AI:", response.content)
import langchain
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
# text = """"Artificial Intelligence (AI) has become one of the most transformative technologies of the twenty-first century.
#  It refers to the ability of machines to perform tasks that typically require human intelligence, such as reasoning, learning, perception, and decision-making.
#    Over the past few decades, AI has evolved from a theoretical concept into a practical tool that influences many aspects of daily life.
#      From smartphones and recommendation systems to autonomous vehicles and medical diagnostics, AI is now deeply integrated into modern society.
# """

# # then we define the splitter 
# splitter = CharacterTextSplitter(
#     chunk_size = 100,
#     chunk_overlap = 0,
#     # separator=None
#     separator = ''
# )
# res = splitter.split_text(text= text)
# print(res)

# now we connect the documnet loader and this length based splitter 
loader = PyPDFLoader('sk.pdf')
docs = loader.load()

# now we have loaded the pdf into docs 
splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 0,
    # separator=None
    separator = ''
)
result = splitter.split_documents(docs)
print(result)
# now this will give you all the chunks in a list that is madde up of documents
# now if we want to get the relevancy / related inffo between the 2 sentences / 2 chunks we can define overlapping != 0 
# Practically , observed that for rag based applications , 10 - 20 % is the good number for the chunk overlapping 
# now if we will increase the cunk overlapping more then  the computational cost will increase
# so the balance is important 

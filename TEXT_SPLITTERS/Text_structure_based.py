# recursive character text splitting 
# \n\n,\n, ' ' , ''
# representing para, line , word , char respectively 
# first the recursive algo tries to split in the order given 
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """"Artificial Intelligence (AI) has become one of the most transformative technologies of the twenty-first century.
 It refers to the ability of machines to perform tasks that typically require human intelligence, such as reasoning, learning, perception, and decision-making.
   Over the past few decades, AI has evolved from a theoretical concept into a practical tool that influences many aspects of daily life.
     From smartphones and recommendation systems to autonomous vehicles and medical diagnostics, AI is now deeply integrated into modern society.
"""
# initialize the splitter 
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap= 25 
)
# perform the split 
chunks = splitter.split_text(text= text)
print(chunks)
print(len(chunks))

# this is most widely used 

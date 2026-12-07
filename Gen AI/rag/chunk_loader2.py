from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Langcahin is a framework loading for building applications.
embeddings document and vector database.
A simple python code 
for i in range(10):
    print(i)

"""


splitter = RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=10,
    separators=["\n\n", "\n", " ", ""]
)

chunks = splitter.split_text(text)

for i, chunks in enumerate(chunks):
    print(f"Chunk {i + 1}: {chunks}"
          )



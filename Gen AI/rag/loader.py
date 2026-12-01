from pathlib import Path
from langchain_community.document_loaders import PDFMinerLoader, TextLoader
from langchain_community.document_loaders import CSVLoader
from langchain_community.document_loaders import PyPDFLoader

data_file = Path(__file__).resolve().parent / "data.txt"
csv_file = Path(__file__).resolve().parent / "data.csv"
pdf_file = Path(__file__).resolve().parent / "data.pdf"



loader = TextLoader(str(data_file), encoding="utf-8")
loader1 = CSVLoader(str(csv_file), encoding="utf-8", csv_args={"delimiter": ","})
loader2 = PyPDFLoader(str(pdf_file))





documents = loader.load()
documents1 = loader1.load()
documents2 = loader2.load()
#print(documents)


"""for i in documents:
    print(i.page_content)
    print(i.metadata)"""


"""
for i in documents1:
    print(i.page_content)
    print(i.metadata)"""


for i in documents2:
    print(i.page_content)
    print(i.metadata)
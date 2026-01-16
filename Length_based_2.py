from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

loader = PyPDFLoader('Langchain.pdf')
docs = loader.lazy_load()

splitter = CharacterTextSplitter(
    separator='',
    chunk_size=100,
    chunk_overlap= 10
)

result = splitter.split_documents(docs)
print(result[0].page_content)

# here chuk_overlap is important  as when we are splitting and there is some meaning and due to splitting we see loss of the context so we use it . 
from langchain_text_splitters import CharacterTextSplitter

text = """
Retrieval-Augmented Generation (RAG) is a sophisticated architecture designed to optimize the output of a Large Language Model (LLM) by referencing an authoritative knowledge base outside of its initial training data sources. In a standard LLM setup, the model relies solely on its internal parameters, which can lead to "hallucinations" or outdated information. RAG solves this by first converting external documents—such as PDFs, text files, or web pages—into numerical representations called embeddings. These embeddings are stored in a Vector Database. When a user asks a question, the system searches the database for the most relevant document "chunks," retrieves them, and feeds them to the LLM as context. This ensures that the final response is grounded in specific, factual data, making it an essential technique for building reliable AI assistants, specialized chatbots, and research tools for developers.
"""

splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap =0,
    separator=''
)

result = splitter.split_text(text)
print(result)
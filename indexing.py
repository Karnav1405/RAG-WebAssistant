from dotenv import load_dotenv


from pathlib import Path
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders import SitemapLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()

#Loader
web_path = SitemapLoader("https://docs.chaicode.com/sitemap.xml")
web_docs = web_path.load()

print(web_docs[0].page_content)



#Chunking
text_splitters=RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=300,
)

split_docs = text_splitters.split_documents(documents=web_docs)


#Embedding
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

#Using [Embedding_model] to create embedding of [split_docs] and store it in DB.
vector_store = QdrantVectorStore.from_documents(
    documents=split_docs,
    url="http://localhost:6333",
    collection_name="Web_information_Extractor",
    embedding=embedding_model

)



print("Indexing of documents is done... ")


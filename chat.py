
from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv()

client = OpenAI()

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

vector_db = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name="Web_information_Extractor",
    embedding=embedding_model,
)


def get_response(query, chat_history=None):

    search_results = vector_db.similarity_search(
        query=query,
        k=4
    )

    context = "\n\n".join([
        f"Page Content: {result.page_content}\n"
        f"Source URL: {result.metadata.get('source', 'Unknown')}\n"
        f"Page Title: {result.metadata.get('title', 'Unknown')}"
        for result in search_results
    ])

    system_prompt = f"""
You are ChaiDocs AI, a helpful AI website assistant.

Answer visitors' questions using only the provided website context.

Instructions:
- Answer clearly and conversationally.
- Help users understand and navigate ChaiDocs.
- Do not invent information.
- If the answer is unavailable, say you couldn't find it on the website.
- Keep answers concise.
- Include source URLs whenever relevant.

Website Context:
{context}
"""

    messages = [
        {"role": "system", "content": system_prompt}
    ]

    if chat_history:
        messages.extend(chat_history)

    messages.append({"role": "user", "content": query})

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages
    )

    return response.choices[0].message.content

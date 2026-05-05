from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def create_qa_chain(retriever):
    pipe = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    max_new_tokens=100,
    truncation=True
)

    llm = HuggingFacePipeline(pipeline=pipe)

    prompt = ChatPromptTemplate.from_template(
    """Extract ALL technical skills from the context below.
    Return them as a clean list.

    Context:
    {context}

    Question: {question}

    Answer:
    """
)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain
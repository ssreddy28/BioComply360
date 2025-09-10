from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI

def check_compliance(vectorstore, query):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
    llm = ChatOpenAI(temperature=0)
    qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return qa_chain.run(query)
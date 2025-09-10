from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI  # Updated import
from dotenv import load_dotenv

load_dotenv()
def suggest_mitigation(gap_description):
    prompt = PromptTemplate(
        input_variables=["gap"],
        template="Given the following compliance gap in a biotech project: {gap}, suggest ISO-compliant mitigation strategies."
    )
    llm = ChatOpenAI(temperature=0.3)
    chain = prompt | llm  # Updated chaining
    result = chain.invoke({"gap": gap_description})  # Updated method
    return result.content if hasattr(result, "content") else result  # For OpenAI response compatibility
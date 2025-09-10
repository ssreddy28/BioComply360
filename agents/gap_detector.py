from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.chat_models import ChatOpenAI

def detect_gaps(sop_text, iso_summary):
    prompt = PromptTemplate(
        input_variables=["sop", "iso"],
        template="""
You are a compliance auditor for biotechnology projects using ISO standards.

Given the following SOP content:
{sop}

And the following ISO biotechnology compliance summary:
{iso}

Identify any missing compliance elements, gaps, or risks in the SOP. List them clearly.
"""
    )
    llm = ChatOpenAI(temperature=0.2)
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain.run({"sop": sop_text, "iso": iso_summary})
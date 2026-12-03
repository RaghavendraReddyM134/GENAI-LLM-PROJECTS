import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain
from langchain_core.output_parsers import StrOutputParser



st.title("Local LLM with LangChain")

prompt = st.text_area(label="Write your prompt")

if st.button("Ask"):
    if prompt.strip():

        llm = OllamaLLM(model="llama3.1")
        #Define The Prompt template
        # template="""You are a coding assistant , you have been asked the following question
        # Question:{question} please provide a detailed and python code response
        # """
        template="""
        You are a friendly programming tutor.

        Question: {question}

        Explain the answer using these rules:

        1. Use simple English.
        2. Avoid lengthy paragraphs.
        3. Use bullet points and numbered steps.
        4. Explain logic step by step.
        5. Provide clean Python code.
        6. Explain the code line by line.
        7. Show an example with output.
        8. Explain time and space complexity.

        Use these headings:

        ### 1. Simple Explanation
        ### 2. Step-by-Step Logic
        ### 3. Python Code
        ### 4. Code Explanation
        ### 5. Example and Output
        ### 6. Time and Space Complexity

        Keep everything beginner-friendly.
        """
        prompt_template=PromptTemplate(template=template,input_variables=["question"])
        #create the LLMCHAIN
        # chain=LLMChain(llm=llm,prompt=prompt_template)->LLMCHAIN IS DEPRICATED USE RUNNABLE SEQUENCE |
        chain=prompt_template | llm | StrOutputParser()
        with st.spinner("Generating response..."):
            response = chain.invoke(prompt)

        st.markdown(response)

    else:
        st.warning("Please enter a prompt!")

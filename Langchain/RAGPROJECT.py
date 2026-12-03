import streamlit as st
import spacy

from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter

# --------------------------------------------------
# 1. Load spaCy Model
# --------------------------------------------------

@st.cache_resource
def load_spacy_model():
    return spacy.load("en_core_web_md")


nlp = load_spacy_model()


# --------------------------------------------------
# 2. Streamlit UI
# --------------------------------------------------

st.set_page_config(
    page_title="RAG Question Answering System",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG - Question Answering System")

st.write(
    "Paste a long story or document, ask a question, "
    "and get an answer using relevant text chunks."
)

long_text = st.text_area(
    "Paste your long text here:",
    height=10000,
    placeholder="Paste your story or document..."
)

question = st.text_input(
    "Enter your question:",
    placeholder="What is the main topic of this story?"
)

st.caption(f"Character count: {len(long_text)}")


# --------------------------------------------------
# 3. Answer Button
# --------------------------------------------------

if st.button("Generate Answer", type="primary"):

    if not long_text.strip():
        st.warning("Please enter some text.")

    elif not question.strip():
        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner("Processing your document..."):

                # --------------------------------------------------
                # STEP 1: Chunking
                # --------------------------------------------------

                text_splitter = RecursiveCharacterTextSplitter(
                    chunk_size=1000,
                    chunk_overlap=150
                )

                chunks = text_splitter.create_documents(
                    [long_text]
                )

                st.info(f"Document divided into {len(chunks)} chunks.")

                # --------------------------------------------------
                # STEP 2: Semantic Search using spaCy
                # --------------------------------------------------

                question_doc = nlp(question)

                similarities = []

                for chunk in chunks:

                    chunk_doc = nlp(chunk.page_content)

                    similarity_score = question_doc.similarity(
                        chunk_doc
                    )

                    similarities.append(
                        (similarity_score, chunk.page_content)
                    )

                # --------------------------------------------------
                # STEP 3: Retrieve Top 3 Relevant Chunks
                # --------------------------------------------------

                ordered_chunks = sorted(
                    similarities,
                    key=lambda x: x[0],
                    reverse=True
                )

                top_chunks = ordered_chunks[:len(chunks)]

                st.subheader("🔍 Retrieved Relevant Chunks")

                context = ""

                for index, (score, content) in enumerate(
                    top_chunks, start=1
                ):

                    with st.expander(
                        f"Chunk {index} | Similarity: {score:.4f}"
                    ):

                        st.write(content)

                    context += content + "\n\n"

                # --------------------------------------------------
                # STEP 4: Generate Answer using Ollama
                # --------------------------------------------------

                prompt = PromptTemplate(
                    input_variables=["question", "context"],
                    template="""
You are a helpful AI assistant.

Answer the user's question using ONLY the information
provided in the context below.

If the answer is not available in the context,
clearly say that the provided text does not contain the answer.

Context:
{context}

Question:
{question}

Answer:
"""
                )

                llm = OllamaLLM(
                    model="llama3.1",
                    temperature=0
                )

                chain = prompt | llm

                with st.spinner("Generating answer using Llama 3.1..."):

                    answer = chain.invoke({
                        "question": question,
                        "context": context
                    })

                # --------------------------------------------------
                # STEP 5: Display Final Answer
                # --------------------------------------------------

                st.subheader("💡 Final Answer")

                st.success(answer)

        except Exception as e:

            st.error(f"Something went wrong: {str(e)}")

import streamlit as st
# Import LangChain components
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter


# --------------------------------------------------
# STEP 1: Streamlit application title and description
# --------------------------------------------------

st.title("Text Summarizer with Chunking")
st.write("Summarize long text using LangChain, Recursive Text Splitting and Ollama.")


# --------------------------------------------------
# STEP 2: Get long text input from the user
# --------------------------------------------------

long_text = st.text_area(
    label="Paste your long text here:",
    height=300,
    placeholder="Paste your article, document or any lengthy text..."
)

# Create a button to start summarization
button = st.button("Summarize")


# --------------------------------------------------
# STEP 3: Execute summarization when button is clicked
# --------------------------------------------------

if button:

    # Check whether the user has entered any text
    if not long_text.strip():
        st.warning("Please enter some text before summarizing.")

    else:

        try:
            with st.spinner("Initializing Ollama model..."):

                # Initialize the local LLM using Ollama
                llm = OllamaLLM(model="llama3.1")


            # --------------------------------------------------
            # STEP 4: Define the prompt template
            # --------------------------------------------------

            # This prompt instructs the LLM to summarize
            # each individual text chunk.
            template = """
            You are a helpful assistant.

            Summarize the following text into a concise,
            meaningful summary.

            Text:
            {text}

            Summary:
            """

            prompt_template = PromptTemplate(
                input_variables=["text"],
                template=template
            )


            # --------------------------------------------------
            # STEP 5: Create the summarization chain
            # --------------------------------------------------

            # Connect the prompt template with the LLM.
            # The prompt is sent to Ollama and the response
            # is returned as a summary.
            summary_chain = prompt_template | llm


            # --------------------------------------------------
            # STEP 6: Split long text into smaller chunks
            # --------------------------------------------------

            # chunk_size = 500 characters
            # chunk_overlap = 100 characters
            # Overlap percentage = (100 / 500) * 100 = 20%

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=100,
                length_function=len
            )

            # Split the input text into Document objects
            chunks = text_splitter.create_documents([long_text])

            # Display the number of chunks created
            st.subheader("Text Chunking Results")
            st.write(f"Total chunks created: {len(chunks)}")

            # Display each chunk
            with st.expander("View Individual Text Chunks"):
                for index, chunk in enumerate(chunks):

                    st.markdown(f"**Chunk {index + 1}**")
                    st.write(chunk.page_content)


            # --------------------------------------------------
            # STEP 7: Generate individual summaries
            # --------------------------------------------------

            # Create an empty list to store each chunk summary
            summaries = []

            st.subheader("Individual Chunk Summaries")

            progress_bar = st.progress(0)

            for index, chunk in enumerate(chunks):

                # Pass each chunk to the summarization chain
                summary = summary_chain.invoke(
                    {"text": chunk.page_content}
                )

                # Store the generated summary in the list
                summaries.append(summary)

                # Display the summary of each chunk
                st.markdown(f"**Summary of Chunk {index + 1}:**")
                st.write(summary)

                # Update progress bar
                progress_bar.progress((index + 1) / len(chunks))


            # --------------------------------------------------
            # STEP 8: Combine all individual summaries
            # --------------------------------------------------

            # Join all summaries into one string
            final_summary_text = "\n\n".join(summaries)


            # --------------------------------------------------
            # STEP 9: Generate the final combined summary
            # --------------------------------------------------

            combine_prompt = PromptTemplate(
                input_variables=["text"],
                template="""
                You are an expert summarization assistant.

                The following text contains summaries of different
                sections of a larger document.

                Combine them into one clear, concise and meaningful
                summary. Remove repeated information and preserve
                the important points.

                Summaries:
                {text}

                Final Summary:
                """
            )

            # Connect the combine prompt with the LLM
            combine_chain = combine_prompt | llm

            # Generate the final summary
            with st.spinner("Combining all summaries..."):

                combined_final_summary = combine_chain.invoke(
                    {"text": final_summary_text}
                )


            # --------------------------------------------------
            # STEP 10: Display the final summary
            # --------------------------------------------------

            st.subheader("Final Summary")

            st.success("Summarization completed successfully!")

            st.markdown(combined_final_summary)

        except Exception as e:

            # Display any errors encountered during execution
            st.error(f"An error occurred: {str(e)}")

            st.info(
                "Check whether Ollama is running and "
                "the llama3.1 model is installed."
            )

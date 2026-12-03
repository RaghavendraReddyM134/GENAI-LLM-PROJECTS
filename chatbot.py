
import streamlit as st
import ollama
import io
import re
from contextlib import redirect_stdout


# --------------------------------
# 1. Streamlit Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Ollama AI Coding Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 OLLAMA AI CODING ASSISTANT")

st.write("Generate Python code, execute it, and ask questions using Llama 3.1.")


# --------------------------------
# 2. Initialize Session State
# --------------------------------

if "response" not in st.session_state:
    st.session_state["response"] = ""

if "output" not in st.session_state:
    st.session_state["output"] = ""

if "answer" not in st.session_state:
    st.session_state["answer"] = ""

if "error" not in st.session_state:
    st.session_state["error"] = ""


# --------------------------------
# 3. Code Generation Section
# --------------------------------

st.header("1. Generate Python Code")

prompt = st.text_area(
    label="Write your prompt:",
    placeholder="Example: Write a Python program to find the factorial of a number."
)

if st.button("Generate Code", type="primary"):

    if not prompt.strip():

        st.warning("Please enter a prompt.")

    else:

        max_attempts = 3

        current_prompt = f"""
        Generate valid Python code for the following request:

        {prompt}

        Instructions:
        1. Return only executable Python code.
        2. Do not include explanations.
        3. Do not include Markdown formatting.
        4. Ensure all strings are properly closed.
        """

        # Clear previous results when generating new code
        st.session_state["response"] = ""
        st.session_state["output"] = ""
        st.session_state["answer"] = ""
        st.session_state["error"] = ""

        for attempt in range(max_attempts):

            with st.spinner(f"Generating code... Attempt {attempt + 1}"):

                try:

                    response = ollama.generate(
                        model="llama3.1",
                        prompt=current_prompt
                    )

                    generated_response = response["response"]

                    # Extract Python code from Markdown
                    match = re.search(
                        r"```(?:python)?\s*(.*?)```",
                        generated_response,
                        re.DOTALL | re.IGNORECASE
                    )

                    if match:
                        code = match.group(1).strip()
                    else:
                        code = generated_response.strip()

                    # Capture execution output
                    buffer = io.StringIO()

                    try:

                        with redirect_stdout(buffer):

                            exec(
                                compile(code, "<generated_code>", "exec"),
                                {"__builtins__": __builtins__}
                            )

                        output = buffer.getvalue()

                        # Save generated code and output
                        st.session_state["response"] = code
                        st.session_state["output"] = output

                        st.session_state["error"] = ""

                        st.success("Code generated and executed successfully!")

                        break

                    except Exception as e:

                        error = str(e)

                        st.session_state["error"] = error

                        current_prompt = f"""
                        The following Python code has an error.

                        Code:
                        {code}

                        Error:
                        {error}

                        Fix the error and return only valid executable Python code.
                        Do not include explanations or Markdown.
                        """

                except Exception as e:

                    st.error(f"Ollama Error: {e}")
                    break

        else:

            st.error("Unable to generate working code after 3 attempts.")


# --------------------------------
# 4. Display Generated Code
# --------------------------------

if st.session_state["response"]:

    st.divider()

    st.header("2. Generated Python Code")

    st.code(
        st.session_state["response"],
        language="python"
    )

    st.subheader("Execution Output")

    if st.session_state["output"]:
        st.code(st.session_state["output"])
    else:
        st.info("The code executed successfully but produced no output.")

elif st.session_state["error"]:

    st.error(f"Last execution error: {st.session_state['error']}")


# --------------------------------
# 5. Ask Questions Section
# --------------------------------

st.divider()

st.header("3. Ask Questions About Generated Code")

question = st.text_area(
    label="Write your question:",
    placeholder="Example: Why did we use the print() function?"
)

if st.button("Ask", type="primary"):

    if not st.session_state["response"]:

        st.warning("Please generate code first.")

    elif not question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Generating answer..."):

            try:

                answer = ollama.generate(
                    model="llama3.1",
                    prompt=f"""
                    You are an expert Python programming tutor.

                    Explain the following Python code in detail.

                    User Question:
                    {question}

                    Python Code:
                    {st.session_state["response"]}

                    Explain:
                    1. Why this code is used.
                    2. Explain each line step by step.
                    3. Explain the logic behind the implementation.
                    4. Give a simple example where useful.
                    5. Explain important Python concepts.

                    Use beginner-friendly language.
                    """

                )

                # Save answer in session state
                st.session_state["answer"] = answer["response"]

            except Exception as e:

                st.error(f"Error generating answer: {e}")


# --------------------------------
# 6. Display AI Explanation
# --------------------------------

if st.session_state["answer"]:

    st.divider()

    st.header("4. AI Explanation")

    st.markdown(st.session_state["answer"])


# --------------------------------
# 7. Footer
# --------------------------------

st.divider()

st.caption("Powered by Streamlit + Ollama + Llama 3.1")

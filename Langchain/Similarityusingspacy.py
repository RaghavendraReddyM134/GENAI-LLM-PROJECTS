"""
Title: Text Embeddings and Semantic Similarity using spaCy

Description:
1. Convert two text documents into numerical vectors.
2. Calculate semantic similarity using cosine similarity.
3. Benchmark the processing time.
4. Optimize performance by processing each document only once.

Required packages:
    pip install spacy numpy

Download spaCy medium English model:
    python -m spacy download en_core_web_md
"""

import spacy
import numpy as np
import time


# --------------------------------------------------
# STEP 1: Load the spaCy language model
# --------------------------------------------------

# Medium model contains pretrained word vectors.
nlp = spacy.load("en_core_web_md")

# Verify that the model contains word vectors.
if nlp.vocab.vectors_length == 0:
    raise ValueError("The loaded spaCy model does not contain word vectors.")


# --------------------------------------------------
# STEP 2: Define the input text
# --------------------------------------------------

text1 = """
The findings reveal an impressive average accuracy of 99% between
the CL values obtained from analytical methods and the DNN model.
This high level of agreement demonstrates the DNN model's
exceptional capability in accurately predicting and designing
NACA 4-digit airfoils.
"""

text2 = """
To further validate the DNN model's performance, we designed
10,000 airfoils using both analytical methods and the DNN model.
The results show that the DNN model can design airfoils four
times faster than the analytical method. This significant time
advantage highlights the computational efficiency of the DNN
approach, which is crucial in practical applications where
rapid design iterations are necessary.
"""


# --------------------------------------------------
# STEP 3: Convert text into vector embeddings
# --------------------------------------------------

# Process each text only ONCE.
# spaCy converts the documents into numerical vectors.

start_processing = time.perf_counter()

doc1 = nlp(text1)
doc2 = nlp(text2)

end_processing = time.perf_counter()

processing_time = end_processing - start_processing


# --------------------------------------------------
# STEP 4: Calculate semantic similarity
# --------------------------------------------------

def calculate_similarity(document1, document2):

    # spaCy calculates cosine similarity between
    # the document vectors.

    similarity_score = document1.similarity(document2)

    return similarity_score


# Calculate similarity once.
similarity_score = calculate_similarity(doc1, doc2)


# --------------------------------------------------
# STEP 5: Benchmark similarity calculation
# --------------------------------------------------

# We already processed the documents.
# Now benchmark only the vector comparison.

iterations = 1000

# Warm-up execution
calculate_similarity(doc1, doc2)

start_time = time.perf_counter()

for _ in range(iterations):

    similarity_score = calculate_similarity(doc1, doc2)

end_time = time.perf_counter()

total_time = end_time - start_time

average_time = total_time / iterations


# --------------------------------------------------
# STEP 6: Display the results
# --------------------------------------------------

print("\n========== SEMANTIC SIMILARITY RESULTS ==========")

print(f"\nSimilarity Score: {similarity_score:.4f}")

print(f"\nDocument Processing Time: {processing_time:.6f} seconds")

print(f"Total Benchmark Time ({iterations} iterations): {total_time:.6f} seconds")

print(f"Average Similarity Calculation Time: {average_time:.9f} seconds")

print("\n=================================================")


# --------------------------------------------------
# STEP 7: Interpret the similarity score
# --------------------------------------------------

print("\nInterpretation:")

if similarity_score >= 0.75:
    print("The documents have high semantic similarity.")

elif similarity_score >= 0.40:
    print("The documents have moderate semantic similarity.")

elif similarity_score >= 0:
    print("The documents have relatively low semantic similarity.")

else:
    print("The document vectors have negative cosine similarity.")

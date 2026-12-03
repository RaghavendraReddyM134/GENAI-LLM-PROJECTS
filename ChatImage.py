import os

import ollama
import streamlit as st
#pip install streamlit==1.24.0
#function to save the multiple Files
def save_uploaded_file(uploaded_file):
    #get the current working directory
    save_path=os.getcwd()
    #create the full path for the file
    file_path=os.path.join(save_path,uploaded_file.name)
    #save the file
    with open(file_path,"wb") as f:
        f.write(uploaded_file.getbuffer())

    return st.success(f"Saved File:{uploaded_file.name} to {file_path}")

st.title("IMAGE DESCRIBER")
uploaded_files=st.file_uploader("Choose an image",accept_multiple_files=True,type=["png","jpg","jpeg"])
print(uploaded_files)

if len(uploaded_files) !=0:
    for uploaded_file in uploaded_files:
        save_uploaded_file(uploaded_file)
        print(uploaded_file.name)
        print(type(uploaded_file.name))
        st.image(uploaded_file.name,caption="Uploaded Image",use_column_width="content")
        response=ollama.chat(model='llava:7b',messages=[{"role":"user","content":"Describe the image",
                                                         "image":[uploaded_file.name]}])
        st.markdown(response["message"]["content"])
        print(response["message"]["content"])
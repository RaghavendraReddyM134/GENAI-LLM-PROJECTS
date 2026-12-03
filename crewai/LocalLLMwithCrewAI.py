import streamlit as st
#from agents import Agent
#import necessary classes from crewai
#pip install streamlit crewai langchain-Community
from crewai import Agent,Task,Crew


st.title("use local llm with CrewAI")

#Input for the prompt
prompt=st.text_area(label="Enter your prompt")
button=st.button("Generate")

if button and prompt:
    #Create an agent with role,goal, and backstory
    agent=Agent(
        role="Assistant",
        goal="Provide Helpfull reponse based on user input",\
        backstory="This Agent assists users by generating response using a local ollama/llama3.1 model",
        llm="ollama/llama3.1" #Use the local llm
    )
    task=Task(
        description=f"Generate a response based o user input:{prompt}",
        expected_output="The Generated reponse still be  list",
        agent=agent  #assign the Agent to the task
        )
    #Create a Crew with the agent and task
    crew=Crew(agents=[agent],tasks=[task])
    #Execute the crew to get result
    result=crew.kickoff()
    #Display the generated response
    st.markdown(result)




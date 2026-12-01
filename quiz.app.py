import streamlit as st
st. set_page_config("Quiz for today",page_icon="✨")

with st.sidebar:
  st.header("Greeting")
  name =  st.text_input("Enter your name:")
st.title("Welcome to today quiz",{name})
tab1,tab2 = st.tabs(["Conceptual","Numerical"])
with tab1:
  st.subheader("Conceptual Question")
  food = st.selectbox("What you want to eat tonight?",["HongKong food","Taiwansese food","Thai food","Japanese food","other"])
  if food == "Hong Kong food":
    result = st.warning("Have you decided what to eat???")
  if food == "Taiwansese food":
    result = st.error("Find a nice restaurant")
  if food == "Thai food":
    result = st.success("That a good choice")
  if food == "Japanese food":
    result = st.error("WE HAVE TRIED IT BEFORE!!")
  else:
    user_choice = st.text.input("Enter what you want to eat")
    result = user_choice
  st.metric(result)
    
             
                                                       
    
                                                       
                                                       
  

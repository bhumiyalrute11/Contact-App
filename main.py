import requests
import streamlit as st
import pandas as pd
st.set_page_config(
    page_title="Contact App Project",
    page_icon="📞"
)
st.title("Contact App")
st.write('click on the button below to fetch the users data')

if st.button("fetch users data"):
    print("Button Clicked")
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users =response.json()

    users_data=[]
    for user in users:
        users_data.append({
            "id":user["id"],
            "name":user["name"],
            "email":user["email"],
            "website":user["website"],
        })
    df=pd.DataFrame(users_data)

    st.subheader("Contact Information")
    st.dataframe(df)




#response = requests.get("https://jsonplaceholder.typicode.com/users")
#users =response.json()
#print(type(users))

#for user in users:
    #print(user["id"])
   # print(user["name"])
    #print(user["email"])
    #print("------------------")


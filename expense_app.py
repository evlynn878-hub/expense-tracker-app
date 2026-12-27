import streamlit as st
import os
item=st.text_input("What did u buy?")
category=st.selectbox("Category:", ["Food","Books & Study","Travel","Other"])
amount=st.number_input("Amount($)",1,10000,50)
if st.button("Add Expense"):
    with open("expenses.txt","a") as f:
        f.write(f"{item} / {category} / {amount}\n")
def get_total_spent():
    total=0
    if os.path.exists("expenses.txt"):
        with(open("expenses.txt","r")) as f:
            for line in f:#for each line in the file each loop has one line
                parts=line.strip().split("/")#strip removes the \n and split chops the / into a list
                total+=int(parts[2])#to get the amount from each list in each loop
    return total
st.metric("Total Spent:",f"${get_total_spent()}")#to display bigger number
if st.button("Clear all expenses"):
    with open("expenses.txt","w") as f:#just opening a file in w mode erases it so we can just write pass instead of f.write("")
        f.write("")
    st.rerun()#it clears on the first click without needing for 2nd click

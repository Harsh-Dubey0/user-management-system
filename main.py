import streamlit as st
from db import create_user,login_user,update_user,delete_user
from validation import validate_password,validate_username


st.title("User Management System")

##login state
if "user" not in st.session_state:
    st.session_state.user = None
    
menu= st.selectbox("Select option",["Signup","Login"])

##signup


if menu=="Signup":
    st.subheader("Create Account")
    username=st.text_input("username")
    password = st.text_input("Password", type="password")
    confirm=st.text_input("Confirm Password", type="password")
    
   
    if st.button("Signup"):
        
        if not validate_username(username):
            st.error("Username must be at least 5 characters long")

        elif password != confirm:
            st.error("Passwords do not match")

        elif not validate_password(password):
            st.error(
                "Password must contain:\n"
                "- At least 8 characters\n"
                "- Uppercase\n- Lowercase\n- Digit\n- Special character"
            )

        else:
            msg = create_user(username, password)

            if "success" in msg.lower():
                st.success(msg)
            else:
                st.error(msg)
    
    
##login
elif menu == "Login":
    st.header("Login")
    
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        user, msg = login_user(username, password)
        if user:
            st.session_state.user = user
            st.success(msg)
        else:
            st.error(msg)
if st.session_state.user:
    st.write("Logged in as :", st.session_state.user)
    action=st.radio("Choose Action", ["Update","Delete"])
    

    
    ###update
    if action == "Update":
        st.subheader("Update")
        
        new_username = st.text_input("New Username")
        new_password = st.text_input("New Password", type="password")
        
        if st.button("Update"):
            user = st.session_state.user
            error=False
            if new_username and not validate_username(new_username):
                st.error("Username must be at least 5 characters long")
                error = True
            if new_password and not validate_password(new_password):
                st.error(
                    "Password must contain:\n"
                    "- At least 8 characters\n"
                    "- Uppercase\n- Lowercase\n- Digit\n- Special character"
                )
                error = True

            if not error:
                updated_user, msg = update_user(user, new_username, new_password)
                if "success" in msg.lower():
                    st.session_state.user = updated_user   
                    st.success(msg)


    ## Delete
    elif action == "Delete":
        st.subheader("Delete Account")

        confirm = st.checkbox("Confirm Delete")

        if st.button("Delete"):
            msg = delete_user(st.session_state.user, confirm)
            st.warning(msg)

            if confirm:
                st.session_state.user = None   
st.subheader("Logout")
if st.button("Logout"):
    st.session_state.user = None
    st.success("Logged out")
    st.rerun()
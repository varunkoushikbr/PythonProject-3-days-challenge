import streamlit as st

st.title("password validation and encryption")

password=st.text_input("Enter the password",type="password")

if st.button("Validate and Encrypt"):
    if password=="":
        st.warning("please Enter Password")
    elif password[4] not in "12345":
        st.error("The fifth Character must be 1-5")
    elif len(password)<=8:
        st.error("The password length should be greater than 8")

    elif not password.isalnum():
        st.error("Must contain alphabet and numeric")

    else:
        has_upper=any(i.isupper()for i in password)
        has_lower=any(i.islower()for i in password)

        if not (has_upper and has_lower):
            st.error("Must contain 1 Upper and 1 Lower")
        
        else:
            encrypted_password=password.replace("A","@")
            encrypted_password=password.replace("b","1")
            encrypted_password=password.replace("a","B")

            st.success("Thank you for Entering password")
            st.write("The Encrypted password is")
            st.code(encrypted_password)


            
            

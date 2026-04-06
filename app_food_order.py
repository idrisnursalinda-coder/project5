import streamlit as st

st.set_page_config(page_title="Food Order System", page_icon="🍽️")
st.title("Food Order System")

customer_name = st.text_input("Customer Name")
food_selection = st.selectbox("Food Selection", ["Nasi Lemak - RM5", "Chicken Chop - RM12", "Burger - RM8"])
quantity = st.number_input("Quantity", min_value=0, step=1)

if st.button("Order"):
    try:
        if not customer_name or customer_name.strip() == "":
            st.error("Error: Customer name cannot be empty!")
        elif quantity <= 0:
            st.error("Error: Quantity must be greater than 0!")
        else:
            if food_selection == "Nasi Lemak - RM5":
                price = 5
                food_name = "Nasi Lemak"
            elif food_selection == "Chicken Chop - RM12":
                price = 12
                food_name = "Chicken Chop"
            else:
                price = 8
                food_name = "Burger"
            
            total_price = price * quantity
            
            st.success("Order placed successfully!")
            st.write("### Order Information")
            st.write(f"**Customer Name:** {customer_name}")
            st.write(f"**Food Item:** {food_name}")
            st.write(f"**Price per item:** RM{price}")
            st.write(f"**Quantity:** {quantity}")
            st.write(f"**Total Price:** RM{total_price}")
    except Exception as e:
        st.error(f"An unexpected error occurred: {str(e)}")
 import streamlit as st






    # Page configuration


    st.set_page_config(page_title="BMI Calculator", page_icon="⚖️")





    # Title and description


    st.title("⚖️ BMI Calculator")


    st.write("This app calculates your **Body Mass Index (BMI)** based on your weight and height.")





    # Input fields for weight and height


    weight = st.number_input("Enter your weight (kg):", min_value=1.0, step=0.1)


    height_unit = st.radio("Select your height unit:", ['Centimeters', 'Meters', 'Feet'])


    height = st.number_input(f"Enter your height ({height_unit.lower()}):", min_value=0.0, format="%.2f")





    # Calculate BMI when button is pressed


    if st.button("Calculate BMI"):


        try:


            # Convert height to meters based on selected unit


            if height_unit == 'Centimeters':


                height_m = height / 100


            elif height_unit == 'Feet':


                height_m = height / 3.28084  # 1 foot = 0.3048 meters


            else:  # Meters


                height_m = height


                 # Prevent division by zero


            if height_m <= 0:


                st.error("Height must be greater than zero.")


            else:


                bmi = weight / (height_m ** 2)


                st.subheader(f"Your BMI is: {bmi:.2f}")





                # BMI interpretation


                if bmi < 18.5:


                    st.warning("You are underweight 🥦")


                elif 18.5 <= bmi < 24.9:


                    st.success("You have a normal weight ✅")


                elif 25 <= bmi < 29.9:


                    st.warning("You are overweight ⚠️")


                else:


                    st.error("You are obese   /span>  /span>")


        except Exception as e:


            st.error(f"An error occurred: {e}")


            
0 commit commentsComments0 (0)


You're not receiving notifications from this thread.

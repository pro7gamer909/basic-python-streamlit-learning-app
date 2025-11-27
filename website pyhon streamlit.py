import streamlit as st

st.set_page_config(page_title="Python & C++ Learning App", layout="centered")

st.title("Python & C++ Learning App")

age = st.slider("Select your age", 1, 100)

if age <= 20:

    st.header("Level 1: Basic Python")

    st.subheader("1. What is print()?") 
    st.write("The print() function displays text or values on the screen.")
    st.code('print("Hello World!")')
    message = st.text_input("Try it yourself: Type something to print it")
    if message:
        st.write("Output:", message)

    st.subheader("2. What is input()?") 
    st.write("The input() function waits for the user to type something.")
    st.code('my_name = input("Enter your name: ")')
    my_name = st.text_input("Type your name here:")
    if my_name:
        st.write(f"Hello, {my_name}!")

    st.subheader("3. What are variables?") 
    st.write("Variables store data such as numbers or text.")
    st.code('my_name = "Adam"\nmy_age = 13\nmy_height = 4.7')
    my_name = st.text_input("Set your name variable", "Adam")
    my_age = st.slider("Set your age variable", 1, 100, 13)
    my_height = st.slider("Set your height variable", 1.0, 10.0, 4.7, step=0.1)
    st.write(f"Your variables -> Name: {my_name}, Age: {my_age}, Height: {my_height}")

    st.header("Level 2: Conditions & Loops")
    st.subheader("If statements") 
    st.write("Runs code only if a condition is true.")
    st.code("if x > 10:\n    print('x is big')")
    number = st.number_input("Enter a number to test the if statement", 0, 100, 15)
    if number > 10:
        st.success(f"{number} is greater than 10!")
    else:
        st.warning(f"{number} is 10 or less.")

    st.subheader("For loops") 
    st.write("Repeats code a fixed number of times.")
    st.code("for i in range(5):\n    print(i)")
    repeat_count = st.slider("How many times to repeat the for loop?", 1, 10, 3)
    for i in range(repeat_count):
        st.write(f"Iteration {i+1}")

    st.subheader("While loops") 
    st.write("Repeats code while a condition is true.")
    st.code("while x < 10:\n    x += 1")
    while_limit = st.slider("Set a limit for the while loop", 1, 10, 5)
    counter = 0
    while counter < while_limit:
        st.write(f"Counter = {counter}")
        counter += 1

    st.header("Level 3: Python Finale")
    st.subheader("Functions") 
    st.write("Functions are reusable blocks of code.")
    st.code("def greet():\n    print('Hello')")
    greet_option = st.selectbox("Pick a greeting:", ["Hello", "Hi", "Welcome"])
    st.write(f"You selected the greeting: {greet_option}")

    st.subheader("Dictionaries") 
    st.write("Dictionaries store data as key-value pairs.")
    st.code('person = {"name": "Adam", "age": 13}')
    fruit = st.radio("Pick your favorite fruit:", ["Apple", "Banana", "Cherry"])
    st.write(f"You chose: {fruit}")

    st.subheader("Libraries") 
    st.write("Libraries add extra tools to Python.")
    st.code("import math")
    libs = st.multiselect("Select libraries to import:", ["math", "random", "datetime"])
    st.write("Libraries selected:", libs)

    st.success("You completed the Python course!")
    st.write("Your C++ access code is:")
    st.code("12345")

else:

    st.header("Choose Your Learning Path")
    choice = st.radio("Pick one:", ["Python", "C++"])

    if choice == "Python":

        # === Python course content duplicated for >20 ===
        st.header("Level 1: Basic Python")

        st.subheader("1. What is print()?") 
        st.write("The print() function displays text or values on the screen.")
        st.code('print("Hello World!")')
        message = st.text_input("Try it yourself: Type something to print it (Python >20)")
        if message:
            st.write("Output:", message)

        st.subheader("2. What is input()?") 
        st.write("The input() function waits for the user to type something.")
        st.code('my_name = input("Enter your name: ")')
        my_name = st.text_input("Type your name here (Python >20):")
        if my_name:
            st.write(f"Hello, {my_name}!")

        st.subheader("3. What are variables?") 
        st.write("Variables store data such as numbers or text.")
        st.code('my_name = "Adam"\nmy_age = 13\nmy_height = 4.7')
        my_name = st.text_input("Set your name variable", "Adam")
        my_age = st.slider("Set your age variable", 1, 100, 13)
        my_height = st.slider("Set your height variable", 1.0, 10.0, 4.7, step=0.1)
        st.write(f"Your variables -> Name: {my_name}, Age: {my_age}, Height: {my_height}")

        st.header("Level 2: Conditions & Loops")
        st.subheader("If statements") 
        st.write("Runs code only if a condition is true.")
        st.code("if x > 10:\n    print('x is big')")
        number = st.number_input("Enter a number to test the if statement", 0, 100, 15)
        if number > 10:
            st.success(f"{number} is greater than 10!")
        else:
            st.warning(f"{number} is 10 or less.")

        st.subheader("For loops") 
        st.write("Repeats code a fixed number of times.")
        st.code("for i in range(5):\n    print(i)")
        repeat_count = st.slider("How many times to repeat the for loop?", 1, 10, 3)
        for i in range(repeat_count):
            st.write(f"Iteration {i+1}")

        st.subheader("While loops") 
        st.write("Repeats code while a condition is true.")
        st.code("while x < 10:\n    x += 1")
        while_limit = st.slider("Set a limit for the while loop", 1, 10, 5)
        counter = 0
        while counter < while_limit:
            st.write(f"Counter = {counter}")
            counter += 1

        st.header("Level 3: Python Finale")
        st.subheader("Functions") 
        st.write("Functions are reusable blocks of code.")
        st.code("def greet():\n    print('Hello')")
        greet_option = st.selectbox("Pick a greeting:", ["Hello", "Hi", "Welcome"])
        st.write(f"You selected the greeting: {greet_option}")

        st.subheader("Dictionaries") 
        st.write("Dictionaries store data as key-value pairs.")
        st.code('person = {"name": "Adam", "age": 13}')
        fruit = st.radio("Pick your favorite fruit:", ["Apple", "Banana", "Cherry"])
        st.write(f"You chose: {fruit}")

        st.subheader("Libraries") 
        st.write("Libraries add extra tools to Python.")
        st.code("import math")
        libs = st.multiselect("Select libraries to import:", ["math", "random", "datetime"])
        st.write("Libraries selected:", libs)

        st.success("You completed the Python course!")
        st.write("Your C++ access code is:")
        st.code("12345")

    else:

        st.header("C++ Access")
        code = st.text_input("Enter the code from Python (12345):")
        if code == "12345":
            st.success("Correct! C++ course coming soon.")
            st.title("C++ Course")
            st.info("COMING SOON 🚧")
        else:
            st.error("Wrong code. Python course appears below.")

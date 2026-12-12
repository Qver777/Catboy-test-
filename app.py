import streamlit as st

st.title("Catboy / Catgirl % Test")

name = st.text_input("Hello there, what's your name?")

if name:
    gender = st.radio("Are you boy or girl?", ["Select...", "boy", "girl"])

    if gender != "Select...":
        compliment = "good girl" if gender == "girl" else "good boy"
        st.write(f"ok, good ({compliment})")

        start = st.radio("Would you like to make how much % are you catboy test?", ["Select...", "yes", "no"])

        if start == "no":
            st.error("then get out mf (u lose, refresh to try again)")
            st.stop()

        elif start == "yes":
            ready = st.radio("We start with question 1. Ready?", ["Select...", "yes", "no"])

            if ready == "no":
                st.error("bro wtf dym no. istg (u lose, refresh to try again)")
                st.stop()

            elif ready == "yes":
                st.subheader("= QUESTION 1 =")
                q1 = st.radio("Do you like catboys/catgirls?", [
                    "(a) yes ofc i like em!!!",
                    "(b) kinda idrc abt em.",
                    "(c) no i hate em!"
                ])

                st.subheader("= QUESTION 2 =")
                q2 = st.radio("Do you like cats?", [
                    "(a) kinda",
                    "(b) i hate em",
                    "(c) i love em so much",
                    "(d) i have allergy on them"
                ])

                st.subheader("= QUESTION 3 =")
                q3 = st.radio("Do you like seafood?", [
                    "(a) yes i love seafood!",
                    "(b) depends",
                    "(c) no i hate it"
                ])

                st.subheader("= QUESTION 4 =")
                q4 = st.radio("Are you in lgbt+ community?", [
                    "(a) no",
                    "(b) yes",
                    "(c) no but i support em"
                ])

                st.subheader("= QUESTION 5 =")
                q5 = st.radio("Are you cute?", [
                    "(a) idk",
                    "(b) yesss nya~",
                    "(c) no."
                ])

                st.subheader("= QUESTION 6 =")
                q6 = st.radio("Do you think u have catboy potential?", [
                    "(a) maybe",
                    "(b) no",
                    "(c) ofc yess >_<"
                ])

                st.subheader("= THIS WAS THE LAST QUESTION!! =")
                liked = st.radio(f"Did u like the test, {name}?", ["Select...", "yes", "no"])

                if liked == "no":
                    st.error("get tf out of here. u lose (refresh to try again)")
                elif liked == "yes":
                    if st.button("See My Score!"):
                        score = 0

                        if q1.startswith("(a)"): score += 2
                        elif q1.startswith("(b)"): score += 1

                        if q2.startswith("(a)"): score += 1
                        elif q2.startswith("(b)"): score += 2
                        elif q2.startswith("(c)"): score += 3
                        else: score += 2

                        if q3.startswith("(a)"): score += 3
                        elif q3.startswith("(b)"): score += 2
                        else: score += 1

                        if q4.startswith("(b)") or q4.startswith("(c)"): score += 2

                        if q5.startswith("(a)"): score += 2
                        elif q5.startswith("(b)"): score += 4
                        else: score += 1

                        if q6.startswith("(a)") or q6.startswith("(b)"): score += 2
                        else: score += 3

                        percent = round((score / 17) * 100)
                        st.success(f"Good to hear! Here is your score: You are {percent}% catboy/catgirl, {name}!")
                        st.balloons()

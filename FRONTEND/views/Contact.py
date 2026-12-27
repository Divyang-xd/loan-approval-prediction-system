import streamlit as st


st.title("☎️ Contact")

st.write(
    "For questions, suggestions or feedback, "
    "you can use the form below."
)

st.divider()


name = st.text_input(
    "Your Name"
)


email = st.text_input(
    "Email Address"
)


message = st.text_area(
    "Message"
)


if st.button(
    "📩 Send Message",
    type="primary"
):

    if (
        name.strip()
        and email.strip()
        and message.strip()
    ):

        st.success(
            "Message submitted successfully!"
        )

    else:

        st.warning(
            "Please fill all fields."
        )
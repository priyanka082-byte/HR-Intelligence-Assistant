import streamlit as st

from agent import AS_OF, ask

MESSAGES = {
    "NOT_FOUND": "I could not find this in the policy documents. Please contact HR.",
    "NOT_ALLOWED": "You can only ask about your own leave record.",
}

st.title("HR Intelligence Assistant")
st.caption(f"Demo with fictional data. Leave is calculated as of {AS_OF}.")

employee_id = st.selectbox("Demo employee (not a real login)", ["E001", "E002", "E003", "E004"])
question = st.text_input("Ask a question in English or Hinglish")

if st.button("Ask"):
    if not question.strip():
        st.warning("Please type a question first.")
        st.stop()

    try:
        with st.spinner("Checking..."):
            result = ask(question, employee_id)
    except Exception as error:
        print(f"Agent error: {error}")
        st.error("The assistant is unavailable right now. Please try again in a minute.")
        st.stop()

    answer = result["answer"]
    if answer in MESSAGES:
        st.info(MESSAGES[answer])
    else:
        st.success(answer)

    if result["tools"]:
        with st.expander("How this answer was found"):
            for call in result["tools"]:
                st.json(call)

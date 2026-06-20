import streamlit as st

st.title(
    "Persona-Aware Support Agent"
)

query = st.text_input(
    "Enter issue"
)

if st.button("Submit"):

    persona = detect_persona(query)

    docs = retrieve(query)

    context = "\n".join(
        [d[0].page_content for d in docs]
    )

    answer = generate_response(
        persona,
        query,
        context
    )

    st.write(
        "Persona:",
        persona
    )

    st.write(
        "Response:",
        answer
    )

    st.write(
        "Sources:"
    )

    for d in docs:
        st.write(
            d[0].metadata
        )
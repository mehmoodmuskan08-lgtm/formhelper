    st.write("Upload a text-based PDF, DOCX or TXT document in the first tab, then ask a question about it.")
    question = st.text_input("Your question", placeholder="What documents are required for this application?")
    if st.button("Get answer", type="primary", disabled=not bool(st.session_state.source_text.strip())):
        if not question.strip():
            st.warning("Enter a question first.")
        else:
            try:
                with st.spinner("Finding an answer in your document..."):
                    answer = answer_document_question(client, model_name, st.session_state.source_text, question)
                st.markdown('<div class="answer-card">', unsafe_allow_html=True)
                st.markdown(answer)
                st.markdown("</div>", unsafe_allow_html=True)
            except Exception as exc:
                st.error(f"Could not answer the question: {exc}")

with tab_guide:
    st.markdown('<div class="section-heading">What this version supports</div>', unsafe_allow_html=True)
    st.markdown(
        """
        - **PDF form:** interactive AcroForm PDFs with named fields.
        - **Your information:** text-based PDF, DOCX or TXT.
        - **AI matching:** suggestions are editable and require your approval.
        - **Output:** a downloadable completed PDF.
        - **Document Q&A:** answers grounded in the uploaded information document.

        **Limitations:** scanned PDFs, image-only forms, handwriting, complex XFA forms,
        and forms without interactive fields are not automatically filled in this MVP.
        """
    )
    st.info("Do not upload passwords, banking credentials, or information you do not want processed by an external AI service. Verify every field before submitting a form.")

st.markdown(
    '<div class="footer">FORM HELPERS · Built to make applications easier, clearer and more accessible.</div>',
    unsafe_allow_html=True,
)

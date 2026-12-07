
import streamlit as st
from email_generator import generate_email

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="MailGenius AI",
    page_icon="📧",
    layout="centered"
)

# ---------------------------------
# APPLICATION HEADER
# ---------------------------------

st.title("📧 MailGenius AI")
st.write("Generate, edit and download professional emails using AI.")

st.divider()

# ---------------------------------
# EMAIL INPUT SECTION
# ---------------------------------

st.subheader("✍️ Create Your Email")

email_type = st.selectbox(
    "Select Email Type",
    [
        "Job Application",
        "Leave Request",
        "Meeting Request",
        "Follow-up Email",
        "Business Communication",
        "Complaint Email",
        "General Email"
    ]
)

tone = st.selectbox(
    "Select Email Tone",
    ["Professional", "Formal", "Friendly", "Polite"]
)

prompt = st.text_area(
    "Describe what email you want to write",
    placeholder="Example: Write an email to my manager requesting two days leave.",
    height=120
)

# ---------------------------------
# GENERATE EMAIL FUNCTIONALITY
# ---------------------------------

if st.button("✨ Generate Email", type="primary", use_container_width=True):

    if not prompt.strip():

        st.warning("Please enter your email requirements.")

    else:

        try:

            with st.spinner("Generating your email using Gemini AI..."):

                generated_email = generate_email(
                    prompt,
                    tone,
                    email_type
                )

                # Save newly generated email
                st.session_state.generated_email = generated_email

                # Reset editor with new generated content
                st.session_state.email_editor = generated_email

                st.success("Email generated successfully!")

        except Exception as e:

            st.error(f"Something went wrong: {e}")

# ---------------------------------
# EMAIL EDITOR SECTION
# ---------------------------------

if "generated_email" in st.session_state:

    st.divider()

    st.subheader("📩 Generated Email")

    st.info("You can edit the email below before downloading.")

    # Editable email box
    edited_email = st.text_area(
        "Edit your email here",
        height=400,
        key="email_editor"
    )

    # ---------------------------------
    # DOWNLOAD UPDATED EMAIL
    # ---------------------------------

    st.download_button(
        label="📥 Download Updated Email",
        data=edited_email,
        file_name="MailGenius_AI_Email.txt",
        mime="text/plain",
        use_container_width=True,
        key="download_email"
    )

    # ---------------------------------
    # COPY EMAIL
    # ---------------------------------

    st.code(edited_email, language=None)

    # ---------------------------------
    # CLEAR EMAIL
    # ---------------------------------

    if st.button("🗑️ Clear Email", use_container_width=True):

        del st.session_state.generated_email

        if "email_editor" in st.session_state:
            del st.session_state.email_editor

        st.rerun()

# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption("Your AI-Powered Email Writing Partner")
st.caption("MailGenius AI | From Ideas to Professional Emails.")
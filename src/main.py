
import streamlit as st

from src.translator import translate_text
from src.logger import logger


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Translator",
    page_icon="🌍",
    layout="wide"
)


# --------------------------------------------------
# 2. SESSION STATE INITIALIZATION
# --------------------------------------------------

if "source_text" not in st.session_state:
    st.session_state.source_text = ""

if "target_language" not in st.session_state:
    st.session_state.target_language = "French"

if "translation" not in st.session_state:
    st.session_state.translation = ""

if "translation_error" not in st.session_state:
    st.session_state.translation_error = ""


# --------------------------------------------------
# 3. CALLBACK FUNCTIONS
# --------------------------------------------------

def clear_translation():
    """Clear the previous result when the input changes."""

    st.session_state.translation = ""
    st.session_state.translation_error = ""


def clear_all():
    """Reset the input and translation."""

    st.session_state.source_text = ""
    st.session_state.translation = ""
    st.session_state.translation_error = ""


# --------------------------------------------------
# 4. MAIN APPLICATION
# --------------------------------------------------

def main():

    # Application heading
    st.title("🌍 AI Translator")

    st.write(
        "Translate English text into French, Spanish, "
        "or German using AI."
    )

    st.divider()

    # Create two columns for the translation workspace
    input_column, output_column = st.columns(2)

    # ----------------------------------------------
    # LEFT COLUMN — USER INPUT
    # ----------------------------------------------

    with input_column:

        st.subheader("English Input")

        st.text_area(
            "Enter the text you want to translate:",
            height=260,
            placeholder="Type your English text here...",
            key="source_text",
            on_change=clear_translation
        )

        st.selectbox(
            "Choose the target language:",
            options=["French", "Spanish", "German"],
            key="target_language",
            on_change=clear_translation
        )

        translate_button, clear_button = st.columns(2)

        with translate_button:

            translate_clicked = st.button(
                "Translate",
                type="primary",
                use_container_width=True
            )

        with clear_button:

            st.button(
                "Clear",
                use_container_width=True,
                on_click=clear_all
            )

    # ----------------------------------------------
    # RIGHT COLUMN — TRANSLATION OUTPUT
    # ----------------------------------------------

    with output_column:

        st.subheader("Translation Result")

        if translate_clicked:

            text = st.session_state.source_text
            language = st.session_state.target_language

            try:

                with st.spinner("Translating your text..."):

                    result = translate_text(text, language)

                st.session_state.translation = result
                st.session_state.translation_error = ""

                logger.info(
                    "Translation displayed successfully in Streamlit."
                )

            except ValueError as error:

                st.session_state.translation = ""
                st.session_state.translation_error = str(error)

                logger.warning(
                    "Translation input validation failed: %s",
                    error
                )

            except RuntimeError as error:

                st.session_state.translation = ""
                st.session_state.translation_error = str(error)

                logger.error(
                    "Translation failed: %s",
                    error
                )

            except Exception:

                st.session_state.translation = ""
                st.session_state.translation_error = (
                    "An unexpected error occurred. Please try again."
                )

                logger.exception(
                    "Unexpected error in the Streamlit application."
                )

        # Display errors, if any
        if st.session_state.translation_error:

            st.error(st.session_state.translation_error)

        # Display the translated text
        elif st.session_state.translation:

            st.text_area(
                "Translated text:",
                value=st.session_state.translation,
                height=260,
                disabled=True
            )

            st.success("Translation completed successfully!")

        # Display an initial message when no translation exists
        else:

            st.info(
                "Your translated text will appear here."
            )


# --------------------------------------------------
# 5. APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    main()

#python -m streamlit run storytelling.py
import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
if "model" not in st.session_state:
    st.session_state["model"] = init_chat_model(
        model="gemma3:270m",
        model_provider="ollama"
    )
if "template" not in st.session_state:
    st.session_state["template"] = PromptTemplate(
        input_variables=[
            "language",
            "tone",
            "storyIdea",
            "length",
            "grammar",
            "plagiarism",
            "categories",
            "character_names",
            "time_period",
            "creativity",
            "audience"
        ],
        template="""
Act like a professional story writer who writes fantastic stories
that target an audience of {audience}.
Write the story in {language}. Every word in your output must be in
{language}, even though the input may be given in English.
Follow the specified tone: {tone}.
Be creative and engaging. The creativity level should be {creativity}.
The time period of the story is {time_period}.
The grammar level should be {grammar}.
Maintain the given plagiarism level of {plagiarism}.
Do not use emojis.
The length of the story should be {length} paragraphs.
The story should be based on:
{storyIdea}
The category of the story is {categories}.
The story should contain the following character names:
{character_names}
"""
    )
st.title("AI Story Generator")
language = st.sidebar.pills(
    "Enter Language",
    ["English", "Telugu", "Hindi", "Tamil", "Urdu", "Kannada", "Chinese"]
)
tone = st.sidebar.segmented_control(
    "Select Tone",
    ["Friendly", "Narrative", "Poetic"]
)
storyIdea = st.sidebar.text_area(
    "Tell me about your story idea"
)
length = st.sidebar.slider(
    "Enter Number Of Paragraphs",
    min_value=1,
    max_value=10,
    value=3
)
grammar = st.sidebar.selectbox(
    "Specify Grammar",
    ["Beginner", "Intermediate", "Professional"]
)
plagiarism = st.sidebar.slider(
    "Specify Plagiarism",
    min_value=0,
    max_value=100,
    value=0
)
categories = st.sidebar.radio(
    "Specify Category",
    [
        "Thriller",
        "Horror",
        "Suspense",
        "Adventure",
        "Comedy",
        "Family",
        "Drama",
        "Fantasy"
    ],
    horizontal=True
)
characterNames = st.sidebar.text_area(
    "Specify Character Names"
)

timePeriod = st.sidebar.segmented_control(
    "Specify Time Period",
    ["Ancient", "Modern", "Future"]
)
creativity = st.sidebar.pills(
    "Specify Creativity",
    ["Low", "Medium", "High"]
)
audience = st.sidebar.segmented_control(
    "Enter Target Audience",
    ["Toddlers", "Kids", "Adults", "Old People"]
)
submit_button = st.sidebar.button(
    "Submit",
    width="stretch",
    type="primary"
)
if submit_button:

    # Basic validation
    if not language:
        st.warning("Please select a language.")

    elif not tone:
        st.warning("Please select a tone.")

    elif not storyIdea.strip():
        st.warning("Please enter a story idea.")

    elif not categories:
        st.warning("Please select a category.")

    elif not timePeriod:
        st.warning("Please select a time period.")

    elif not creativity:
        st.warning("Please select a creativity level.")

    elif not audience:
        st.warning("Please select a target audience.")

    else:

        # Create final prompt
        final_prompt = st.session_state["template"].format(
            language=language,
            tone=tone,
            storyIdea=storyIdea,
            length=length,
            grammar=grammar,
            plagiarism=plagiarism,
            categories=categories,
            character_names=characterNames,
            time_period=timePeriod,
            creativity=creativity,
            audience=audience
        )
        with st.spinner("Writing your story..."):

            response = st.session_state["model"].invoke(
                final_prompt
            )
        st.subheader("Generated Story")
        st.write(response.content)
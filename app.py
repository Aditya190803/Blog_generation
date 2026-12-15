import streamlit as st
from google import genai

MODEL = "gemini-3.8-flash"

# Cache the Gemini client
@st.cache_resource
def get_client():
    return genai.Client(api_key=st.secrets["GOOGLE_API_KEY"])

# Cache the generated content based on the input parameters
@st.cache_data
def generate_content(topics, content_length):
    client = get_client()
    prompt = f"Generate content related to {topics} with a length of {content_length} words in English."
    
    try:
        response = client.models.generate_content(model=MODEL, contents=prompt)
        if response.text:
            generated_content = response.text
        else:
            generated_content = "Error: No content generated or response format unexpected."
    except Exception as e:
        generated_content = f"Error: {str(e)}"
    
    return generated_content

def main():
    st.title('Blog Writer')

    topics = st.text_input('Enter a topic:')
    content_length = st.number_input('Enter the content length (words):', min_value=1)

    if st.button('Generate Content'):
        if not topics:
            st.warning("Please enter a topic.")
        else:
            generated_content = generate_content(topics, content_length)
            st.subheader('Generated Content:')
            st.markdown(generated_content, unsafe_allow_html=True)  # Display the generated content as markdown
            
            # Convert generated content to markdown and offer download
            markdown_content = f"# {topics}\n\n{generated_content}"
            st.download_button(
                label="Download Markdown",
                data=markdown_content,
                file_name="generated_blog.md",
                mime="text/markdown"
            )

if __name__ == '__main__':
    main()

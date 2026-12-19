import os
from uuid import uuid4
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.google import Gemini
from agno.tools.firecrawl import FirecrawlTools
from elevenlabs import ElevenLabs
import streamlit as st

st.set_page_config(page_title="Blog to Podcast", page_icon="🎙️")
st.title("Blog to Podcast 🎙️")


st.sidebar.header("API Keys")
google_api_key=st.sidebar.text_input("Google Api Key", type="password")
elevenlabs_api_key=st.sidebar.text_input("ElevenLabs Api key", type="password")
firecrawl_api_key=st.sidebar.text_input("Firecrawl Api key", type="password")


url=st.text_input("Enter the URL of the blog post you want to convert to a podcast:")

if st.button("Convert to Podcast", disabled=not all([google_api_key,elevenlabs_api_key,firecrawl_api_key])):
    if not url.strip():
        st.warning("Please enter a valid URL.")
    else:
        with st.spinner("Scraping the blog post and generating podcast..."):
            try:
                os.environ["GOOGLE_API_KEY"] = google_api_key
                os.environ["FIRECRAWL_API_KEY"] = firecrawl_api_key

                agent=Agent(
                    name="BlogToPodcastAgent",
                    model=Gemini(id="gemini-3.8-flash", temperature=0.7),
                    tools=[FirecrawlTools()],
                    instructions=[
                        "Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a podcast.",
                        "The summary should be conversational and capture the main points."
                    ],
                )

                response:RunOutput = agent.run(f"Scrape and summarize this blog for a podcast: {url}")
                summary=response.content if hasattr(response,'content') else str(response)

                if summary:

                        client=ElevenLabs(api_key=elevenlabs_api_key)

                        audio_generator= client.text_to_speech.convert(
                             text=summary,
                             voice_id="JBFqnCBsd6RMkjVDRZzb",
                             model_id="eleven_multilingual_v2"
                        )

                        audio_chunks=[]

                        for chunks in audio_generator:
                            if chunks:
                                audio_chunks.append(chunks)

                        audio_bytes=b"".join(audio_chunks)

                        st.success("Podcast generated successfully!")
                        st.audio(audio_bytes, format="audio/mp3")

                        st.download_button(
                            label="Download Podcast",
                            data=audio_bytes,
                            file_name="podcast.mp3",
                            mime="audio/mp3"
                        )

                        with st.expander("Podcast Summary"):
                            st.write(summary)
                else:  
                    st.error("Failed to generate summary from the blog post.")
            except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
                
        
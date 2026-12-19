import os
from uuid import uuid4
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.google import GoogleGenAI
from agno.tools.firecrawl import FirecrawlTools
from elevenlabs import ElevenLabs
import streamlit as st

st.set_page_config(page_title="Blog to Podcast", page_icon="🎙️")
st.title("Blog to Podcast 🎙️")


st.sidebar.header("API Keys")
google_api_key=st.sidebar.text_input("Google Api Key", type="password")
elevenlabs_api_key=st.sidebar.text_input("ElevenLabs Api key", type="password")
firecrawl_api_key=st.sidebar.text_input("Firecrawl Api key", type="password")

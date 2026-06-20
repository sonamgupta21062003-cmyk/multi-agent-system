import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url

load_dotenv()   

# Free tier infrastructure setup (Gemini 2.5 Flash)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)


# 1st agent: Tool-bound search executor
def build_search_agent():
    return create_agent(
        llm, 
        tools=[web_search], 
        system_prompt="You are a web search assistant. You MUST run the web_search tool to find real live URLs for any topic given."
    )

# 2nd agent: Tool-bound scraping reader
def build_reader_agent():
    return create_agent(
        llm, 
        tools=[scrape_url], 
        system_prompt="You are a research reader. Take the raw URLs provided in the input context and use the scrape_url tool to fetch their direct text content."
    )

# Writer chain
write_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured, and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}
Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual, and professional."""),
])

writer_chain = write_prompt | llm | StrOutputParser()

# Critic chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.
      
Report:
{report}
      
Respond in this exact format:
score: X/10
Strengths:
- ......
- .....
Areas to Improve:
- .....
- ..... 
One line verdict:
- ....."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()
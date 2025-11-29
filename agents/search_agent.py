from tools.search_tools import search_tools
from langchain_openai import ChatOpenAI

search_agent_llm = ChatOpenAI(model="gpt-4o", temperature=0)
search_agent_llm_with_tools = search_agent_llm.bind_tools(search_tools)


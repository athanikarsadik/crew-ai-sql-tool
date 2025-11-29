from tools.sql_tools import sql_tools
from langchain_openai import ChatOpenAI

sql_agent_llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
sql_agent_llm_with_tools = sql_agent_llm.bind_tools(sql_tools)


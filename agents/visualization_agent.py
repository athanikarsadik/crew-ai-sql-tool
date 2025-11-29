from langchain_openai import ChatOpenAI
from tools.visualization_tool import visualization_tools

visualization_agent_llm = ChatOpenAI(model="gpt-4o", temperature=0)
visualization_agent_llm_with_tools = visualization_agent_llm.bind_tools(visualization_tools)


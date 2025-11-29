from langchain_community.utilities import SQLDatabase
from langchain.chains.sql_database.query import create_sql_query_chain
from langchain_community.tools.sql_database.tool import QuerySQLDatabaseTool
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from operator import itemgetter
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

from config import CONNECTION_STRING

sql_llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

system_role = """Given the following user question, corresponding SQL query, and SQL result, answer the user question.\n
    Question: {question}\n
    SQL Query: {query}\n
    SQL Result: {result}\n
    Answer:
    """

db = SQLDatabase.from_uri(CONNECTION_STRING)

execute_query = QuerySQLDatabaseTool(db=db)
write_query = create_sql_query_chain(sql_llm, db)
answer_prompt = PromptTemplate.from_template(system_role)
answer = answer_prompt | sql_llm | StrOutputParser()

sql_chain = (
    RunnablePassthrough.assign(query=write_query).assign(
        result=itemgetter("query") | execute_query
    )
    | answer
)

@tool
def query_sqldb(query: str) -> str:
    """Query the SQL Database and access all the information. Input should be a search query."""
    response = sql_chain.invoke({"question": query})
    return response

# Example of another SQL-related tool if needed
# @tool
# def list_sql_tables():
#     """Lists the tables in the SQL database."""
#     return db.get_table_names()

sql_tools = [query_sqldb] #, list_sql_tables]
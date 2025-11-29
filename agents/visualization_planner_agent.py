# In multi_agent_system/agents/visualization_planner_agent.py
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
import json

planner_llm = ChatOpenAI(model="gpt-4o", temperature=0)

@tool
def plan_visualization(data_json: str, query: str):
    """
    Analyzes data and the original query to determine the best way to visualize it.

    Args:
        data_json: A JSON string representing the data from the SQL query.
        query: The original user query.

    Returns:
        A JSON string containing the visualization plan (chart_type, title, explanation).
    """
    try:
        data = json.loads(data_json)
        print("Data: ",data)
        if not data:
            return json.dumps({"chart_type": "table", "title": "Data Table", "explanation": "Displaying the data as a table since no specific visualization is suitable."})

        prompt = f"""You are an expert in data visualization. Given the following data (in JSON format) 
        resulting from the user's query: "{query}", determine the most appropriate way to visualize it. 
        Also, provide a concise textual explanation of what the chart shows.

        Data: {data}

        Return a JSON object with the following keys:
        - "chart_type" (string): One of "bar", "line", "scatter", or "table". Choose "table" if no other chart is suitable.
        - "title" (string): A concise title for the chart.
        - "explanation" (string): A brief explanation of what the chart represents. Also you can show that data in tabular form and explain the chart.
        """
        response = planner_llm.invoke(prompt)
        # Basic extraction - you might need more robust parsing
        if "{" in response.content and "}" in response.content:
            try:
                return response.content[response.content.find("{"):response.content.rfind("}")+1]
            except:
                return json.dumps({"chart_type": "table", "title": "Data Table", "explanation": "Displaying the data as a table."})
        else:
             return json.dumps({"chart_type": "table", "title": "Data Table", "explanation": "Displaying the data as a table."})

    except Exception as e:
        return json.dumps({"chart_type": "table", "title": "Data Table", "explanation": f"Error planning visualization: {e}"})

visualization_planner_tools = [plan_visualization]
# In visualization_tool.py
import pandas as pd
import streamlit as st
from langchain_core.tools import tool
import json
import matplotlib.pyplot as plt

@tool
def visualize_data(data_json: str, chart_type: str = "auto", title: str = None, explanation: str = None):
    """
    Analyzes data and the original query to determine the best way to visualize it. Generates a chart from the provided data with optional title and explanation.

    Args:
        data_json: A JSON string representing the data (list of dictionaries).
        chart_type: The type of chart to generate ('bar', 'line', 'scatter', 'table', 'auto'). 'auto' lets the system decide. Defaults to 'auto'.
        title: Optional title for the chart.
        explanation: Optional textual explanation to display with the chart. it must clear and consize additionally you can show that data and explain how it is represented in visual

    Returns:
        A message indicating the chart has been displayed.
    """
    try:
        data = pd.read_json(data_json)
        if not isinstance(data, pd.DataFrame) or data.empty:
            return "No valid data to visualize."

        visualization_data = {"is_visualization": True, "title": title, "explanation": explanation, "type": chart_type}

        if chart_type == "bar" or (chart_type == "auto" and len(data.columns) <= 2):
            fig, ax = plt.subplots()
            data.plot(kind='bar', ax=ax)
            ax.set_title(title)
            visualization_data["fig"] = fig
        elif chart_type == "line" or (chart_type == "auto" and len(data.columns) <= 2):
            fig, ax = plt.subplots()
            data.plot(kind='line', ax=ax)
            ax.set_title(title)
            visualization_data["fig"] = fig
        elif chart_type == "scatter" and len(data.columns) == 2:
            fig, ax = plt.subplots()
            ax.scatter(data.iloc[:, 0], data.iloc[:, 1])
            ax.set_xlabel(data.columns[0])
            ax.set_ylabel(data.columns[1])
            ax.set_title(title)
            visualization_data["fig"] = fig
        elif chart_type == "table" or chart_type == "auto":
            visualization_data["data"] = data.to_dict(orient='records')
        else:
            return f"Could not determine appropriate chart type for the data."

        if st.session_state.current_conversation_id:
            st.session_state.conversations[st.session_state.current_conversation_id].append(visualization_data)
            if "fig" in visualization_data:
                plt.close(visualization_data["fig"]) # Close the figure after storing

            # Trigger a rerun by toggling a flag in session state
            st.session_state.rerun_flag = not st.session_state.rerun_flag
            st.rerun()

            return f"Generated a {chart_type} chart."
        else:
            return "No active conversation to store visualization."

    except Exception as e:
        return f"Error generating visualization: {e}"

visualization_tools = [visualize_data]
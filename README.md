# Multi-Agent Chat Application

This project is a sophisticated **Multi-Agent Chat Application** built using **Streamlit**, **LangChain**, and **LangGraph**. It leverages a system of specialized AI agents to handle various tasks such as SQL database querying, web searching, and data visualization, all within a unified chat interface.

## 🚀 Features

-   **Interactive Chat Interface**: A user-friendly chat interface built with Streamlit, supporting multiple concurrent conversations.
-   **Multi-Agent Architecture**: Orchestrates multiple specialized agents to solve complex problems:
    -   **SQL Agent**: Interacts with SQL databases to execute queries and retrieve data.
    -   **Search Agent**: Performs web searches to fetch real-time information.
    -   **Visualization Agent**: Generates data visualizations (charts, graphs) and tables based on data.
    -   **Visualization Planner**: Plans the best way to visualize the data before execution.
-   **Data Visualization**: Dynamically renders tables and plots (using Matplotlib/Streamlit) directly in the chat.
-   **Conversation Management**: Supports creating new conversations and switching between existing ones, with history preservation.
-   **Robust Tooling**: Includes custom tools for SQL operations, web searching, and dynamic plotting.

## 🛠️ Tech Stack

-   **Frontend**: [Streamlit](https://streamlit.io/)
-   **Orchestration**: [LangChain](https://www.langchain.com/), [LangGraph](https://langchain-ai.github.io/langgraph/)
-   **LLM Integration**: OpenAI (`langchain-openai`), Google Gemini (`langchain-google-genai`)
-   **Database**: SQLAlchemy, PyODBC, Psycopg2 (supports various SQL dialects)
-   **Data Processing**: Pandas
-   **Environment Management**: Python Dotenv

## 📂 Project Structure

```
.
├── agents/                     # Agent definitions
│   ├── search_agent.py         # Agent for web search
│   ├── sql_agent.py            # Agent for database interactions
│   ├── visualization_agent.py  # Agent for generating plots
│   └── visualization_planner_agent.py # Agent for planning visualizations
├── graph/                      # LangGraph configuration
│   └── agent_graph.py          # Main graph definition connecting agents
├── tools/                      # Custom tools for agents
│   ├── search_tools.py         # Search functionality
│   ├── sql_tools.py            # Database querying tools
│   └── visualization_tool.py   # Visualization generation tools
├── app.py                      # Main Streamlit application entry point
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
└── .env                        # Environment variables (API keys, DB credentials)
```

## ⚙️ Installation & Setup

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    Create a `.env` file in the root directory and add your necessary API keys and database credentials. Example:
    ```env
    OPENAI_API_KEY=your_openai_api_key
    GOOGLE_API_KEY=your_google_api_key # If using Google models
    
    # Database Configuration
    DATABASE_SERVER=localhost
    DATABASE_NAME=your_db_name
    DATABASE_USER=your_db_user
    DATABASE_PASSWORD=your_db_password
    ```

## 🏃‍♂️ Running the Application

To start the application, run the following command in your terminal:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## 💡 Usage

1.  **Start a Conversation**: Click "Start New Conversation" in the sidebar.
2.  **Ask Questions**: Type your query in the chat input.
    -   *Example*: "Show me the sales data for the last quarter."
    -   *Example*: "Search for the latest AI trends."
    -   *Example*: "Plot a bar chart of the top 5 products."
3.  **Interact**: The system will route your request to the appropriate agent (SQL, Search, or Visualization) and provide a response or visualization.

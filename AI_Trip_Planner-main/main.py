##run commands for the code 
#Terminal 1 - start backend
#cd /home/mantra/Downloads/AI_Trip_Planner-main
#uv run uvicorn main:app --reload --port 8000

#Terminal 2 - start frontend
#cd /home/mantra/Downloads/AI_Trip_Planner-main
#uv run streamlit run streamlit_app.py --server.port 8502




from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware #communication for frontend and backend
from agent.agentic_workflow import GraphBuilder    #agentic ai graphs i.e edges and nodes
from utils.save_to_document import save_document  #saving the output to document
from starlette.responses import JSONResponse
import os
import datetime
from dotenv import load_dotenv   #load api from .env
from pydantic import BaseModel
load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # set specific origins in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class QueryRequest(BaseModel):
    question: str

@app.post("/query")
async def query_travel_agent(query:QueryRequest):
    try:
        print(query)
        graph = GraphBuilder(model_provider="groq")
        react_app=graph()
        #react_app = graph.build_graph()

        png_graph = react_app.get_graph().draw_mermaid_png()
        with open("my_graph.png", "wb") as f:
            f.write(png_graph)

        print(f"Graph saved as 'my_graph.png' in {os.getcwd()}")
        # Assuming request is a pydantic object like: {"question": "your text"}
        messages={"messages": [query.question]}
        output = react_app.invoke(messages)

        # If result is dict with messages:
        if isinstance(output, dict) and "messages" in output:
            final_output = output["messages"][-1].content  # Last AI response
        else:
            final_output = str(output)
        
        return {"answer": final_output}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


'''
🧩 1. Code Explanation (Step-by-Step)
🔹 Run Commands (How system starts)
# Terminal 1 - Backend
uv run uvicorn main:app --reload --port 8000

# Terminal 2 - Frontend
uv run streamlit run streamlit_app.py --server.port 8502

👉 Meaning:

Backend runs on → http://localhost:8000
Frontend runs on → http://localhost:8502
🔹 Imports
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agent.agentic_workflow import GraphBuilder
from utils.save_to_document import save_document
from starlette.responses import JSONResponse
import os
import datetime
from dotenv import load_dotenv
from pydantic import BaseModel
What each does:
FastAPI → Backend framework
CORSMiddleware → Allows frontend (Streamlit) to call backend
GraphBuilder → Your agent brain (MOST IMPORTANT)
JSONResponse → Custom error responses
dotenv → Load API keys from .env
BaseModel → Request validation (Pydantic)
🔹 Load Environment Variables
load_dotenv()

👉 Loads .env file:

API keys
configs
🔹 Create FastAPI App
app = FastAPI()

👉 Initializes backend server

🔹 Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

👉 Important for frontend-backend communication

Without this ❌ → browser blocks request

🔹 Request Schema (Pydantic Model)
class QueryRequest(BaseModel):
    question: str

👉 Ensures incoming request is:

{
  "question": "Plan trip to Goa"
}
🔹 API Endpoint
@app.post("/query")
async def query_travel_agent(query: QueryRequest):

👉 Endpoint:

POST /query

👉 Input:

{
  "question": "Plan a trip"
}
🔹 Try Block
try:
    print(query)

👉 Debugging — prints incoming request

🔥 Core Part (Agent Initialization)
graph = GraphBuilder(model_provider="groq")
react_app = graph()

👉 What happens here:

GraphBuilder creates agent workflow
model_provider="groq" → LLM provider
graph() → builds executable agent

👉 Equivalent to:

"Create my AI agent system"

🔹 (Optional) Graph Visualization
png_graph = react_app.get_graph().draw_mermaid_png()

with open("my_graph.png", "wb") as f:
    f.write(png_graph)

👉 This is 🔥 feature:

Converts agent workflow → graph diagram
Saves as image

📌 Helps debug:

tool flow
decision steps
🔹 Prepare Input for Agent
messages = {"messages": [query.question]}

👉 Agent expects input format like:

{
  "messages": ["Plan Goa trip"]
}
🔹 Invoke Agent
output = react_app.invoke(messages)

👉 This is the execution step

Inside this:

LLM decides tools
Calls:
weather tool
places tool
expense tool
Combines everything
🔹 Extract Final Output
if isinstance(output, dict) and "messages" in output:
    final_output = output["messages"][-1].content
else:
    final_output = str(output)

👉 Why this?

Because agent returns:

{
  "messages": [ ..., AIResponse ]
}

👉 So we take:

Last message = final answer
🔹 Return Response
return {"answer": final_output}

👉 Sent back to frontend:

{
  "answer": "Your travel plan..."
}
🔴 Error Handling
except Exception as e:
    return JSONResponse(status_code=500, content={"error": str(e)})

👉 If anything fails:

Return HTTP 500
Send error message
🧠 2. Architecture Flow (FULL SYSTEM)
🔄 Complete Flow Diagram
[ User (Browser - Streamlit UI) ]
                ↓
        streamlit_app.py
                ↓
     POST /query (HTTP Request)
                ↓
        FastAPI Backend (main.py)
                ↓
     QueryRequest Validation (Pydantic)
                ↓
     GraphBuilder (Agent Creation)
                ↓
        Agent Workflow Execution
                ↓
   ┌──────────────┬──────────────┬──────────────┐
   ↓              ↓              ↓
Weather Tool   Places Tool   Expense Tool
   ↓              ↓              ↓
   └──────────────┴──────────────┘
                ↓
         LLM Combines Output
                ↓
        Final Travel Plan
                ↓
     FastAPI Response (JSON)
                ↓
        Streamlit Displays UI
🧠 Internal Agent Flow (VERY IMPORTANT)
User Query
   ↓
LLM (Reasoning)
   ↓
Decide Tool
   ↓
Call Tool
   ↓
Get Result
   ↓
Repeat if needed
   ↓
Final Answer

👉 This is called:

ReAct Agent Pattern (Reason + Act)

🎯 3. Interview Explanation (VERY POWERFUL)

Say this:

"The backend is built using FastAPI, where I defined a /query endpoint that accepts user input validated via Pydantic. The core logic uses a custom GraphBuilder that constructs an agentic workflow powered by an LLM. The agent dynamically invokes tools such as weather APIs, place search, and expense calculators using a ReAct-style reasoning loop. The final response is extracted from the agent's message state and returned to the frontend."
'''
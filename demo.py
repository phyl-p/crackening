# ============================================================================
# SETUP & CONFIGURATION
# ============================================================================

import os
from typing import TypedDict, List
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage

# Load API key from .env file
load_dotenv()
api_key = os.environ["OPENAI_API_KEY"]

# Initialize AI model (gpt-4o-mini = cheaper, temperature=0.2 = slightly creative)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

# ============================================================================
# LANGGRAPH WORKFLOW SETUP  
# ============================================================================

# Define state - this tracks conversation history between workflow steps
class AgentState(TypedDict):
    messages: List

# Define the AI processing function - this is our workflow "node"
def call_llm(state: AgentState):
    response = llm.invoke(state["messages"])
    return {"messages": state["messages"] + [response]}

# Build the workflow graph: Start → AI Processing → End
graph_builder = StateGraph(AgentState)
graph_builder.add_node("llm_node", call_llm)
graph_builder.set_entry_point("llm_node")
graph_builder.add_edge("llm_node", END)

app = graph_builder.compile()

# ============================================================================
# INTERACTIVE CHAT LOOP
# ============================================================================

print("🤖 AI Chat Started! Type 'quit' to exit.")
print("-" * 50)

chat_history = []  # Tracks entire conversation for AI memory

while True:
    user_input = input("\n👤 You: ")
    
    if user_input.lower() == 'quit':
        print("👋 Goodbye!")
        break
    
    # Add user message and get AI response
    chat_history.append(HumanMessage(content=user_input))
    
    try:
        result = app.invoke({"messages": chat_history})
        chat_history = result['messages']
        print(f"🤖 AI: {chat_history[-1].content}")
    except Exception as e:
        print(f"❌ Error: {e}")
        chat_history.pop()  # Remove failed message
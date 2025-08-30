# ============================================================================
# SETUP & CONFIGURATION
# ============================================================================

import os
from typing import TypedDict, List, Literal
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from langchain_core.tools import tool
import math

# Load API key from .env file
load_dotenv()
api_key = os.environ["OPENAI_API_KEY"]

# ============================================================================
# CALCULATION TOOLS
# ============================================================================

@tool
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b

@tool
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b

@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

@tool
def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

@tool
def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent."""
    return base ** exponent

@tool
def square_root(x: float) -> float:
    """Calculate the square root of x."""
    if x < 0:
        return "Error: Cannot calculate square root of negative number"
    return math.sqrt(x)

# Collect all tools
calculation_tools = [add, subtract, multiply, divide, power, square_root]

# Initialize AI model with tools attached
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
llm_with_tools = llm.bind_tools(calculation_tools)

# ============================================================================
# LANGGRAPH WORKFLOW SETUP
# ============================================================================

# Define state - tracks conversation and tool calls
class AgentState(TypedDict):
    messages: List

# Create tool map for execution
tool_map = {tool.name: tool for tool in calculation_tools}

def call_llm(state: AgentState):
    """LLM processing node - generates responses or tool calls."""
    print("🧠 AI is thinking...")
    response = llm_with_tools.invoke(state["messages"])
    
    # Show what the AI decided to do
    if hasattr(response, 'tool_calls') and response.tool_calls:
        print("💭 AI decided to use tools to solve this problem")
    else:
        print("💭 AI is providing a direct response")
    
    return {"messages": state["messages"] + [response]}

def call_tools(state: AgentState):
    """Tool execution node - runs tools when LLM requests them."""
    last_message = state["messages"][-1]
    tool_calls = last_message.tool_calls
    
    print(f"⚡ Executing {len(tool_calls)} tool call(s)...")
    
    tool_messages = []
    for i, tool_call in enumerate(tool_calls, 1):
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        
        print(f"🔧 [{i}] Calling {tool_name}({', '.join(f'{k}={v}' for k, v in tool_args.items())})")
        
        try:
            result = tool_map[tool_name].invoke(tool_args)
            print(f"✅ [{i}] Result: {result}")
            tool_messages.append(ToolMessage(content=str(result), tool_call_id=tool_call["id"]))
        except Exception as e:
            print(f"❌ [{i}] Error: {str(e)}")
            tool_messages.append(ToolMessage(content=f"Error: {str(e)}", tool_call_id=tool_call["id"]))
    
    print("🔄 Returning to AI for final response...")
    return {"messages": state["messages"] + tool_messages}

def should_continue(state: AgentState) -> Literal["tools", "end"]:
    """Routing function - decides if we need to call tools or end."""
    last_message = state["messages"][-1]
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "tools"
    return "end"

# Build the enhanced workflow graph: LLM → (Tools if needed) → End
graph_builder = StateGraph(AgentState)
graph_builder.add_node("llm", call_llm)
graph_builder.add_node("tools", call_tools)

graph_builder.set_entry_point("llm")
graph_builder.add_conditional_edges("llm", should_continue, {"tools": "tools", "end": END})
graph_builder.add_edge("tools", "llm")  # After tools, go back to LLM for final response

app = graph_builder.compile()

# ============================================================================
# INTERACTIVE CHAT LOOP WITH TOOLS
# ============================================================================

print("🤖 AI Calculator Agent Started! I can help with math calculations.")
print("💡 Try asking me: 'What's 15 * 23 + 45?' or 'Calculate the square root of 144'")
print("Type 'quit' to exit.")
print("-" * 70)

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
        
        # Find the last AI message (not tool messages)
        last_ai_message = None
        for msg in reversed(chat_history):
            if isinstance(msg, AIMessage):
                last_ai_message = msg
                break
        
        if last_ai_message and last_ai_message.content:
            print(f"🤖 AI: {last_ai_message.content}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        chat_history.pop()  # Remove failed message
# Crackening Starter-Kit

A hands-on LangGraph demo project to kickstart your hackathon journey! Learn to build conversational AI agents that can use tools to solve real problems.

## What's Included

- **demo.py** - Basic conversational agent with memory
- **demo_with_tools.py** - Advanced agent with calculation tools  
- **requirements.txt** - All dependencies
- **example.env** - Template for your API key

## Getting Started

### 1. Open your development environment
1. Open VS Code (or your preferred IDE)
2. Open the integrated terminal (Terminal → New Terminal in VS Code)

### 2. Clone this repository
```bash
git clone [repository-url]  # Replace with actual GitHub URL
cd crackening
```

### 3. Set up Python environment (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Installation
```bash
pip install -r requirements.txt
```

### 5. Set up your OpenAI API Key

#### Join the Hackathon OpenAI Organization
1. Check your email for an invitation to join our hackathon OpenAI organization
2. Click the invitation link and accept to join the organization
3. Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
4. Make sure you're in the hackathon organization (check the dropdown in top-right)
5. Click "Create new secret key" 
6. Give it a name like "hackathon-project"
7. Copy the API key (it starts with `sk-`)
8. DO NOT SHARE! This is for your eyes only and should only EVER be written to your .env file, which will not be uploaded to github due to the .gitignore preventing it!

#### Add the API Key to Your Project
1. Copy the example environment file:
```bash
cp example.env .env
```

2. Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your_actual_api_key_here
```

### 6. Run the basic demo
```bash
python demo.py
```

**💡 Cost Tip:** The demo uses `gpt-4o-mini` by default - this is intentional! Start with smaller/cheaper models during development to avoid high API costs. Only switch to larger models when needed for final demos or performance testing.

### 7. Try the Advanced Demo with Tools

Now let's see an agent that can perform calculations! This demo shows how agents can use tools to solve problems.

```bash
python demo_with_tools.py
```

**What you'll see:**
- 🧠 The AI's thinking process in real-time
- 🔧 Tool usage with parameters and results
- ✅ Successful calculations or ❌ errors
- 🔄 The complete workflow from question to answer

**Available tools:** add, subtract, multiply, divide, power, square_root

**Try asking:**
- "What's 15 * 23 + 45?"
- "Calculate the square root of 144"
- "What's 2 to the power of 8?"

This demonstrates **tool-calling** - a key capability for building agents that can perform actions beyond chatting. The agent decides when to use tools vs. providing direct responses.

## You may be overloaded with information at this point. I'll make it easy by offering my suggestion on how to approach this Hackathon for someone without much GenAI Engineering experience

**Step 1**: Watch this excellent tutorial to understand LangGraph workflows:
[LangGraph Tutorial - Building Effective AI Workflows](https://www.youtube.com/watch?v=aHCDrAbH_go)

**Step 2**: Follow along and build your own interesting workflows, here are some examples to spark your imagination:
- Multi-agent research systems
- Code generation and testing pipelines  
- Document processing chains

**Step 3**: Expose your workflow as a tool that your agent can use

## Troubleshooting

**"OpenAI API key not found"**: Make sure your .env file is in the same directory as the Python files and contains `OPENAI_API_KEY=sk-...`

**"Module not found"**: Activate your virtual environment with `source venv/bin/activate` (or `venv\Scripts\activate` on Windows)

**Need help?** Check the [LangGraph Documentation](https://langchain-ai.github.io/langgraph/) or [LangChain Docs](https://python.langchain.com/docs/)

@echo off
echo Fixing LangGraph dependencies...

echo Step 1: Uninstalling all LangChain/LangGraph packages...
pip uninstall -y langchain langchain-core langchain-openai langchain-community langgraph langgraph-checkpoint langgraph-sdk langsmith langgraph-cli langgraph-api langgraph-runtime-inmem

echo Step 2: Installing compatible versions...
pip install langchain-core==0.3.80
pip install langsmith==0.4.53
pip install langchain==0.3.7
pip install langchain-openai==0.2.8
pip install langchain-community==0.3.7

echo Step 3: Installing LangGraph with latest versions...
pip install langgraph==1.0.4
pip install langgraph-checkpoint==3.0.1

echo Step 4: Installing LangGraph CLI...
pip install "langgraph-cli[inmem]"

echo Done! Try starting the studio now.
pause
[Hands On] Setting Up Our Environment- Cheat Sheet
Quick Project Setup: Copy-Paste These Commands for lazy folks like me ;)

git checkout --orphan project/langchain-mcp-adapters

git rm -rf .

uv init

uv venv

source .venv/bin/activate

uv add langchain-mcp-adapters langgraph langchain-openai

uv add python-dotenv

git add .

(Commit command via Cursor AI - not explicitly listed)

(Push command - not explicitly listed, but implied after setting upstream)

Alternative commands to clone the resulting state:

git clone -b project/langchain-mcp-adapters https://github.com/emarco177/mcp-crash-course.git
cd langchain-mcp-adapters
git checkout f3567e5babb9bc91e8406d41ee82f2331f5641fe

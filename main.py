from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama

load_dotenv()


@tool
def search(query: str) -> str:
    """Search for information about a given query."""
    print(f"Searching for: {query}")
    return "Tokyo weather is sunny"


llm = ChatOllama(
    temperature=0,
    model="qwen3:0.6b"
)

tools = [search]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful research assistant."
)


def main():
    result = agent.invoke({
        "messages": [
            HumanMessage(content="What is the weather in Tokyo?")
        ]
    })

    print(result)


if __name__ == "__main__":
    main()
import os

from dotenv import load_dotenv
from mcp.client.streamable_http import streamablehttp_client
from strands import Agent
from strands.tools.mcp.mcp_client import MCPClient
from strands.models.mistral import MistralModel

load_dotenv()


def main():
    MistralLabModel = MistralModel(
        api_key=os.environ["MISTRAL_API_KEY"],
        model_id="mistral-large-latest",
    )

    mcp_server_url = os.environ["MCP_SERVER_URL"]

    print("\nConnecting to BkHK MCP Server...")

    def create_streamable_http_transport():
        return streamablehttp_client(mcp_server_url)

    streamable_http_mcp_client = MCPClient(create_streamable_http_transport)
    try:
        with streamable_http_mcp_client:
            mcp_tools = streamable_http_mcp_client.list_tools_sync()
            print(f"Available tools: {[tool.tool_name for tool in mcp_tools]}")

            agent_name = os.environ["AGENT_NAME"]
            description = os.environ["AGENT_DESCRIPTION"]
            system_prompt = os.environ["AGENT_SYSTEM_PROMPT"]

            agent = Agent(
                model=MistralLabModel,
                description=description,
                system_prompt=system_prompt,
                name=agent_name,
                tools=[mcp_tools[0]]
            )

            print(f"\nHi I am your {agent_name}. Ask me anything about early childhood and parenting!\n(Type 'exit', 'quit' or 'bye' to end the session)")

            while True:
                user_input = input("\n Your request: ")
                if user_input.lower() in ["exit", "quit", "bye"]:
                    print("🎭 See you later!")
                    break

                print("\n Examinating ...\n")
                agent(user_input)

    except Exception as e:
        print(f"❌ Connection failed: {e}")


if __name__ == "__main__":
    main()

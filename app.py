"""
Enterprise MCP Demo - Chainlit + Semantic Kernel + Azure OpenAI
===============================================================
A chat interface demonstrating how MCP connects AI to enterprise data sources.
"""

import chainlit as cl
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.connectors.mcp import MCPStdioPlugin
from semantic_kernel.contents import ChatHistory
from semantic_kernel.connectors.ai import FunctionChoiceBehavior
import os

# Store MCP plugin reference for cleanup
mcp_plugin = None


@cl.on_chat_start
async def start():
    """Initialize the chat session with Semantic Kernel and MCP."""
    global mcp_plugin

    # Check for required environment variables
    required_vars = ["AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY", "AZURE_OPENAI_DEPLOYMENT"]
    missing = [var for var in required_vars if not os.getenv(var)]
    if missing:
        await cl.Message(
            content=f"**Configuration Error**\n\nMissing environment variables:\n"
                    f"```\n{chr(10).join(missing)}\n```\n\n"
                    f"Please set these and restart:\n"
                    f"```bash\n"
                    f"export AZURE_OPENAI_ENDPOINT='https://your-resource.openai.azure.com/'\n"
                    f"export AZURE_OPENAI_API_KEY='your-key'\n"
                    f"export AZURE_OPENAI_DEPLOYMENT='gpt-4o'\n"
                    f"```"
        ).send()
        return

    # Initialize Semantic Kernel with Azure OpenAI
    kernel = Kernel()
    kernel.add_service(AzureChatCompletion(
        service_id="chat",
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY")
    ))

    # Connect to the MCP server
    try:
        mcp_plugin = MCPStdioPlugin(
            name="Enterprise",
            description="Enterprise data tools for documents, clients, and billing",
            command="python",
            args=["enterprise_mcp_server.py"],
        )
        await mcp_plugin.__aenter__()
        kernel.add_plugin(mcp_plugin)
    except Exception as e:
        await cl.Message(
            content=f"**MCP Connection Error**\n\nFailed to connect to MCP server:\n```\n{str(e)}\n```"
        ).send()
        return

    # Store kernel and chat history in session
    cl.user_session.set("kernel", kernel)
    cl.user_session.set("history", ChatHistory())

    # Get tool names for display
    tool_names = list(mcp_plugin.functions.keys()) if mcp_plugin.functions else []
    tool_count = len(tool_names)

    # Welcome message
    await cl.Message(
        content=f"## Enterprise AI Assistant\n\n"
                f"Connected to **{tool_count} enterprise tools** via MCP:\n\n"
                f"**Document Management** (iManage-style)\n"
                f"- Search, browse, and retrieve documents\n"
                f"- Track checked-out files and versions\n\n"
                f"**Client Knowledge Base**\n"
                f"- Client profiles and contacts\n"
                f"- Engagement history and notes\n\n"
                f"**Timesheet & Billing**\n"
                f"- Project budgets and utilization\n"
                f"- Consultant hours tracking\n\n"
                f"---\n\n"
                f"**Try these examples:**\n"
                f"- *\"Prepare me for a meeting with Acme Corp\"*\n"
                f"- *\"Search for documents about regulatory compliance\"*\n"
                f"- *\"How many hours have we billed to Nexus this quarter?\"*\n"
                f"- *\"Who is the primary contact at GreenLeaf Healthcare?\"*"
    ).send()


@cl.on_message
async def main(message: cl.Message):
    """Handle incoming chat messages."""
    kernel = cl.user_session.get("kernel")
    history = cl.user_session.get("history")

    if not kernel:
        await cl.Message(content="Session not initialized. Please refresh the page.").send()
        return

    # Add user message to history
    history.add_user_message(message.content)

    # Configure function calling (auto mode lets the LLM decide when to use tools)
    settings = kernel.get_prompt_execution_settings_from_service_id("chat")
    settings.function_choice_behavior = FunctionChoiceBehavior.Auto()

    # System prompt to guide the assistant
    system_prompt = """You are an enterprise AI assistant that helps users access company data.
You have access to tools for:
1. Document Management - Search and retrieve documents from workspaces/matters
2. Client Knowledge Base - Look up client information, contacts, and engagement history
3. Timesheet & Billing - Query project budgets, hours, and utilization

When users ask questions, use the appropriate tools to fetch real data.
Provide concise, helpful responses based on the data returned.
If a tool returns structured data, summarize the key points for the user."""

    # Build the prompt
    full_prompt = f"{system_prompt}\n\n{history.to_prompt()}"

    # Show thinking indicator
    msg = cl.Message(content="")
    await msg.send()

    try:
        # Invoke the kernel with function calling enabled
        result = await kernel.invoke_prompt(
            full_prompt,
            settings=settings
        )

        # Update the message with the response
        response = str(result)
        msg.content = response
        await msg.update()

        # Add assistant response to history
        history.add_assistant_message(response)

    except Exception as e:
        msg.content = f"**Error**\n\n```\n{str(e)}\n```"
        await msg.update()


@cl.on_chat_end
async def end():
    """Clean up MCP connection when chat ends."""
    global mcp_plugin
    if mcp_plugin:
        try:
            await mcp_plugin.__aexit__(None, None, None)
        except:
            pass
        mcp_plugin = None


@cl.on_stop
async def stop():
    """Handle stop button press."""
    await cl.Message(content="*Stopped*").send()

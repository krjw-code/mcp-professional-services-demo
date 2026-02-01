# Enterprise MCP Server Demo

A demonstration MCP (Model Context Protocol) server for professional services firms, showing how AI assistants can seamlessly access multiple enterprise data sources through a single protocol.

## 🎯 What This Demo Shows

This server demonstrates the **"USB-C for AI"** concept - one protocol connecting to multiple data sources:

1. **Document Management (iManage-style)** - Search, browse, and retrieve documents from workspaces/matters
2. **Timesheet/Billing** - Hours logged, project budgets, consultant utilization
3. **Knowledge Base** - Client information, contacts, engagement history

### The Power of MCP

Instead of building separate integrations for each system, MCP provides a universal interface. In this demo, an AI assistant can:

- Search documents across all client matters
- Look up client information before a meeting
- Check how many hours were billed last quarter  
- See project budget status
- Find who has documents checked out
- Prepare comprehensive meeting briefings (combining ALL THREE data sources!)

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip or uv package manager

### Installation

```bash
# Clone or download this folder
cd mcp-demo

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Server

```bash
# Run directly
python enterprise_mcp_server.py

# Or with the MCP CLI (for debugging)
mcp dev enterprise_mcp_server.py
```

### Testing with MCP Inspector

The easiest way to test your server:

```bash
# Install MCP Inspector globally
npx @modelcontextprotocol/inspector python enterprise_mcp_server.py
```

This opens a web UI where you can:
- See all available tools
- Test each tool with different parameters
- View the JSON responses

### Chat Interface Demo (Chainlit + Semantic Kernel)

For a polished demo with a chat UI, we've included a Chainlit application that uses Microsoft Semantic Kernel for AI orchestration:

```bash
# Install additional dependencies
pip install chainlit semantic-kernel[mcp]

# Set Azure OpenAI credentials
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_API_KEY="your-key"
export AZURE_OPENAI_DEPLOYMENT="gpt-4o"

# Run the chat interface
chainlit run app.py -w
```

Then open **http://localhost:8000** in your browser.

**Architecture:**
```
+---------------------------+
|      Chainlit Web UI      |  <-- Polished chat interface
+---------------------------+
            |
    Semantic Kernel (orchestration)
            |
      MCP stdio transport
            |
+---------------------------+
|  enterprise_mcp_server.py |  <-- Your MCP server (unchanged)
+---------------------------+
```

**Why this stack?**
- **Chainlit** - Beautiful, production-ready chat UI
- **Semantic Kernel** - Microsoft's AI orchestration framework with native MCP support
- **MCP** - Universal protocol connecting AI to your enterprise tools

**Example queries to try:**
- "Prepare me for a meeting with Acme Corp"
- "Search for documents about regulatory compliance"
- "How many hours have we billed to Nexus this quarter?"
- "Who is the primary contact at GreenLeaf Healthcare?"

## 🔧 Available Tools

### Document Management Tools (iManage-style)

| Tool | Description |
|------|-------------|
| `search_documents` | Search docs by query, client, workspace, type, author, status |
| `get_document_details` | Get full document metadata and summary |
| `get_workspace_documents` | List all documents in a workspace/matter |
| `list_workspaces` | List workspaces with filters (client, status, practice area) |
| `get_recent_documents` | Get recently modified documents |
| `get_checked_out_documents` | See who has documents checked out |

### Knowledge Base Tools

| Tool | Description |
|------|-------------|
| `get_client_info` | Get detailed client profile (contacts, engagements, notes) |
| `search_clients` | Search clients by industry, tier, or contract value |
| `get_client_contacts` | Get contact list for a specific client |

### Timesheet/Billing Tools

| Tool | Description |
|------|-------------|
| `get_billable_hours` | Query hours by client, project, date range, or consultant |
| `get_project_status` | See budget vs actual for projects |
| `get_consultant_utilization` | Utilization metrics by week/month/quarter |

### Combined Intelligence

| Tool | Description |
|------|-------------|
| `prepare_client_meeting` | **THE MAGIC** - Comprehensive briefing from ALL THREE systems |

## 📋 Demo Script for Presentations

Here's a suggested flow for demonstrating MCP:

### Scene 1: The Problem (Before MCP)
"Imagine you're a consultant preparing for a client meeting. You need to:
- Check the CRM for client details and contacts
- Look at iManage for recent documents and work products
- Review the billing system for recent hours
- Check project management for budget status

That's 4 different systems, 4 different logins, manual copy-paste..."

### Scene 2: Document Search Demo
**Demo Query 1: Find documents**
```
"Find all documents related to supply chain for Acme"
```
→ Shows `search_documents` returning reports, presentations, analysis files

**Demo Query 2: Check what's being worked on**
```
"What documents are currently checked out?"
```
→ Shows `get_checked_out_documents` - real-time collaboration visibility

### Scene 3: The Magic - Combined Intelligence
**Demo Query 3: Prepare for meeting**
```
"I have a meeting with Acme Corp tomorrow. Prepare me a complete briefing."
```
→ Shows `prepare_client_meeting` pulling from ALL THREE systems:
- Client background and relationship notes (Knowledge Base)
- Key contacts to expect (Knowledge Base)
- Active projects and budget status (Billing)
- Recent documents and work products (Document Management)
- Who has what checked out (Document Management)
- Talking points synthesized from all data

### Scene 4: The Architecture
"Notice what happened:
- ONE protocol (MCP)
- THREE data sources (iManage + Billing + CRM)
- AI intelligently orchestrated the tools
- No custom integration code between systems"

## 📊 Sample Data

The demo includes realistic sample data for a professional services firm:

### Clients
- **Acme Corporation** (Manufacturing, Gold tier, $450K ACV)
- **Nexus Financial Group** (Financial Services, Platinum tier, $780K ACV)
- **GreenLeaf Healthcare** (Healthcare, Silver tier, $220K ACV)
- **Vertex Technologies** (Technology, Gold tier, $380K ACV)

### Workspaces/Matters
- WS-ACME-2025-SC: Acme Corp - Supply Chain Audit 2025
- WS-NEXUS-2025-REG: Nexus Financial - Regulatory Compliance 2025
- WS-NEXUS-2025-BANK: Nexus Financial - Core Banking Modernization
- WS-VERTEX-2025-MA: Vertex Technologies - M&A Due Diligence
- WS-GREEN-2025-REV: GreenLeaf Healthcare - Revenue Cycle

### Document Types
- Engagement Letters, Reports, Presentations
- Analysis (Excel), Technical Documents (PDF)
- Process Maps, Trackers, Interview Notes

### Consultants
- Jennifer Adams, David Kim, Rachel Green, Marcus Thompson, Alex Rivera

## 🔌 Connecting to Claude Desktop

To use this server with Claude Desktop, add to your Claude config:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "enterprise-services": {
      "command": "python",
      "args": ["/full/path/to/enterprise_mcp_server.py"]
    }
  }
}
```

Then restart Claude Desktop.

## 🏗️ Architecture

### Option A: Direct Integration (Claude Desktop, MCP Inspector)
```
┌─────────────────────────────────────────────────────────────────┐
│                        AI Assistant                              │
│                    (Claude Desktop, etc.)                        │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ MCP Protocol (JSON-RPC over stdio)
                              ▼
```

### Option B: Chainlit + Semantic Kernel (Web Chat UI)
```
┌─────────────────────────────────────────────────────────────────┐
│                    Chainlit Web UI                               │
│                  (http://localhost:8000)                         │
└─────────────────────────────────────────────────────────────────┘
                              │
                    Semantic Kernel + Azure OpenAI
                              │
                              │ MCP Protocol (JSON-RPC over stdio)
                              ▼
```

### MCP Server (shared by both options)
┌─────────────────────────────────────────────────────────────────┐
│                    Enterprise MCP Server                         │
│  ┌─────────────────────────┐   ┌─────────────────────────────┐  │
│  │     Knowledge Base      │   │    Timesheet/Billing        │  │
│  │  ──────────────────     │   │  ─────────────────────      │  │
│  │  • get_client_info      │   │  • get_billable_hours       │  │
│  │  • search_clients       │   │  • get_project_status       │  │
│  │  • get_client_contacts  │   │  • get_consultant_util...   │  │
│  └─────────────────────────┘   └─────────────────────────────┘  │
│                                                                  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              Combined Intelligence                         │  │
│  │  • prepare_client_meeting (uses both data sources)        │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┴───────────────┐
              ▼                               ▼
    ┌─────────────────┐             ┌─────────────────┐
    │   CRM / Client  │             │     ERP /       │
    │    Database     │             │  Billing System │
    │  (simulated)    │             │   (simulated)   │
    └─────────────────┘             └─────────────────┘
```

## 🎓 Key Takeaways for Your Presentation

1. **MCP solves the N×M problem**: Instead of N models × M tools = N×M integrations, you get N + M implementations

2. **Universal protocol**: Same interface whether connecting to a CRM, billing system, or any other tool

3. **AI picks the tools**: The model decides which tools to call based on the user's question

4. **Composable**: Tools can be combined (like `prepare_client_meeting`) for richer capabilities

5. **Industry adoption**: OpenAI, Google, Microsoft, and thousands of developers now support MCP

## 📚 Resources

- [MCP Specification](https://modelcontextprotocol.io)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Example MCP Servers](https://github.com/modelcontextprotocol/servers)
- [Anthropic's MCP Announcement](https://www.anthropic.com/news/model-context-protocol)

## License

MIT - Feel free to use this demo for your presentations!

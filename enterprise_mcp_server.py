"""
Enterprise MCP Server Demo
==========================
A professional services firm MCP server demonstrating how a single protocol
can connect AI to multiple enterprise data sources.

This server provides THREE tool categories:
1. Document Management (iManage-style) - Search, browse, retrieve documents
2. Timesheet/Billing - Track hours, projects, and billable work
3. Knowledge Base - Client information, contacts, and engagement history

Run with: python enterprise_mcp_server.py
Test with: MCP Inspector or Claude Desktop
"""

from datetime import datetime, timedelta
from typing import Any
import json
import random
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("enterprise-services")

# =============================================================================
# SAMPLE DATA - Simulating enterprise databases
# =============================================================================

# Client Knowledge Base
CLIENTS = {
    "acme-corp": {
        "id": "acme-corp",
        "name": "Acme Corporation",
        "industry": "Manufacturing",
        "since": "2022-03-15",
        "tier": "Gold",
        "annual_contract_value": 450000,
        "headquarters": "Chicago, IL",
        "employees": 2500,
        "description": "Global manufacturing company specializing in industrial equipment. Key focus areas include digital transformation and supply chain optimization.",
        "contacts": [
            {"name": "Sarah Chen", "title": "CFO", "email": "s.chen@acme.com", "phone": "+1-312-555-0101", "primary": True},
            {"name": "Michael Torres", "title": "VP Operations", "email": "m.torres@acme.com", "phone": "+1-312-555-0102", "primary": False},
            {"name": "Lisa Wang", "title": "IT Director", "email": "l.wang@acme.com", "phone": "+1-312-555-0103", "primary": False}
        ],
        "engagements": [
            {"name": "Digital Transformation", "year": 2024, "value": 180000, "status": "completed", "lead": "Jennifer Adams"},
            {"name": "ERP Implementation", "year": 2023, "value": 320000, "status": "completed", "lead": "David Kim"},
            {"name": "Supply Chain Audit", "year": 2025, "value": 95000, "status": "active", "lead": "Rachel Green"}
        ],
        "notes": "Very responsive team. Sarah prefers email over calls. Annual planning meeting typically in November."
    },
    "nexus-financial": {
        "id": "nexus-financial",
        "name": "Nexus Financial Group",
        "industry": "Financial Services",
        "since": "2020-01-10",
        "tier": "Platinum",
        "annual_contract_value": 780000,
        "headquarters": "New York, NY",
        "employees": 5200,
        "description": "Full-service financial institution with retail banking, wealth management, and commercial lending divisions.",
        "contacts": [
            {"name": "Robert Martinez", "title": "COO", "email": "r.martinez@nexusfin.com", "phone": "+1-212-555-0201", "primary": True},
            {"name": "Amanda Foster", "title": "Chief Risk Officer", "email": "a.foster@nexusfin.com", "phone": "+1-212-555-0202", "primary": False},
            {"name": "James Wilson", "title": "Head of Technology", "email": "j.wilson@nexusfin.com", "phone": "+1-212-555-0203", "primary": False}
        ],
        "engagements": [
            {"name": "Risk Assessment Framework", "year": 2024, "value": 420000, "status": "completed", "lead": "Marcus Thompson"},
            {"name": "Regulatory Compliance Audit", "year": 2025, "value": 280000, "status": "active", "lead": "Jennifer Adams"},
            {"name": "Core Banking Modernization", "year": 2025, "value": 650000, "status": "active", "lead": "David Kim"}
        ],
        "notes": "High-touch client. Quarterly business reviews required. James is the key technical decision maker."
    },
    "greenleaf-health": {
        "id": "greenleaf-health",
        "name": "GreenLeaf Healthcare",
        "industry": "Healthcare",
        "since": "2023-06-01",
        "tier": "Silver",
        "annual_contract_value": 220000,
        "headquarters": "Boston, MA",
        "employees": 1800,
        "description": "Regional healthcare provider with 12 clinics and 2 hospitals. Focus on patient experience and operational efficiency.",
        "contacts": [
            {"name": "Dr. Patricia Coleman", "title": "CEO", "email": "p.coleman@greenleafhealth.com", "phone": "+1-617-555-0301", "primary": True},
            {"name": "Kevin O'Brien", "title": "CFO", "email": "k.obrien@greenleafhealth.com", "phone": "+1-617-555-0302", "primary": False}
        ],
        "engagements": [
            {"name": "Patient Experience Assessment", "year": 2024, "value": 85000, "status": "completed", "lead": "Rachel Green"},
            {"name": "Revenue Cycle Optimization", "year": 2025, "value": 145000, "status": "active", "lead": "Marcus Thompson"}
        ],
        "notes": "Growing relationship. Potential for expansion into their new facilities opening in 2026."
    },
    "vertex-tech": {
        "id": "vertex-tech",
        "name": "Vertex Technologies",
        "industry": "Technology",
        "since": "2021-09-20",
        "tier": "Gold",
        "annual_contract_value": 380000,
        "headquarters": "San Francisco, CA",
        "employees": 850,
        "description": "B2B SaaS company providing enterprise collaboration tools. Rapid growth, recently Series C funded.",
        "contacts": [
            {"name": "Emily Zhang", "title": "CEO", "email": "e.zhang@vertextech.io", "phone": "+1-415-555-0401", "primary": True},
            {"name": "Chris Anderson", "title": "VP Engineering", "email": "c.anderson@vertextech.io", "phone": "+1-415-555-0402", "primary": False},
            {"name": "Nina Patel", "title": "Head of Finance", "email": "n.patel@vertextech.io", "phone": "+1-415-555-0403", "primary": False}
        ],
        "engagements": [
            {"name": "IPO Readiness Assessment", "year": 2024, "value": 195000, "status": "completed", "lead": "Jennifer Adams"},
            {"name": "SOC 2 Compliance", "year": 2024, "value": 120000, "status": "completed", "lead": "David Kim"},
            {"name": "M&A Due Diligence Support", "year": 2025, "value": 250000, "status": "active", "lead": "Jennifer Adams"}
        ],
        "notes": "Fast-moving startup culture. Emily prefers Slack over email. Exploring acquisition targets."
    }
}

# =============================================================================
# DOCUMENT MANAGEMENT (iManage-style) - Simulating DMS
# =============================================================================

# Workspaces (Matters) - linked to clients
WORKSPACES = {
    "WS-ACME-2025-SC": {
        "id": "WS-ACME-2025-SC",
        "name": "Acme Corp - Supply Chain Audit 2025",
        "client_id": "acme-corp",
        "matter_number": "M-2025-0142",
        "created": "2024-10-01",
        "status": "active",
        "lead_partner": "Jennifer Adams",
        "practice_area": "Operations Consulting",
        "description": "Supply chain optimization and audit engagement"
    },
    "WS-ACME-2024-DT": {
        "id": "WS-ACME-2024-DT",
        "name": "Acme Corp - Digital Transformation 2024",
        "client_id": "acme-corp",
        "matter_number": "M-2024-0089",
        "created": "2024-01-15",
        "status": "closed",
        "lead_partner": "Jennifer Adams",
        "practice_area": "Digital Advisory",
        "description": "Enterprise-wide digital transformation initiative"
    },
    "WS-NEXUS-2025-REG": {
        "id": "WS-NEXUS-2025-REG",
        "name": "Nexus Financial - Regulatory Compliance 2025",
        "client_id": "nexus-financial",
        "matter_number": "M-2025-0156",
        "created": "2024-09-15",
        "status": "active",
        "lead_partner": "Jennifer Adams",
        "practice_area": "Risk & Compliance",
        "description": "Annual regulatory compliance audit and remediation"
    },
    "WS-NEXUS-2025-BANK": {
        "id": "WS-NEXUS-2025-BANK",
        "name": "Nexus Financial - Core Banking Modernization",
        "client_id": "nexus-financial",
        "matter_number": "M-2025-0167",
        "created": "2024-10-01",
        "status": "active",
        "lead_partner": "David Kim",
        "practice_area": "Technology Consulting",
        "description": "Core banking platform replacement and modernization"
    },
    "WS-VERTEX-2025-MA": {
        "id": "WS-VERTEX-2025-MA",
        "name": "Vertex Technologies - M&A Due Diligence",
        "client_id": "vertex-tech",
        "matter_number": "M-2025-0171",
        "created": "2024-11-01",
        "status": "active",
        "lead_partner": "Jennifer Adams",
        "practice_area": "Transaction Advisory",
        "description": "Due diligence support for potential acquisition targets"
    },
    "WS-GREEN-2025-REV": {
        "id": "WS-GREEN-2025-REV",
        "name": "GreenLeaf Healthcare - Revenue Cycle",
        "client_id": "greenleaf-health",
        "matter_number": "M-2025-0145",
        "created": "2024-10-15",
        "status": "active",
        "lead_partner": "Marcus Thompson",
        "practice_area": "Healthcare Consulting",
        "description": "Revenue cycle optimization and billing process improvement"
    }
}

# Documents stored in the DMS
DOCUMENTS = [
    # Acme - Supply Chain Audit
    {
        "id": "DOC-001",
        "name": "Supply Chain Audit - Engagement Letter",
        "workspace_id": "WS-ACME-2025-SC",
        "doc_type": "Engagement Letter",
        "extension": "docx",
        "author": "Jennifer Adams",
        "created": "2024-10-01",
        "modified": "2024-10-02",
        "modified_by": "Jennifer Adams",
        "version": 2,
        "size_kb": 245,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["engagement", "legal", "signed"],
        "summary": "Formal engagement letter for supply chain audit, signed by Sarah Chen (CFO). Scope includes supplier analysis, logistics review, and inventory optimization."
    },
    {
        "id": "DOC-002",
        "name": "Current State Assessment Report",
        "workspace_id": "WS-ACME-2025-SC",
        "doc_type": "Report",
        "extension": "docx",
        "author": "Rachel Green",
        "created": "2024-10-25",
        "modified": "2024-11-08",
        "modified_by": "Rachel Green",
        "version": 4,
        "size_kb": 1820,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["assessment", "analysis", "current-state"],
        "summary": "Comprehensive assessment of Acme's current supply chain. Key findings: 23% excess inventory, 3 underperforming suppliers, logistics costs 15% above benchmark."
    },
    {
        "id": "DOC-003",
        "name": "Supplier Performance Analysis",
        "workspace_id": "WS-ACME-2025-SC",
        "doc_type": "Analysis",
        "extension": "xlsx",
        "author": "Rachel Green",
        "created": "2024-11-01",
        "modified": "2024-11-15",
        "modified_by": "Alex Rivera",
        "version": 6,
        "size_kb": 3450,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["suppliers", "data", "performance"],
        "summary": "Detailed analysis of 47 suppliers across 5 categories. Includes scorecards, delivery metrics, quality ratings, and cost benchmarking."
    },
    {
        "id": "DOC-004",
        "name": "Draft Recommendations Presentation",
        "workspace_id": "WS-ACME-2025-SC",
        "doc_type": "Presentation",
        "extension": "pptx",
        "author": "Rachel Green",
        "created": "2024-12-01",
        "modified": "2025-01-10",
        "modified_by": "Rachel Green",
        "version": 8,
        "size_kb": 5200,
        "status": "draft",
        "checked_out": True,
        "checked_out_by": "Rachel Green",
        "tags": ["recommendations", "presentation", "executive"],
        "summary": "Executive presentation with 12 recommendations. Projected savings of $2.3M annually. Focus areas: supplier consolidation, inventory optimization, logistics renegotiation."
    },
    {
        "id": "DOC-005",
        "name": "Interview Notes - Operations Team",
        "workspace_id": "WS-ACME-2025-SC",
        "doc_type": "Notes",
        "extension": "docx",
        "author": "Rachel Green",
        "created": "2024-10-29",
        "modified": "2024-10-29",
        "modified_by": "Rachel Green",
        "version": 1,
        "size_kb": 156,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["interviews", "notes", "operations"],
        "summary": "Notes from interviews with Michael Torres and operations team. Key pain points: manual processes, lack of visibility, supplier communication gaps."
    },
    
    # Nexus - Regulatory Compliance
    {
        "id": "DOC-010",
        "name": "Regulatory Compliance Audit Plan",
        "workspace_id": "WS-NEXUS-2025-REG",
        "doc_type": "Plan",
        "extension": "docx",
        "author": "Jennifer Adams",
        "created": "2024-09-20",
        "modified": "2024-09-25",
        "modified_by": "Jennifer Adams",
        "version": 3,
        "size_kb": 890,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["audit", "plan", "regulatory"],
        "summary": "Comprehensive audit plan covering SOX, GDPR, and banking regulations. Timeline: 6 months. Key stakeholders identified."
    },
    {
        "id": "DOC-011",
        "name": "Gap Analysis - SOX Controls",
        "workspace_id": "WS-NEXUS-2025-REG",
        "doc_type": "Analysis",
        "extension": "xlsx",
        "author": "Jennifer Adams",
        "created": "2024-10-15",
        "modified": "2024-11-20",
        "modified_by": "Marcus Thompson",
        "version": 5,
        "size_kb": 2340,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["sox", "controls", "gap-analysis"],
        "summary": "SOX control gap analysis. 127 controls tested. 12 gaps identified (3 high, 5 medium, 4 low). Remediation roadmap included."
    },
    {
        "id": "DOC-012",
        "name": "Board Presentation - Q4 Compliance Status",
        "workspace_id": "WS-NEXUS-2025-REG",
        "doc_type": "Presentation",
        "extension": "pptx",
        "author": "Jennifer Adams",
        "created": "2024-12-10",
        "modified": "2024-12-17",
        "modified_by": "Jennifer Adams",
        "version": 4,
        "size_kb": 4100,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["board", "presentation", "compliance"],
        "summary": "Board-level presentation on compliance status. Overall rating: Satisfactory with improvements needed. 3 critical remediation items in progress."
    },
    {
        "id": "DOC-013",
        "name": "Remediation Tracker",
        "workspace_id": "WS-NEXUS-2025-REG",
        "doc_type": "Tracker",
        "extension": "xlsx",
        "author": "Marcus Thompson",
        "created": "2024-11-01",
        "modified": "2025-01-20",
        "modified_by": "Jennifer Adams",
        "version": 12,
        "size_kb": 567,
        "status": "active",
        "checked_out": True,
        "checked_out_by": "Jennifer Adams",
        "tags": ["remediation", "tracker", "status"],
        "summary": "Live tracker for 12 remediation items. 4 completed, 5 in progress, 3 pending. Next milestone: Feb 15, 2025."
    },
    
    # Nexus - Core Banking
    {
        "id": "DOC-020",
        "name": "Core Banking RFP Response Evaluation",
        "workspace_id": "WS-NEXUS-2025-BANK",
        "doc_type": "Evaluation",
        "extension": "docx",
        "author": "David Kim",
        "created": "2024-10-15",
        "modified": "2024-11-05",
        "modified_by": "David Kim",
        "version": 3,
        "size_kb": 2100,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["rfp", "evaluation", "vendors"],
        "summary": "Evaluation of 5 vendor RFP responses. Recommended vendor: Temenos. Scoring criteria: functionality (40%), cost (25%), implementation (20%), support (15%)."
    },
    {
        "id": "DOC-021",
        "name": "Technical Architecture Design",
        "workspace_id": "WS-NEXUS-2025-BANK",
        "doc_type": "Technical",
        "extension": "pdf",
        "author": "Alex Rivera",
        "created": "2024-11-20",
        "modified": "2024-12-15",
        "modified_by": "David Kim",
        "version": 7,
        "size_kb": 8900,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["architecture", "technical", "design"],
        "summary": "Target state architecture for core banking platform. Includes integration patterns, data migration strategy, and security framework."
    },
    {
        "id": "DOC-022",
        "name": "Data Migration Plan - Phase 1",
        "workspace_id": "WS-NEXUS-2025-BANK",
        "doc_type": "Plan",
        "extension": "docx",
        "author": "David Kim",
        "created": "2024-12-01",
        "modified": "2025-01-15",
        "modified_by": "Alex Rivera",
        "version": 5,
        "size_kb": 1450,
        "status": "draft",
        "checked_out": True,
        "checked_out_by": "Alex Rivera",
        "tags": ["migration", "data", "phase1"],
        "summary": "Phase 1 migration plan covering customer master data and account information. 2.3M records. Cutover window: March 2025."
    },
    
    # Vertex - M&A
    {
        "id": "DOC-030",
        "name": "Target Company A - Financial Analysis",
        "workspace_id": "WS-VERTEX-2025-MA",
        "doc_type": "Analysis",
        "extension": "xlsx",
        "author": "Jennifer Adams",
        "created": "2024-11-15",
        "modified": "2024-12-20",
        "modified_by": "Jennifer Adams",
        "version": 6,
        "size_kb": 4500,
        "status": "confidential",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["ma", "financial", "target-a", "confidential"],
        "summary": "Financial due diligence for Target A. Revenue: $45M, EBITDA: $8M. Valuation range: $85-95M. Key risks: customer concentration, tech debt."
    },
    {
        "id": "DOC-031",
        "name": "Target Company B - Tech Assessment",
        "workspace_id": "WS-VERTEX-2025-MA",
        "doc_type": "Assessment",
        "extension": "docx",
        "author": "Alex Rivera",
        "created": "2024-12-01",
        "modified": "2025-01-10",
        "modified_by": "Alex Rivera",
        "version": 4,
        "size_kb": 2300,
        "status": "confidential",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["ma", "technical", "target-b", "confidential"],
        "summary": "Technical due diligence for Target B. Modern tech stack (AWS, Kubernetes). Code quality: Good. Integration complexity: Medium. Estimated integration: 6-9 months."
    },
    {
        "id": "DOC-032",
        "name": "M&A Comparison Matrix",
        "workspace_id": "WS-VERTEX-2025-MA",
        "doc_type": "Analysis",
        "extension": "xlsx",
        "author": "Jennifer Adams",
        "created": "2024-12-15",
        "modified": "2025-01-18",
        "modified_by": "Jennifer Adams",
        "version": 8,
        "size_kb": 890,
        "status": "draft",
        "checked_out": True,
        "checked_out_by": "Jennifer Adams",
        "tags": ["ma", "comparison", "matrix"],
        "summary": "Side-by-side comparison of 3 acquisition targets. Scoring across 15 dimensions. Current recommendation: Target A for strategic fit, Target B for technology."
    },
    
    # GreenLeaf - Revenue Cycle
    {
        "id": "DOC-040",
        "name": "Revenue Cycle Process Map",
        "workspace_id": "WS-GREEN-2025-REV",
        "doc_type": "Process Map",
        "extension": "vsdx",
        "author": "Marcus Thompson",
        "created": "2024-11-01",
        "modified": "2024-11-20",
        "modified_by": "Marcus Thompson",
        "version": 3,
        "size_kb": 1200,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["process", "revenue-cycle", "mapping"],
        "summary": "End-to-end revenue cycle process map from patient registration to payment posting. 47 process steps identified, 12 manual handoffs."
    },
    {
        "id": "DOC-041",
        "name": "Denial Analysis Report",
        "workspace_id": "WS-GREEN-2025-REV",
        "doc_type": "Report",
        "extension": "docx",
        "author": "Marcus Thompson",
        "created": "2024-11-15",
        "modified": "2024-12-10",
        "modified_by": "Marcus Thompson",
        "version": 4,
        "size_kb": 1650,
        "status": "final",
        "checked_out": False,
        "checked_out_by": None,
        "tags": ["denials", "analysis", "billing"],
        "summary": "Analysis of claim denials over 12 months. Denial rate: 8.3% (industry avg: 5%). Top reasons: coding errors (34%), missing auth (28%), eligibility (22%)."
    }
]

# Timesheet/Billing Data
PROJECTS = {
    "ACME-2025-001": {"client_id": "acme-corp", "name": "Supply Chain Audit", "budget_hours": 400, "hourly_rate": 250},
    "NEXUS-2025-001": {"client_id": "nexus-financial", "name": "Regulatory Compliance Audit", "budget_hours": 800, "hourly_rate": 275},
    "NEXUS-2025-002": {"client_id": "nexus-financial", "name": "Core Banking Modernization", "budget_hours": 2000, "hourly_rate": 300},
    "GREEN-2025-001": {"client_id": "greenleaf-health", "name": "Revenue Cycle Optimization", "budget_hours": 500, "hourly_rate": 225},
    "VERTEX-2025-001": {"client_id": "vertex-tech", "name": "M&A Due Diligence Support", "budget_hours": 600, "hourly_rate": 285},
}

# Simulated timesheet entries (last 90 days of data)
def generate_timesheet_entries():
    """Generate realistic timesheet data."""
    entries = []
    consultants = ["Jennifer Adams", "David Kim", "Rachel Green", "Marcus Thompson", "Alex Rivera"]
    
    base_date = datetime(2025, 1, 23)  # Today's date
    
    # Q4 2024 entries (Oct-Dec)
    q4_entries = [
        # Acme - Supply Chain Audit
        {"date": "2024-10-15", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 8, "description": "Kickoff meeting and requirements gathering"},
        {"date": "2024-10-22", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 6, "description": "Current state assessment"},
        {"date": "2024-10-29", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 7, "description": "Supplier interviews"},
        {"date": "2024-11-05", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 8, "description": "Data analysis"},
        {"date": "2024-11-12", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 6, "description": "Process mapping"},
        {"date": "2024-11-19", "project": "ACME-2025-001", "consultant": "Alex Rivera", "hours": 5, "description": "Technology assessment support"},
        {"date": "2024-11-26", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 4, "description": "Draft findings review"},
        {"date": "2024-12-03", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 8, "description": "Recommendations development"},
        {"date": "2024-12-10", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 6, "description": "Executive presentation prep"},
        {"date": "2024-12-17", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 3, "description": "Final presentation"},
        
        # Nexus - Regulatory Compliance
        {"date": "2024-10-01", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Project planning"},
        {"date": "2024-10-08", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 7, "description": "Regulatory landscape review"},
        {"date": "2024-10-15", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Gap analysis"},
        {"date": "2024-10-22", "project": "NEXUS-2025-001", "consultant": "Marcus Thompson", "hours": 6, "description": "Risk assessment support"},
        {"date": "2024-10-29", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Control testing"},
        {"date": "2024-11-05", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 7, "description": "Documentation review"},
        {"date": "2024-11-12", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Stakeholder interviews"},
        {"date": "2024-11-19", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 6, "description": "Findings compilation"},
        {"date": "2024-11-26", "project": "NEXUS-2025-001", "consultant": "Marcus Thompson", "hours": 5, "description": "Remediation planning"},
        {"date": "2024-12-03", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Draft report"},
        {"date": "2024-12-10", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 4, "description": "Report revisions"},
        {"date": "2024-12-17", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 6, "description": "Board presentation"},
        
        # Nexus - Core Banking (large project)
        {"date": "2024-10-01", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Architecture review"},
        {"date": "2024-10-08", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Current systems assessment"},
        {"date": "2024-10-15", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 7, "description": "Vendor evaluation"},
        {"date": "2024-10-22", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Requirements workshops"},
        {"date": "2024-10-29", "project": "NEXUS-2025-002", "consultant": "Alex Rivera", "hours": 6, "description": "Integration analysis"},
        {"date": "2024-11-05", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Migration planning"},
        {"date": "2024-11-12", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Testing strategy"},
        {"date": "2024-11-19", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 7, "description": "Phase 1 implementation"},
        {"date": "2024-11-26", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 6, "description": "User training design"},
        {"date": "2024-12-03", "project": "NEXUS-2025-002", "consultant": "Alex Rivera", "hours": 8, "description": "Data migration prep"},
        {"date": "2024-12-10", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Go-live support"},
        {"date": "2024-12-17", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 6, "description": "Post-implementation review"},
        
        # GreenLeaf - Revenue Cycle
        {"date": "2024-11-01", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 8, "description": "Process discovery"},
        {"date": "2024-11-08", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 7, "description": "Billing workflow analysis"},
        {"date": "2024-11-15", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 8, "description": "Denial pattern analysis"},
        {"date": "2024-11-22", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 6, "description": "Coding review"},
        {"date": "2024-12-06", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 8, "description": "Technology assessment"},
        {"date": "2024-12-13", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 5, "description": "Interim findings"},
        
        # Vertex - M&A Due Diligence
        {"date": "2024-11-15", "project": "VERTEX-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Deal structure review"},
        {"date": "2024-11-22", "project": "VERTEX-2025-001", "consultant": "Jennifer Adams", "hours": 7, "description": "Financial analysis"},
        {"date": "2024-12-02", "project": "VERTEX-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Target company assessment"},
        {"date": "2024-12-09", "project": "VERTEX-2025-001", "consultant": "Alex Rivera", "hours": 6, "description": "Tech stack evaluation"},
        {"date": "2024-12-16", "project": "VERTEX-2025-001", "consultant": "Jennifer Adams", "hours": 5, "description": "Risk identification"},
    ]
    
    # January 2025 entries
    jan_entries = [
        {"date": "2025-01-06", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 6, "description": "Implementation support"},
        {"date": "2025-01-07", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Remediation tracking"},
        {"date": "2025-01-08", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Phase 2 planning"},
        {"date": "2025-01-09", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 7, "description": "Workflow redesign"},
        {"date": "2025-01-10", "project": "VERTEX-2025-001", "consultant": "Jennifer Adams", "hours": 8, "description": "Synergy analysis"},
        {"date": "2025-01-13", "project": "ACME-2025-001", "consultant": "Rachel Green", "hours": 5, "description": "Change management"},
        {"date": "2025-01-14", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Module configuration"},
        {"date": "2025-01-15", "project": "NEXUS-2025-001", "consultant": "Jennifer Adams", "hours": 6, "description": "Control validation"},
        {"date": "2025-01-16", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 8, "description": "Training development"},
        {"date": "2025-01-17", "project": "VERTEX-2025-001", "consultant": "Jennifer Adams", "hours": 7, "description": "Integration planning"},
        {"date": "2025-01-20", "project": "NEXUS-2025-002", "consultant": "David Kim", "hours": 8, "description": "Testing execution"},
        {"date": "2025-01-21", "project": "NEXUS-2025-002", "consultant": "Alex Rivera", "hours": 6, "description": "API integration"},
        {"date": "2025-01-22", "project": "GREEN-2025-001", "consultant": "Marcus Thompson", "hours": 7, "description": "Pilot preparation"},
    ]
    
    return q4_entries + jan_entries

TIMESHEET_ENTRIES = generate_timesheet_entries()


# =============================================================================
# DOCUMENT MANAGEMENT TOOLS (iManage-style)
# =============================================================================

@mcp.tool()
def search_documents(
    query: str = None,
    client_name: str = None,
    workspace_id: str = None,
    doc_type: str = None,
    author: str = None,
    status: str = None,
    modified_after: str = None,
    max_results: int = 20
) -> dict:
    """
    Search for documents in the document management system (iManage-style).
    
    Args:
        query: Search terms to match against document name, summary, or tags
        client_name: Filter by client name (partial match)
        workspace_id: Filter by specific workspace/matter ID
        doc_type: Filter by document type (e.g., "Report", "Presentation", "Analysis")
        author: Filter by document author
        status: Filter by status ("draft", "final", "confidential", "active")
        modified_after: Only documents modified after this date (YYYY-MM-DD)
        max_results: Maximum number of results to return
    
    Returns:
        List of matching documents with metadata
    """
    results = []
    
    for doc in DOCUMENTS:
        include = True
        
        # Text search across name, summary, and tags
        if query:
            query_lower = query.lower()
            searchable = f"{doc['name']} {doc['summary']} {' '.join(doc['tags'])}".lower()
            if query_lower not in searchable:
                include = False
        
        # Client filter (via workspace)
        if client_name and include:
            workspace = WORKSPACES.get(doc["workspace_id"], {})
            client = CLIENTS.get(workspace.get("client_id", ""), {})
            if client_name.lower() not in client.get("name", "").lower():
                include = False
        
        # Workspace filter
        if workspace_id and include:
            if doc["workspace_id"] != workspace_id:
                include = False
        
        # Document type filter
        if doc_type and include:
            if doc_type.lower() not in doc["doc_type"].lower():
                include = False
        
        # Author filter
        if author and include:
            if author.lower() not in doc["author"].lower():
                include = False
        
        # Status filter
        if status and include:
            if doc["status"].lower() != status.lower():
                include = False
        
        # Date filter
        if modified_after and include:
            if doc["modified"] < modified_after:
                include = False
        
        if include:
            workspace = WORKSPACES.get(doc["workspace_id"], {})
            client = CLIENTS.get(workspace.get("client_id", ""), {})
            results.append({
                "id": doc["id"],
                "name": doc["name"],
                "doc_type": doc["doc_type"],
                "extension": doc["extension"],
                "workspace": workspace.get("name", "Unknown"),
                "client": client.get("name", "Unknown"),
                "author": doc["author"],
                "modified": doc["modified"],
                "modified_by": doc["modified_by"],
                "version": doc["version"],
                "status": doc["status"],
                "checked_out": doc["checked_out"],
                "checked_out_by": doc["checked_out_by"],
                "size_kb": doc["size_kb"]
            })
    
    # Sort by modified date (most recent first)
    results.sort(key=lambda x: x["modified"], reverse=True)
    
    return {
        "count": len(results[:max_results]),
        "total_matches": len(results),
        "documents": results[:max_results]
    }


@mcp.tool()
def get_document_details(document_id: str) -> dict:
    """
    Get full details for a specific document including summary.
    
    Args:
        document_id: The document ID (e.g., "DOC-001")
    
    Returns:
        Complete document metadata and summary
    """
    for doc in DOCUMENTS:
        if doc["id"] == document_id:
            workspace = WORKSPACES.get(doc["workspace_id"], {})
            client = CLIENTS.get(workspace.get("client_id", ""), {})
            
            return {
                "status": "found",
                "document": {
                    **doc,
                    "workspace_name": workspace.get("name", "Unknown"),
                    "client_name": client.get("name", "Unknown"),
                    "matter_number": workspace.get("matter_number", "Unknown")
                }
            }
    
    return {
        "status": "not_found",
        "message": f"Document '{document_id}' not found"
    }


@mcp.tool()
def get_workspace_documents(
    workspace_id: str = None,
    client_name: str = None,
    include_summary: bool = False
) -> dict:
    """
    Get all documents in a workspace/matter.
    
    Args:
        workspace_id: Specific workspace ID (e.g., "WS-ACME-2025-SC")
        client_name: Get documents for all workspaces of a client
        include_summary: Include document summaries in results
    
    Returns:
        List of documents organized by workspace
    """
    # Find matching workspaces
    matching_workspaces = []
    
    if workspace_id:
        if workspace_id in WORKSPACES:
            matching_workspaces.append(workspace_id)
    elif client_name:
        for ws_id, ws in WORKSPACES.items():
            client = CLIENTS.get(ws.get("client_id", ""), {})
            if client_name.lower() in client.get("name", "").lower():
                matching_workspaces.append(ws_id)
    else:
        matching_workspaces = list(WORKSPACES.keys())
    
    results = {}
    for ws_id in matching_workspaces:
        workspace = WORKSPACES[ws_id]
        client = CLIENTS.get(workspace.get("client_id", ""), {})
        
        ws_docs = []
        for doc in DOCUMENTS:
            if doc["workspace_id"] == ws_id:
                doc_info = {
                    "id": doc["id"],
                    "name": doc["name"],
                    "doc_type": doc["doc_type"],
                    "extension": doc["extension"],
                    "author": doc["author"],
                    "modified": doc["modified"],
                    "version": doc["version"],
                    "status": doc["status"],
                    "checked_out": doc["checked_out"]
                }
                if include_summary:
                    doc_info["summary"] = doc["summary"]
                ws_docs.append(doc_info)
        
        # Sort by modified date
        ws_docs.sort(key=lambda x: x["modified"], reverse=True)
        
        results[ws_id] = {
            "workspace_name": workspace["name"],
            "client": client.get("name", "Unknown"),
            "matter_number": workspace["matter_number"],
            "status": workspace["status"],
            "document_count": len(ws_docs),
            "documents": ws_docs
        }
    
    return {
        "workspace_count": len(results),
        "workspaces": results
    }


@mcp.tool()
def list_workspaces(
    client_name: str = None,
    status: str = None,
    practice_area: str = None
) -> dict:
    """
    List all workspaces/matters with optional filters.
    
    Args:
        client_name: Filter by client name
        status: Filter by workspace status ("active" or "closed")
        practice_area: Filter by practice area
    
    Returns:
        List of workspaces with summary information
    """
    results = []
    
    for ws_id, workspace in WORKSPACES.items():
        include = True
        client = CLIENTS.get(workspace.get("client_id", ""), {})
        
        if client_name and include:
            if client_name.lower() not in client.get("name", "").lower():
                include = False
        
        if status and include:
            if workspace["status"].lower() != status.lower():
                include = False
        
        if practice_area and include:
            if practice_area.lower() not in workspace["practice_area"].lower():
                include = False
        
        if include:
            # Count documents
            doc_count = sum(1 for doc in DOCUMENTS if doc["workspace_id"] == ws_id)
            
            results.append({
                "id": ws_id,
                "name": workspace["name"],
                "client": client.get("name", "Unknown"),
                "matter_number": workspace["matter_number"],
                "status": workspace["status"],
                "lead_partner": workspace["lead_partner"],
                "practice_area": workspace["practice_area"],
                "created": workspace["created"],
                "document_count": doc_count
            })
    
    # Sort by created date (most recent first)
    results.sort(key=lambda x: x["created"], reverse=True)
    
    return {
        "count": len(results),
        "workspaces": results
    }


@mcp.tool()
def get_recent_documents(
    days: int = 7,
    client_name: str = None,
    author: str = None,
    max_results: int = 15
) -> dict:
    """
    Get recently modified documents.
    
    Args:
        days: Number of days to look back (default 7)
        client_name: Filter by client
        author: Filter by author
        max_results: Maximum results to return
    
    Returns:
        List of recently modified documents
    """
    from datetime import datetime, timedelta
    
    cutoff_date = (datetime(2025, 1, 24) - timedelta(days=days)).strftime("%Y-%m-%d")
    
    results = []
    for doc in DOCUMENTS:
        include = doc["modified"] >= cutoff_date
        
        if client_name and include:
            workspace = WORKSPACES.get(doc["workspace_id"], {})
            client = CLIENTS.get(workspace.get("client_id", ""), {})
            if client_name.lower() not in client.get("name", "").lower():
                include = False
        
        if author and include:
            if author.lower() not in doc["author"].lower() and author.lower() not in doc["modified_by"].lower():
                include = False
        
        if include:
            workspace = WORKSPACES.get(doc["workspace_id"], {})
            client = CLIENTS.get(workspace.get("client_id", ""), {})
            results.append({
                "id": doc["id"],
                "name": doc["name"],
                "doc_type": doc["doc_type"],
                "workspace": workspace.get("name", "Unknown"),
                "client": client.get("name", "Unknown"),
                "modified": doc["modified"],
                "modified_by": doc["modified_by"],
                "version": doc["version"],
                "status": doc["status"],
                "checked_out": doc["checked_out"],
                "checked_out_by": doc["checked_out_by"],
                "summary": doc["summary"]
            })
    
    results.sort(key=lambda x: x["modified"], reverse=True)
    
    return {
        "period": f"Last {days} days",
        "count": len(results[:max_results]),
        "documents": results[:max_results]
    }


@mcp.tool()
def get_checked_out_documents(user: str = None) -> dict:
    """
    Get list of documents currently checked out.
    
    Args:
        user: Filter by user who has the document checked out
    
    Returns:
        List of checked out documents
    """
    results = []
    
    for doc in DOCUMENTS:
        if doc["checked_out"]:
            if user and user.lower() not in doc["checked_out_by"].lower():
                continue
            
            workspace = WORKSPACES.get(doc["workspace_id"], {})
            client = CLIENTS.get(workspace.get("client_id", ""), {})
            
            results.append({
                "id": doc["id"],
                "name": doc["name"],
                "workspace": workspace.get("name", "Unknown"),
                "client": client.get("name", "Unknown"),
                "checked_out_by": doc["checked_out_by"],
                "doc_type": doc["doc_type"],
                "version": doc["version"]
            })
    
    return {
        "count": len(results),
        "checked_out_documents": results
    }


# =============================================================================
# KNOWLEDGE BASE TOOLS
# =============================================================================

@mcp.tool()
def get_client_info(client_name: str) -> dict:
    """
    Get detailed information about a client including contacts, engagement history, and notes.
    
    Args:
        client_name: Full or partial name of the client (e.g., "Acme", "Nexus Financial")
    
    Returns:
        Complete client profile with contacts, engagements, and relationship notes
    """
    # Search for client by partial name match
    client_name_lower = client_name.lower()
    
    for client_id, client in CLIENTS.items():
        if client_name_lower in client["name"].lower() or client_name_lower in client_id:
            return {
                "status": "found",
                "client": client
            }
    
    # If not found, return available clients
    available = [c["name"] for c in CLIENTS.values()]
    return {
        "status": "not_found",
        "message": f"Client '{client_name}' not found",
        "available_clients": available
    }


@mcp.tool()
def search_clients(
    industry: str = None,
    tier: str = None,
    min_contract_value: int = None
) -> dict:
    """
    Search for clients by various criteria.
    
    Args:
        industry: Filter by industry (e.g., "Manufacturing", "Financial Services", "Healthcare", "Technology")
        tier: Filter by client tier ("Platinum", "Gold", "Silver")
        min_contract_value: Minimum annual contract value
    
    Returns:
        List of matching clients with summary information
    """
    results = []
    
    for client_id, client in CLIENTS.items():
        match = True
        
        if industry and industry.lower() not in client["industry"].lower():
            match = False
        if tier and tier.lower() != client["tier"].lower():
            match = False
        if min_contract_value and client["annual_contract_value"] < min_contract_value:
            match = False
            
        if match:
            results.append({
                "id": client_id,
                "name": client["name"],
                "industry": client["industry"],
                "tier": client["tier"],
                "annual_contract_value": client["annual_contract_value"],
                "primary_contact": next((c["name"] for c in client["contacts"] if c["primary"]), None),
                "active_engagements": len([e for e in client["engagements"] if e["status"] == "active"])
            })
    
    return {
        "count": len(results),
        "clients": results
    }


@mcp.tool()
def get_client_contacts(client_name: str) -> dict:
    """
    Get contact information for a specific client.
    
    Args:
        client_name: Full or partial name of the client
    
    Returns:
        List of contacts with their details
    """
    client_name_lower = client_name.lower()
    
    for client_id, client in CLIENTS.items():
        if client_name_lower in client["name"].lower() or client_name_lower in client_id:
            return {
                "client_name": client["name"],
                "contacts": client["contacts"]
            }
    
    return {"status": "not_found", "message": f"Client '{client_name}' not found"}


# =============================================================================
# TIMESHEET/BILLING TOOLS
# =============================================================================

@mcp.tool()
def get_billable_hours(
    client_name: str = None,
    project_code: str = None,
    start_date: str = None,
    end_date: str = None,
    consultant: str = None
) -> dict:
    """
    Query billable hours with various filters.
    
    Args:
        client_name: Filter by client name (partial match)
        project_code: Filter by specific project code (e.g., "ACME-2025-001")
        start_date: Start of date range (YYYY-MM-DD format)
        end_date: End of date range (YYYY-MM-DD format)
        consultant: Filter by consultant name
    
    Returns:
        Summary of hours and detailed entries
    """
    filtered_entries = []
    
    for entry in TIMESHEET_ENTRIES:
        include = True
        project = PROJECTS.get(entry["project"], {})
        
        # Client filter
        if client_name:
            client_id = project.get("client_id", "")
            client = CLIENTS.get(client_id, {})
            if client_name.lower() not in client.get("name", "").lower():
                include = False
        
        # Project code filter
        if project_code and project_code.upper() != entry["project"]:
            include = False
        
        # Date range filter
        if start_date and entry["date"] < start_date:
            include = False
        if end_date and entry["date"] > end_date:
            include = False
        
        # Consultant filter
        if consultant and consultant.lower() not in entry["consultant"].lower():
            include = False
        
        if include:
            # Enrich entry with project/client info
            client = CLIENTS.get(project.get("client_id", ""), {})
            filtered_entries.append({
                **entry,
                "project_name": project.get("name", "Unknown"),
                "client_name": client.get("name", "Unknown"),
                "hourly_rate": project.get("hourly_rate", 0),
                "billable_amount": entry["hours"] * project.get("hourly_rate", 0)
            })
    
    # Calculate summary
    total_hours = sum(e["hours"] for e in filtered_entries)
    total_billable = sum(e["billable_amount"] for e in filtered_entries)
    
    # Group by project
    by_project = {}
    for entry in filtered_entries:
        proj = entry["project"]
        if proj not in by_project:
            by_project[proj] = {
                "project_code": proj,
                "project_name": entry["project_name"],
                "client_name": entry["client_name"],
                "hours": 0,
                "billable_amount": 0
            }
        by_project[proj]["hours"] += entry["hours"]
        by_project[proj]["billable_amount"] += entry["billable_amount"]
    
    return {
        "summary": {
            "total_hours": total_hours,
            "total_billable_amount": total_billable,
            "entry_count": len(filtered_entries)
        },
        "by_project": list(by_project.values()),
        "entries": filtered_entries
    }


@mcp.tool()
def get_project_status(project_code: str = None, client_name: str = None) -> dict:
    """
    Get project status including budget utilization.
    
    Args:
        project_code: Specific project code (e.g., "NEXUS-2025-002")
        client_name: Get all projects for a client (partial match)
    
    Returns:
        Project details with budget vs actual hours
    """
    results = []
    
    for code, project in PROJECTS.items():
        include = False
        
        if project_code and project_code.upper() == code:
            include = True
        elif client_name:
            client = CLIENTS.get(project["client_id"], {})
            if client_name.lower() in client.get("name", "").lower():
                include = True
        elif not project_code and not client_name:
            include = True
        
        if include:
            # Calculate actual hours
            actual_hours = sum(
                e["hours"] for e in TIMESHEET_ENTRIES 
                if e["project"] == code
            )
            
            client = CLIENTS.get(project["client_id"], {})
            
            results.append({
                "project_code": code,
                "project_name": project["name"],
                "client_name": client.get("name", "Unknown"),
                "budget_hours": project["budget_hours"],
                "actual_hours": actual_hours,
                "remaining_hours": project["budget_hours"] - actual_hours,
                "utilization_percent": round((actual_hours / project["budget_hours"]) * 100, 1),
                "hourly_rate": project["hourly_rate"],
                "budget_value": project["budget_hours"] * project["hourly_rate"],
                "actual_value": actual_hours * project["hourly_rate"]
            })
    
    return {
        "count": len(results),
        "projects": results
    }


@mcp.tool()
def get_consultant_utilization(consultant_name: str = None, period: str = "month") -> dict:
    """
    Get utilization metrics for consultants.
    
    Args:
        consultant_name: Specific consultant (partial match) or None for all
        period: "week", "month", or "quarter"
    
    Returns:
        Utilization metrics by consultant
    """
    # Define period boundaries
    today = datetime(2025, 1, 23)
    if period == "week":
        start_date = "2025-01-17"
        target_hours = 40
    elif period == "month":
        start_date = "2025-01-01"
        target_hours = 160
    else:  # quarter
        start_date = "2024-10-01"
        target_hours = 480
    
    # Calculate hours by consultant
    consultant_hours = {}
    
    for entry in TIMESHEET_ENTRIES:
        if entry["date"] >= start_date:
            name = entry["consultant"]
            if consultant_name and consultant_name.lower() not in name.lower():
                continue
            
            if name not in consultant_hours:
                consultant_hours[name] = {"billable_hours": 0, "entries": []}
            
            consultant_hours[name]["billable_hours"] += entry["hours"]
            consultant_hours[name]["entries"].append({
                "date": entry["date"],
                "project": entry["project"],
                "hours": entry["hours"]
            })
    
    results = []
    for name, data in consultant_hours.items():
        results.append({
            "consultant": name,
            "period": period,
            "billable_hours": data["billable_hours"],
            "target_hours": target_hours,
            "utilization_percent": round((data["billable_hours"] / target_hours) * 100, 1),
            "entry_count": len(data["entries"])
        })
    
    # Sort by utilization
    results.sort(key=lambda x: x["utilization_percent"], reverse=True)
    
    return {
        "period": period,
        "start_date": start_date,
        "consultants": results
    }


# =============================================================================
# COMBINED INTELLIGENCE TOOLS
# =============================================================================

@mcp.tool()
def prepare_client_meeting(client_name: str) -> dict:
    """
    Prepare a comprehensive briefing for an upcoming client meeting.
    Combines information from ALL THREE systems: Knowledge Base, Billing, and Document Management.
    
    Args:
        client_name: Name of the client
    
    Returns:
        Comprehensive meeting prep including client info, active projects, recent documents, billing, and key contacts
    """
    # Get client info from KNOWLEDGE BASE
    client_info = get_client_info(client_name)
    if client_info.get("status") == "not_found":
        return client_info
    
    client = client_info["client"]
    
    # Get billing summary from TIMESHEET SYSTEM
    billing = get_billable_hours(client_name=client_name, start_date="2024-10-01")
    
    # Get project status from TIMESHEET SYSTEM
    projects = get_project_status(client_name=client_name)
    
    # Get recent documents from DOCUMENT MANAGEMENT (iManage-style)
    recent_docs = get_recent_documents(days=30, client_name=client_name, max_results=10)
    
    # Get workspaces/matters from DOCUMENT MANAGEMENT
    workspaces = get_workspace_documents(client_name=client_name, include_summary=True)
    
    # Find any documents currently checked out for this client
    checked_out = []
    for doc in DOCUMENTS:
        if doc["checked_out"]:
            workspace = WORKSPACES.get(doc["workspace_id"], {})
            doc_client = CLIENTS.get(workspace.get("client_id", ""), {})
            if client_name.lower() in doc_client.get("name", "").lower():
                checked_out.append({
                    "name": doc["name"],
                    "checked_out_by": doc["checked_out_by"],
                    "workspace": workspace.get("name", "Unknown")
                })
    
    # Build comprehensive briefing
    return {
        "briefing_generated": "2025-01-24",
        
        "client_overview": {
            "name": client["name"],
            "industry": client["industry"],
            "tier": client["tier"],
            "relationship_since": client["since"],
            "annual_contract_value": f"${client['annual_contract_value']:,}",
            "headquarters": client["headquarters"],
            "key_notes": client["notes"]
        },
        
        "key_contacts": [c for c in client["contacts"] if c["primary"]] + [c for c in client["contacts"] if not c["primary"]][:2],
        
        "active_engagements": [e for e in client["engagements"] if e["status"] == "active"],
        
        "recent_billing_summary": {
            "period": "Last 90 days (since Oct 2024)",
            "total_hours": billing["summary"]["total_hours"],
            "total_billed": f"${billing['summary']['total_billable_amount']:,}"
        },
        
        "project_health": projects["projects"],
        
        "document_summary": {
            "active_workspaces": len([ws for ws in workspaces.get("workspaces", {}).values() if ws.get("status") == "active"]),
            "recent_documents": [
                {
                    "name": doc["name"],
                    "modified": doc["modified"],
                    "status": doc["status"],
                    "summary": doc.get("summary", "")[:100] + "..." if len(doc.get("summary", "")) > 100 else doc.get("summary", "")
                }
                for doc in recent_docs.get("documents", [])[:5]
            ],
            "documents_checked_out": checked_out
        },
        
        "talking_points": [
            f"Relationship began in {client['since'][:4]} - {2025 - int(client['since'][:4])} year partnership",
            f"Currently {len([e for e in client['engagements'] if e['status'] == 'active'])} active engagement(s)",
            f"Recent activity: {billing['summary']['total_hours']} hours logged in last 90 days",
            f"{len(recent_docs.get('documents', []))} documents modified in the last 30 days",
            f"Key work products ready for discussion: {', '.join([d['name'] for d in recent_docs.get('documents', [])[:3]])}" if recent_docs.get('documents') else "No recent documents"
        ],
        
        "data_sources_used": [
            "Knowledge Base (CRM) - Client profile, contacts, relationship history",
            "Timesheet/Billing (ERP) - Hours, projects, budget status", 
            "Document Management (iManage) - Workspaces, documents, version history"
        ]
    }


# =============================================================================
# RUN SERVER
# =============================================================================

if __name__ == "__main__":
    mcp.run()

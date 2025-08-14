"""
Basic MCP Server Usage Example
Demonstrates how to use the MCP server with different integrations.
"""

import asyncio
import json
from src.mcp_server import MCPIntegrationServer

async def basic_mcp_demo():
    """Demonstrate basic MCP server functionality."""
    print("🚀 Starting MCP Server Demo")
    
    # Initialize the MCP server
    server = MCPIntegrationServer()
    
    # Example 1: GitHub Integration
    print("\n📁 GitHub Integration Example:")
    try:
        github_result = await server._handle_github_tool(
            "github_search_repos",
            {"query": "python", "language": "python"}
        )
        print(f"GitHub search result: {github_result}")
    except Exception as e:
        print(f"GitHub integration error: {e}")
    
    # Example 2: File System Integration
    print("\n💾 File System Integration Example:")
    try:
        # Write a test file
        write_result = await server._handle_filesystem_tool(
            "filesystem_write_file",
            {
                "path": "/tmp/mcp_test.txt",
                "content": "Hello from MCP Server!"
            }
        )
        print(f"File write result: {write_result}")
        
        # Read the file back
        read_result = await server._handle_filesystem_tool(
            "filesystem_read_file",
            {"path": "/tmp/mcp_test.txt"}
        )
        print(f"File read result: {read_result}")
    except Exception as e:
        print(f"File system integration error: {e}")
    
    # Example 3: Database Integration
    print("\n🗄️ Database Integration Example:")
    try:
        db_result = await server._handle_database_tool(
            "database_get_schema",
            {"table": "users"}
        )
        print(f"Database schema result: {db_result}")
    except Exception as e:
        print(f"Database integration error: {e}")
    
    print("\n✅ MCP Server Demo Complete!")

if __name__ == "__main__":
    asyncio.run(basic_mcp_demo())

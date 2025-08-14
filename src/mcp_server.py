"""
MCP Server - Model Context Protocol Integration Hub
A comprehensive MCP server that integrates with 10 popular systems.
"""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional
from mcp.server import Server
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    CallToolResult,
    ListResourcesResult,
    ListToolsResult,
    ReadResourceResult,
)
import mcp.server.stdio
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MCPIntegrationServer:
    """Main MCP server class that handles all system integrations."""
    
    def __init__(self):
        self.server = Server("simple-mcp-integration-hub")
        self.integrations = {}
        self.setup_handlers()
    
    def setup_handlers(self):
        """Set up MCP protocol handlers."""
        
        @self.server.list_resources()
        async def handle_list_resources() -> ListResourcesResult:
            """List all available resources from integrated systems."""
            resources = []
            
            # GitHub Integration Resources
            resources.extend([
                Resource(
                    uri="github://repositories",
                    name="GitHub Repositories",
                    description="Access to GitHub repositories and their contents",
                    mimeType="application/json"
                ),
                Resource(
                    uri="github://issues",
                    name="GitHub Issues",
                    description="GitHub issues and pull requests",
                    mimeType="application/json"
                )
            ])
            
            # Database Integration Resources
            resources.extend([
                Resource(
                    uri="database://tables",
                    name="Database Tables",
                    description="Access to database tables and schemas",
                    mimeType="application/json"
                ),
                Resource(
                    uri="database://queries",
                    name="Database Queries",
                    description="Execute and manage database queries",
                    mimeType="application/json"
                )
            ])
            
            # File System Resources
            resources.extend([
                Resource(
                    uri="filesystem://files",
                    name="File System",
                    description="Access to local file system",
                    mimeType="application/json"
                )
            ])
            
            # API Integration Resources
            resources.extend([
                Resource(
                    uri="api://rest",
                    name="REST APIs",
                    description="Integration with REST API endpoints",
                    mimeType="application/json"
                ),
                Resource(
                    uri="api://graphql",
                    name="GraphQL APIs",
                    description="Integration with GraphQL endpoints",
                    mimeType="application/json"
                )
            ])
            
            # Cloud Storage Resources
            resources.extend([
                Resource(
                    uri="storage://aws-s3",
                    name="AWS S3 Storage",
                    description="Access to AWS S3 buckets and objects",
                    mimeType="application/json"
                )
            ])
            
            # Email Integration Resources
            resources.extend([
                Resource(
                    uri="email://messages",
                    name="Email Messages",
                    description="Access to email messages and management",
                    mimeType="application/json"
                )
            ])
            
            # Slack Integration Resources
            resources.extend([
                Resource(
                    uri="slack://channels",
                    name="Slack Channels",
                    description="Access to Slack channels and messages",
                    mimeType="application/json"
                )
            ])
            
            return ListResourcesResult(resources=resources)
        
        @self.server.read_resource()
        async def handle_read_resource(uri: str) -> ReadResourceResult:
            """Read content from integrated systems."""
            try:
                if uri.startswith("github://"):
                    return await self._handle_github_resource(uri)
                elif uri.startswith("database://"):
                    return await self._handle_database_resource(uri)
                elif uri.startswith("filesystem://"):
                    return await self._handle_filesystem_resource(uri)
                elif uri.startswith("api://"):
                    return await self._handle_api_resource(uri)
                elif uri.startswith("storage://"):
                    return await self._handle_storage_resource(uri)
                elif uri.startswith("email://"):
                    return await self._handle_email_resource(uri)
                elif uri.startswith("slack://"):
                    return await self._handle_slack_resource(uri)
                else:
                    raise ValueError(f"Unsupported resource URI: {uri}")
                    
            except Exception as e:
                logger.error(f"Error reading resource {uri}: {e}")
                return ReadResourceResult(
                    contents=[TextContent(type="text", text=f"Error: {str(e)}")]
                )
        
        @self.server.list_tools()
        async def handle_list_tools() -> ListToolsResult:
            """List all available tools from integrated systems."""
            tools = [
                # GitHub Tools
                Tool(
                    name="github_create_issue",
                    description="Create a new GitHub issue",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "repo": {"type": "string", "description": "Repository name (owner/repo)"},
                            "title": {"type": "string", "description": "Issue title"},
                            "body": {"type": "string", "description": "Issue description"}
                        },
                        "required": ["repo", "title"]
                    }
                ),
                Tool(
                    name="github_search_repos",
                    description="Search GitHub repositories",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "Search query"},
                            "language": {"type": "string", "description": "Programming language filter"}
                        },
                        "required": ["query"]
                    }
                ),
                
                # Database Tools
                Tool(
                    name="database_execute_query",
                    description="Execute a database query",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "SQL query to execute"},
                            "database": {"type": "string", "description": "Database name"}
                        },
                        "required": ["query"]
                    }
                ),
                Tool(
                    name="database_get_schema",
                    description="Get database schema information",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "table": {"type": "string", "description": "Table name (optional)"}
                        }
                    }
                ),
                
                # File System Tools
                Tool(
                    name="filesystem_read_file",
                    description="Read content from a file",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "path": {"type": "string", "description": "File path to read"}
                        },
                        "required": ["path"]
                    }
                ),
                Tool(
                    name="filesystem_write_file",
                    description="Write content to a file",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "path": {"type": "string", "description": "File path to write"},
                            "content": {"type": "string", "description": "Content to write"}
                        },
                        "required": ["path", "content"]
                    }
                ),
                
                # API Tools
                Tool(
                    name="api_rest_request",
                    description="Make a REST API request",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "url": {"type": "string", "description": "API endpoint URL"},
                            "method": {"type": "string", "description": "HTTP method", "enum": ["GET", "POST", "PUT", "DELETE"]},
                            "headers": {"type": "object", "description": "Request headers"},
                            "data": {"type": "object", "description": "Request body data"}
                        },
                        "required": ["url", "method"]
                    }
                ),
                
                # AWS S3 Tools
                Tool(
                    name="s3_upload_file",
                    description="Upload a file to AWS S3",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bucket": {"type": "string", "description": "S3 bucket name"},
                            "key": {"type": "string", "description": "S3 object key"},
                            "file_path": {"type": "string", "description": "Local file path"}
                        },
                        "required": ["bucket", "key", "file_path"]
                    }
                ),
                Tool(
                    name="s3_download_file",
                    description="Download a file from AWS S3",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bucket": {"type": "string", "description": "S3 bucket name"},
                            "key": {"type": "string", "description": "S3 object key"},
                            "local_path": {"type": "string", "description": "Local download path"}
                        },
                        "required": ["bucket", "key", "local_path"]
                    }
                ),
                
                # Email Tools
                Tool(
                    name="email_send",
                    description="Send an email",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "to": {"type": "string", "description": "Recipient email address"},
                            "subject": {"type": "string", "description": "Email subject"},
                            "body": {"type": "string", "description": "Email body"}
                        },
                        "required": ["to", "subject", "body"]
                    }
                ),
                
                # Slack Tools
                Tool(
                    name="slack_send_message",
                    description="Send a message to Slack",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "channel": {"type": "string", "description": "Slack channel"},
                            "message": {"type": "string", "description": "Message to send"}
                        },
                        "required": ["channel", "message"]
                    }
                ),
                
                # Redis Tools
                Tool(
                    name="redis_get",
                    description="Get value from Redis",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "key": {"type": "string", "description": "Redis key"}
                        },
                        "required": ["key"]
                    }
                ),
                Tool(
                    name="redis_set",
                    description="Set value in Redis",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "key": {"type": "string", "description": "Redis key"},
                            "value": {"type": "string", "description": "Value to set"},
                            "ttl": {"type": "integer", "description": "Time to live in seconds"}
                        },
                        "required": ["key", "value"]
                    }
                )
            ]
            
            return ListToolsResult(tools=tools)
        
        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
            """Handle tool calls for all integrated systems."""
            try:
                if name.startswith("github_"):
                    return await self._handle_github_tool(name, arguments)
                elif name.startswith("database_"):
                    return await self._handle_database_tool(name, arguments)
                elif name.startswith("filesystem_"):
                    return await self._handle_filesystem_tool(name, arguments)
                elif name.startswith("api_"):
                    return await self._handle_api_tool(name, arguments)
                elif name.startswith("s3_"):
                    return await self._handle_s3_tool(name, arguments)
                elif name.startswith("email_"):
                    return await self._handle_email_tool(name, arguments)
                elif name.startswith("slack_"):
                    return await self._handle_slack_tool(name, arguments)
                elif name.startswith("redis_"):
                    return await self._handle_redis_tool(name, arguments)
                else:
                    raise ValueError(f"Unknown tool: {name}")
                    
            except Exception as e:
                logger.error(f"Error calling tool {name}: {e}")
                return CallToolResult(
                    content=[TextContent(type="text", text=f"Error: {str(e)}")]
                )
    
    # Resource handlers (simplified implementations)
    async def _handle_github_resource(self, uri: str) -> ReadResourceResult:
        """Handle GitHub resource requests."""
        # Import GitHub integration
        from integrations.github_integration import GitHubIntegration
        github = GitHubIntegration()
        
        if "repositories" in uri:
            data = await github.list_repositories()
        elif "issues" in uri:
            data = await github.list_issues()
        else:
            data = {"error": "Unknown GitHub resource"}
        
        return ReadResourceResult(
            contents=[TextContent(type="text", text=json.dumps(data, indent=2))]
        )
    
    async def _handle_database_resource(self, uri: str) -> ReadResourceResult:
        """Handle database resource requests."""
        from integrations.database_integration import DatabaseIntegration
        db = DatabaseIntegration()
        
        if "tables" in uri:
            data = await db.list_tables()
        elif "queries" in uri:
            data = await db.get_recent_queries()
        else:
            data = {"error": "Unknown database resource"}
        
        return ReadResourceResult(
            contents=[TextContent(type="text", text=json.dumps(data, indent=2))]
        )
    
    async def _handle_filesystem_resource(self, uri: str) -> ReadResourceResult:
        """Handle filesystem resource requests."""
        from integrations.filesystem_integration import FilesystemIntegration
        fs = FilesystemIntegration()
        
        data = await fs.list_files()
        return ReadResourceResult(
            contents=[TextContent(type="text", text=json.dumps(data, indent=2))]
        )
    
    async def _handle_api_resource(self, uri: str) -> ReadResourceResult:
        """Handle API resource requests."""
        from integrations.api_integration import APIIntegration
        api = APIIntegration()
        
        data = await api.get_endpoints()
        return ReadResourceResult(
            contents=[TextContent(type="text", text=json.dumps(data, indent=2))]
        )
    
    async def _handle_storage_resource(self, uri: str) -> ReadResourceResult:
        """Handle cloud storage resource requests."""
        from integrations.storage_integration import StorageIntegration
        storage = StorageIntegration()
        
        data = await storage.list_buckets()
        return ReadResourceResult(
            contents=[TextContent(type="text", text=json.dumps(data, indent=2))]
        )
    
    async def _handle_email_resource(self, uri: str) -> ReadResourceResult:
        """Handle email resource requests."""
        from integrations.email_integration import EmailIntegration
        email = EmailIntegration()
        
        data = await email.list_messages()
        return ReadResourceResult(
            contents=[TextContent(type="text", text=json.dumps(data, indent=2))]
        )
    
    async def _handle_slack_resource(self, uri: str) -> ReadResourceResult:
        """Handle Slack resource requests."""
        from integrations.slack_integration import SlackIntegration
        slack = SlackIntegration()
        
        data = await slack.list_channels()
        return ReadResourceResult(
            contents=[TextContent(type="text", text=json.dumps(data, indent=2))]
        )
    
    # Tool handlers (simplified implementations)
    async def _handle_github_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle GitHub tool calls."""
        from integrations.github_integration import GitHubIntegration
        github = GitHubIntegration()
        
        if name == "github_create_issue":
            result = await github.create_issue(arguments["repo"], arguments["title"], arguments.get("body", ""))
        elif name == "github_search_repos":
            result = await github.search_repositories(arguments["query"], arguments.get("language"))
        else:
            result = {"error": f"Unknown GitHub tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    async def _handle_database_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle database tool calls."""
        from integrations.database_integration import DatabaseIntegration
        db = DatabaseIntegration()
        
        if name == "database_execute_query":
            result = await db.execute_query(arguments["query"])
        elif name == "database_get_schema":
            result = await db.get_schema(arguments.get("table"))
        else:
            result = {"error": f"Unknown database tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    async def _handle_filesystem_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle filesystem tool calls."""
        from integrations.filesystem_integration import FilesystemIntegration
        fs = FilesystemIntegration()
        
        if name == "filesystem_read_file":
            result = await fs.read_file(arguments["path"])
        elif name == "filesystem_write_file":
            result = await fs.write_file(arguments["path"], arguments["content"])
        else:
            result = {"error": f"Unknown filesystem tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    async def _handle_api_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle API tool calls."""
        from integrations.api_integration import APIIntegration
        api = APIIntegration()
        
        if name == "api_rest_request":
            result = await api.make_request(
                arguments["url"], 
                arguments["method"], 
                arguments.get("headers"), 
                arguments.get("data")
            )
        else:
            result = {"error": f"Unknown API tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    async def _handle_s3_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle AWS S3 tool calls."""
        from integrations.storage_integration import StorageIntegration
        storage = StorageIntegration()
        
        if name == "s3_upload_file":
            result = await storage.upload_file(arguments["bucket"], arguments["key"], arguments["file_path"])
        elif name == "s3_download_file":
            result = await storage.download_file(arguments["bucket"], arguments["key"], arguments["local_path"])
        else:
            result = {"error": f"Unknown S3 tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    async def _handle_email_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle email tool calls."""
        from integrations.email_integration import EmailIntegration
        email = EmailIntegration()
        
        if name == "email_send":
            result = await email.send_email(arguments["to"], arguments["subject"], arguments["body"])
        else:
            result = {"error": f"Unknown email tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    async def _handle_slack_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle Slack tool calls."""
        from integrations.slack_integration import SlackIntegration
        slack = SlackIntegration()
        
        if name == "slack_send_message":
            result = await slack.send_message(arguments["channel"], arguments["message"])
        else:
            result = {"error": f"Unknown Slack tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )
    
    async def _handle_redis_tool(self, name: str, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle Redis tool calls."""
        from integrations.redis_integration import RedisIntegration
        redis = RedisIntegration()
        
        if name == "redis_get":
            result = await redis.get(arguments["key"])
        elif name == "redis_set":
            result = await redis.set(arguments["key"], arguments["value"], arguments.get("ttl"))
        else:
            result = {"error": f"Unknown Redis tool: {name}"}
        
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(result, indent=2))]
        )

async def main():
    """Main entry point for the MCP server."""
    mcp_server = MCPIntegrationServer()
    
    # Run the server using stdio transport
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await mcp_server.server.run(
            read_stream,
            write_stream,
            mcp_server.server.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main()) 
"""Filesystem Integration for MCP Server"""
import aiofiles
import os

class FilesystemIntegration:
    async def list_files(self, path="."):
        return {"files": os.listdir(path)}
    
    async def read_file(self, path):
        try:
            async with aiofiles.open(path, 'r') as f:
                content = await f.read()
            return {"content": content, "path": path}
        except Exception as e:
            return {"error": str(e)}
    
    async def write_file(self, path, content):
        try:
            async with aiofiles.open(path, 'w') as f:
                await f.write(content)
            return {"status": "written", "path": path}
        except Exception as e:
            return {"error": str(e)}

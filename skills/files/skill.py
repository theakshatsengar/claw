"""File operations skill"""

import os
from pathlib import Path


def read_file(filepath: str):
    """Read file contents"""
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"


def write_file(filepath: str, content: str):
    """Write content to file"""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            f.write(content)
        return f"File written: {filepath}"
    except Exception as e:
        return f"Error writing file: {str(e)}"


def list_directory(path: str = "."):
    """List files in directory"""
    try:
        items = []
        for item in Path(path).iterdir():
            items.append({
                "name": item.name,
                "type": "dir" if item.is_dir() else "file",
                "size": item.stat().st_size if item.is_file() else 0
            })
        return items
    except Exception as e:
        return f"Error listing directory: {str(e)}"


def create_directory(path: str):
    """Create directory"""
    try:
        os.makedirs(path, exist_ok=True)
        return f"Directory created: {path}"
    except Exception as e:
        return f"Error creating directory: {str(e)}"


def register(registry):
    """Register file tools"""
    registry.register(
        name="read_file",
        description="Read contents of a file",
        execute=read_file,
        parameters={"filepath": "str"}
    )
    
    registry.register(
        name="write_file",
        description="Write content to a file",
        execute=write_file,
        parameters={"filepath": "str", "content": "str"}
    )
    
    registry.register(
        name="list_directory",
        description="List files and folders in a directory",
        execute=list_directory,
        parameters={"path": "str"}
    )
    
    registry.register(
        name="create_directory",
        description="Create a new directory",
        execute=create_directory,
        parameters={"path": "str"}
    )

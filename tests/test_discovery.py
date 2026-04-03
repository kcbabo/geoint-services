"""Tests for tool discovery and loading mechanism."""

import sys
import tempfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from core.server import DynamicMCPServer


class TestToolDiscovery:
    def test_discover_tools_in_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            tools_dir = Path(temp_dir) / "tools"
            tools_dir.mkdir()
            tool_file = tools_dir / "test_tool.py"
            tool_content = '''
from core.server import mcp

@mcp.tool()
def test_tool(message: str) -> str:
    return f"Test: {message}"
'''
            tool_file.write_text(tool_content)
            server = DynamicMCPServer(name="Test", tools_dir=str(tools_dir))
            try:
                server.load_tools()
            except SystemExit:
                pytest.fail("Tool loading failed")

    def test_invalid_tool_fails_fast(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            tools_dir = Path(temp_dir) / "tools"
            tools_dir.mkdir()
            tool_file = tools_dir / "invalid_tool.py"
            tool_file.write_text('syntax error')
            server = DynamicMCPServer(name="Test", tools_dir=str(tools_dir))
            with pytest.raises(SystemExit):
                server.load_tools()

    def test_empty_tools_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            tools_dir = Path(temp_dir) / "tools"
            tools_dir.mkdir()
            server = DynamicMCPServer(name="Test", tools_dir=str(tools_dir))
            server.load_tools()
            assert len(server.loaded_tools) == 0

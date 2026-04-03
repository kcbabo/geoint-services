"""Tests for geoint-services MCP server tools."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from core.server import DynamicMCPServer


class TestToolLoading:
    def test_server_initialization(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        assert server is not None

    def test_tool_discovery(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        try:
            server.load_tools()
        except SystemExit:
            pytest.fail("Tool loading failed - server exited")

    def test_loaded_tools_count(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        server.load_tools()
        assert len(server.loaded_tools) == 7
        assert "geospatial_imagery" in server.loaded_tools

    def test_tool_functions_callable(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        server.load_tools()
        tools = server.get_tools_sync()
        for tool_name, tool in tools.items():
            assert hasattr(tool, 'fn'), f"Tool {tool_name} has no fn attribute"
            assert callable(tool.fn), f"Tool {tool_name} is not callable"


class TestGeospatialImageryTool:
    def test_tool_exists(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        server.load_tools()
        assert "geospatial_imagery" in server.loaded_tools

    def test_tool_function(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        server.load_tools()
        tools = server.get_tools_sync()
        assert "geospatial_imagery" in tools
        result = tools["geospatial_imagery"].fn(grid_reference="7-Alpha-NW")
        assert isinstance(result, dict)
        assert "passes" in result
        assert "detections" in result
        assert "total_passes" in result

"""Tests for geoint-services MCP server core functionality."""

import sys
from pathlib import Path
from unittest.mock import mock_open, patch

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from core.server import DynamicMCPServer
from core.utils import get_tool_config, load_config


class TestDynamicMCPServer:
    def test_server_initialization(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        assert server.name == "Test Server"
        assert server.tools_dir == Path("src/tools")

    def test_server_with_nonexistent_tools_dir(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="nonexistent")
        server.load_tools()
        assert len(server.loaded_tools) == 0

    def test_load_config(self) -> None:
        config_data = """
        server:
          name: "Test Server"
        """
        with patch("builtins.open", mock_open(read_data=config_data)):
            config = load_config("test.yaml")
            assert config["server"]["name"] == "Test Server"

    def test_get_tool_config(self) -> None:
        with patch("core.utils.load_config") as mock_load:
            mock_load.return_value = {
                "tools": {
                    "geospatial_imagery": {"default_type": "OPTICAL"},
                }
            }
            tool_config = get_tool_config("geospatial_imagery")
            assert tool_config["default_type"] == "OPTICAL"
            empty_config = get_tool_config("nonexistent")
            assert empty_config == {}

    def test_run_method_default_mode(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        with patch.object(server.mcp, 'run') as mock_run:
            server.run()
            mock_run.assert_called_once()

    def test_run_method_http_mode(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        with patch.object(server.mcp, 'run') as mock_run:
            server.run(transport_mode="http", host="0.0.0.0", port=8080)
            mock_run.assert_called_once_with(transport="http", host="0.0.0.0", port=8080, path="/mcp",
                         stateless_http=False)


class TestToolLoading:
    def test_tool_function_detection(self) -> None:
        server = DynamicMCPServer(name="Test Server", tools_dir="src/tools")
        server.load_tools()
        assert len(server.loaded_tools) > 0
        assert "geospatial_imagery" in server.loaded_tools

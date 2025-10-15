# Terminal MCP Server

A simple MCP (Model Context Protocol) server that provides a terminal tool for executing shell commands.

## Features

- **Terminal Tool**: Execute terminal commands and get output
- **Timeout Support**: Configurable timeout for long-running commands
- **Error Handling**: Proper error handling and logging
- **Async Support**: Built with asyncio for better performance

## Installation

The server requires Python 3.10+ and the MCP Python SDK.

```bash
# Install dependencies
pip install mcp[cli]>=1.9.4
```

## Usage

### Running the Server

```bash
cd mcp-servers/shell-server
python server.py
```

### Configuration

Add this to your MCP client configuration:

```json
{
  "mcpServers": {
    "terminal-server": {
      "command": "python",
      "args": ["server.py"],
      "cwd": "/path/to/shell-server"
    }
  }
}
```

### Available Tools

#### Terminal Tool

- **Name**: `terminal`
- **Description**: Execute terminal commands and return the output
- **Parameters**:
  - `command` (required): The terminal command to execute
  - `timeout` (optional): Timeout in seconds (default: 30)

#### Example Usage

```python
# Execute a simple command
result = await client.call_tool("terminal", {
    "command": "ls -la"
})

# Execute with custom timeout
result = await client.call_tool("terminal", {
    "command": "sleep 10",
    "timeout": 5
})
```

## Security Note

⚠️ **Warning**: This server can execute arbitrary shell commands. Only use it in trusted environments and with appropriate access controls.

## Output Format

The server returns structured output including:
- Command executed
- Exit code
- Standard output (stdout)
- Standard error (stderr)
- Any error messages

## Error Handling

- Invalid commands are caught and reported
- Timeout errors are handled gracefully
- Process cleanup is performed on errors
- All errors are logged for debugging

## Development

The server is built using the official MCP Python SDK and follows MCP protocol standards. It implements:

- Tool listing (`list_tools`)
- Tool execution (`call_tool`)
- Proper error handling and logging
- Async/await patterns for better performance


## Building the docker app

`docker build -t shellserver-app .`

## Running the docker app

`docker run -it --rm shellserver-app`

## GO inside the docker container
`docker exec -it <container-id> sh`

# Test MCP Server

A MCP Server using HTTP transport that requires four custom headers for authentication.

## Installation

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python server.py
```

The server will start at `http://localhost:8181/mcp`.

## Required Headers

All requests must include the following four headers:

| Header | Value |
|--------|-------|
| `X-API-Key` | `your-api-key-here` |
| `X-Client-ID` | `client-123` |
| `X-Request-Source` | `mcp-client` |
| `X-Custom-Token` | `custom-token-value` |

## API Endpoints

- `POST /mcp` - MCP request handling endpoint
- `GET /health` - Health check
- `GET /info` - Server information

## Example Request

```bash
curl -X POST http://localhost:8181/mcp \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key-here" \
  -H "X-Client-ID: client-123" \
  -H "X-Request-Source: mcp-client" \
  -H "X-Custom-Token: custom-token-value" \
  -d '{"method": "tools/list", "params": {}}'
```

## Available Tools

- `hello(name)` - Say hello to a specified person
- `add_numbers(a, b)` - Add two numbers together
- `get_server_info()` - Get server information
- `echo(message)` - Echo a message

## Available Resources

- `config://headers` - Get the required headers configuration
- `info://server` - Get detailed server information

## MCP Configuration

Add the following to your `mcp.json`:

```json
{
  "mcpServers": {
    "test-mcp-server": {
      "type": "http",
      "url": "http://localhost:8181/mcp",
      "headers": {
        "X-API-Key": "your-api-key-here",
        "X-Client-ID": "client-123",
        "X-Request-Source": "mcp-client",
        "X-Custom-Token": "custom-token-value"
      }
    }
  }
}
```

## License

MIT

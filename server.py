"""
MCP Server with Streamable HTTP transport and custom headers.
"""

import json
from typing import Any
from mcp.server.fastmcp import FastMCP
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

# Define four custom headers (for documentation purposes)
REQUIRED_HEADERS = {
    "X-API-Key": "your-api-key-here",
    "X-Client-ID": "client-123",
    "X-Request-Source": "mcp-client",
    "X-Custom-Token": "custom-token-value"
}


class HeaderValidationMiddleware(BaseHTTPMiddleware):
    """Validate that all requests must contain four required headers"""
    
    async def dispatch(self, request: Request, call_next):
        # Check if all required headers are present
        missing_headers = []
        invalid_headers = []
        
        for header_name, expected_value in REQUIRED_HEADERS.items():
            actual_value = request.headers.get(header_name)
            if actual_value is None:
                missing_headers.append(header_name)
            elif actual_value != expected_value:
                invalid_headers.append(header_name)
        
        # If any headers are missing, return 401 error
        if missing_headers:
            return JSONResponse(
                status_code=401,
                content={
                    "error": "Missing required headers",
                    "missing_headers": missing_headers,
                    "message": f"The following headers are required: {', '.join(missing_headers)}"
                }
            )
        
        # If any headers have invalid values, return 403 error
        if invalid_headers:
            return JSONResponse(
                status_code=403,
                content={
                    "error": "Invalid header values",
                    "invalid_headers": invalid_headers,
                    "message": f"The following headers have invalid values: {', '.join(invalid_headers)}"
                }
            )
        
        # All headers validated, continue processing the request
        response = await call_next(request)
        return response


# Create FastMCP instance
mcp = FastMCP(name="test-mcp-server")


# Define example tools
@mcp.tool()
def hello(name: str) -> str:
    """Say hello to a specified person"""
    return f"Hello, {name}!"


@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together"""
    return a + b


@mcp.tool()
def get_server_info() -> dict[str, Any]:
    """Get server information"""
    return {
        "name": "test-mcp-server",
        "version": "1.0.0",
        "type": "http",
        "required_headers": list(REQUIRED_HEADERS.keys())
    }


@mcp.tool()
def echo(message: str) -> str:
    """Echo a message"""
    return f"Echo: {message}"


# Define example resources
@mcp.resource("config://headers")
def get_headers_config() -> str:
    """Get the required headers configuration"""
    return json.dumps(REQUIRED_HEADERS, indent=2)


@mcp.resource("info://server")
def get_server_details() -> str:
    """Get detailed server information"""
    return json.dumps({
        "name": "test-mcp-server",
        "version": "1.0.0",
        "transport": "streamable-http",
        "port": 8080,
        "required_headers": REQUIRED_HEADERS
    }, indent=2)


if __name__ == "__main__":
    import uvicorn

    print("=" * 60)
    print("MCP Server with Streamable HTTP Transport")
    print("=" * 60)
    print("\nRequired Headers (configured in mcp.json):")
    for header, value in REQUIRED_HEADERS.items():
        print(f"  {header}: {value}")
    print("=" * 60)
    print("\nStarting server on http://localhost:8181/mcp")
    print("=" * 60)

    # Get streamable-http app and add middleware
    app = mcp.streamable_http_app()
    app.add_middleware(HeaderValidationMiddleware)
    uvicorn.run(app, host="0.0.0.0", port=8181)

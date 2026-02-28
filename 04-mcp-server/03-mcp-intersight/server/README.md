# MCP Server

## Requirements

Proper Intersight credentials configuration in .env file, based on the [.env.example](./.env.example).

## Example Output

Invocation:

```bash
uv run mcp_intersight.py
```

Output (Initial Server Startup):


```
Using CPython 3.13.12 interpreter at: /opt/homebrew/opt/python@3.13/bin/python3.13
Removed virtual environment at: .venv
Creating virtual environment at: .venv
Installed 73 packages in 316ms


                              ╭──────────────────────────────────────────────────────────────────────────────╮                              
                              │                                                                              │                              
                              │                                                                              │                              
                              │                         ▄▀▀ ▄▀█ █▀▀ ▀█▀ █▀▄▀█ █▀▀ █▀█                        │                              
                              │                         █▀  █▀█ ▄▄█  █  █ ▀ █ █▄▄ █▀▀                        │                              
                              │                                                                              │                              
                              │                                                                              │                              
                              │                                FastMCP 3.0.0                                 │                              
                              │                            https://gofastmcp.com                             │                              
                              │                                                                              │                              
                              │                    🖥  Server:      Intersight, 3.0.0                         │                              
                              │                    🚀 Deploy free: https://fastmcp.cloud                     │                              
                              │                                                                              │                              
                              ╰──────────────────────────────────────────────────────────────────────────────╯                              
                              ╭──────────────────────────────────────────────────────────────────────────────╮                              
                              │                          🎉 Update available: 3.0.2                          │                              
                              │                      Run: pip install --upgrade fastmcp                      │                              
                              ╰──────────────────────────────────────────────────────────────────────────────╯                              


[02/28/26 09:29:56] INFO     Starting MCP server 'Intersight' with transport 'sse' on http://127.0.0.1:60001/sse            transport.py:273
INFO:     Started server process [218]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:60001 (Press CTRL+C to quit)
```

Output when agent uses the tools in this MCP Server:

```
INFO:     127.0.0.1:54704 - "GET /sse HTTP/1.1" 200 OK
INFO:     127.0.0.1:54706 - "POST /messages/?session_id=a69ec87f6a5449ec9164f82439013bfd HTTP/1.1" 202 Accepted
INFO:     127.0.0.1:54706 - "POST /messages/?session_id=a69ec87f6a5449ec9164f82439013bfd HTTP/1.1" 202 Accepted
INFO:     127.0.0.1:54706 - "POST /messages/?session_id=a69ec87f6a5449ec9164f82439013bfd HTTP/1.1" 202 Accepted
[02/28/26 09:30:06] DEBUG    [Intersight] Handler called: list_tools                                                   mcp_operations.py:153
INFO:     127.0.0.1:54923 - "GET /sse HTTP/1.1" 200 OK
INFO:     127.0.0.1:54925 - "POST /messages/?session_id=687c6152d3974f18abe78d7dbb1dae05 HTTP/1.1" 202 Accepted
INFO:     127.0.0.1:54925 - "POST /messages/?session_id=687c6152d3974f18abe78d7dbb1dae05 HTTP/1.1" 202 Accepted
INFO:     127.0.0.1:54925 - "POST /messages/?session_id=687c6152d3974f18abe78d7dbb1dae05 HTTP/1.1" 202 Accepted
[02/28/26 09:37:13] DEBUG    [Intersight] Handler called: list_tools                                                   mcp_operations.py:153
INFO:     127.0.0.1:55766 - "GET /sse HTTP/1.1" 200 OK
INFO:     127.0.0.1:55768 - "POST /messages/?session_id=2ce696d9340a4c90bf8764e4008946ce HTTP/1.1" 202 Accepted
INFO:     127.0.0.1:55768 - "POST /messages/?session_id=2ce696d9340a4c90bf8764e4008946ce HTTP/1.1" 202 Accepted
INFO:     127.0.0.1:55768 - "POST /messages/?session_id=2ce696d9340a4c90bf8764e4008946ce HTTP/1.1" 202 Accepted
[02/28/26 09:37:26] DEBUG    [Intersight] Handler called: call_tool get_servers with {}                                mcp_operations.py:256
INFO:     127.0.0.1:55771 - "POST /messages/?session_id=2ce696d9340a4c90bf8764e4008946ce HTTP/1.1" 202 Accepted
[02/28/26 09:37:33] DEBUG    [Intersight] Handler called: list_tools                                                   mcp_operations.py:153
```

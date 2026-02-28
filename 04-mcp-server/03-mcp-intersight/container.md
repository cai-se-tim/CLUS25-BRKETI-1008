# Cleaned up, basic weather MCP example

## Prerequisites

Update the [secrets.env](./secrets.env) to include the proper Intersight API key ID.  You'll also need to copy the actual Intersight API Secret file locally to the file name **CLUS25-BRKETI-1008.demo-m4.pem** so that the Docker run command will work.

Note: This Dockerfile is **NOT** secure and show **NOT** be used in production. It's for demo purposes only and should only be used in controlled environments.

## Commands

Building the mcp_container:

```bash
docker build -t mcp_intersight:latest .
```

Running the mcp_intersight container:

```bash
docker run --name mcp_intersight -p 60001:60001 -d \
    -v ./CLUS25-BRKETI-1008.demo-m4.pem:/app/secret.pem
    mcp_intersight:latest
```

Clean up container runs:

```bash
MCP_INTERSIGHT_CONT_ID=$(docker ps | awk '/mcp_intersight/ { print $1; }')
docker kill ${MCP_INTERSIGHT_CONT_ID}
docker rm ${MCP_INTERSIGHT_CONT_ID}
```

# Python SDK script for Intersight

To set the foundation for how to extract data out of Intersight, this directory contains Python scripting written against the Intersight Python SDK to perform a simple task: extract a list of servers that have been claimed in Intersight.

## Script execution

```bash
uv run server_details.py
```

Expected output (which depends on your claimed devices) would look something like this (serial numbers changed to protect the LDOS innocent):

```
[{'Model': 'UCSC-C240-M4L', 'Name': 'DARTAGNAN', 'Serial': 'FCH1234V123'},
 {'Model': 'UCSC-C220-M4S', 'Name': 'ATHOS', 'Serial': 'FCH1234V456'},
 {'Model': 'UCSC-C220-M4S', 'Name': 'PORTHOS', 'Serial': 'FCH1234V789'},
 {'Model': 'UCSC-C220-M4S', 'Name': 'ARAMIS', 'Serial': 'FCH1234V0AB'}]
```

## Pre-requisites

### Intersight API Keys

You must generate Intersight API credentials in order to access the API. The DevNet Learning Lab [Introduction to Cisco Intersight REST API](https://developer.cisco.com/learning/labs/cisco-intersight-rest-api-keys/introduction-to-the-cisco-intersight-rest-api/) does a FANTASTIC job of walking you through the generation of these credentials.

Once generated, use the [.env.example](./.env.example) file to create an actual .env file, with the proper credential information substituted.

### Python environment setup

In these repositories, I leverage [uv](https://docs.astral.sh/uv/) to record and manage dependencies. The virtual environment with the required dependencies will get generated automatically the first time you run the ''uv'' command.

Alternatively, you can manually build your own virtual environment using the [requirements.txt](./requirements.txt) that was generated from ''uv''.

## Directory Setup

These are notes to myself on how I set up this directory.

```bash
uv init --bare .
uv add intersight python-dotenv
```

And the ecosystem files:

```bash
uv export --format requirements.txt --output-file requirements.txt --quiet
uv export --format pylock.toml --output-file pylock.toml --quiet
uv export --format cyclonedx1.5 --output-file sbom.json --quiet
```

# North Star — MCP laboratory bootstrap, first local experiment

Date: 2026-12-24 UTC+08.

## Decision and boundary
Use official MCP SDK rather than inventing a protocol. Prove a narrowly scoped, local, synthetic operation on an existing writable cloud workspace; no real data, credentials, network listener, remote shell, privilege changes, external deployment or additional model/API charges. The prior hosted CAR tool invocation demonstrated a different, already installed native plugin route; it is not evidence that this local server is reachable by Dot's native connector.

## Actual results
Python MCP SDK 1.29.0, negotiated protocol 2025-11-25 over stdio. Two independent server process lifetimes. First: empty marker, invalid value rejected, one exact insertion, duplicate no insertion. Second: same marker read back. Local initialization + discovery + calls elapsed 881.221 ms, fresh process 633.646 ms. These are local client wall-clock observations, not model expense, latency estimates for remote tool calls, or proof of persistent cloud host/storage across restarts of the computer. Database SHA256 7436c3120a1acd30bd0958f993e3230e4ea3b55d049f8c6c91446060153f28c7. SDK emits IncompleteFieldDefinitionWarning for lifespan; test succeeds, production compatibility not established.

Failed attempts retained: v1 initially accepted SDK text content but harness incorrectly assumed structuredContent and raised TypeError before insertion. v2 explicit structured output on bare dict annotation caused InvalidSignature before initialization. v3 uses TypedDict and typed literal, and readonly SQLite connection for read. Fresh directories were used; no destructive cleanup.

## Access assessment
- Official general ChatGPT custom remote MCP creation: Business / Enterprise / Edu. Desktop local apps are only available in locally executing threads. [Official custom connections](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) [Desktop-only plugins](https://developers.openai.com/plugins/deploy/desktop-only).
- Sites-hosted plugin available on personal plans and already observed with CAR; calling a separate private host via Sites tunnels is currently limited to eligible Enterprise workspaces. [Sites plugin](https://help.openai.com/en/articles/20001547-hosting-a-plugin-with-chatgpt-sites) [Private tunnels](https://help.openai.com/en/articles/20001606-connecting-chatgpt-sites-to-private-services-with-tunnels).
- Codex desktop local MCP may be useful for other workflows; not proof of Dot cloud-native availability. [Official configuration](https://learn.chatgpt.com/docs/extend/mcp).
- Official reference filesystem server is a candidate for a locally isolated project directory, not a remotely exposed shell or operating-system security boundary. [Reference implementation](https://github.com/modelcontextprotocol/servers/blob/main/src/filesystem/README.md) [Safety caveats](https://github.com/modelcontextprotocol/servers/security).

Next decision: do not buy server capacity or expose local computer simply because a local MCP prototype works. First confirm an officially supported, authenticated direct connector can reach a narrowly scoped laboratory service from the actual Dot conversation; then validate fresh session and host restart, deny outside scope, measure deterministic operation costs. Until this path is available, direct cloud sandbox work plus existing GitHub archival and official native Codex workspace remains a useful fallback. No broad remote command execution endpoint.

## Exact successful prototype and client
Server SHA256 6a094929ff6c741d59ae9100178f26ff6880773bfa2ef2efe00829c62a1552ce; client SHA256 2640829548beacb9b12127fe0e72042a36c769374a52f424a8cfc94f084c04b4.

```python
from pathlib import Path
import sqlite3
from typing import Literal
from typing_extensions import TypedDict

class Marker(TypedDict):
    scope: str
    marker: str | None

class Stored(TypedDict):
    inserted: bool
    scope: str
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

DB=Path(__file__).resolve().parent/'pilot.sqlite3'
app=FastMCP('northstar-isolated-pilot', instructions='Synthetic marker only; no arbitrary paths, network, commands, or credentials.')

def connection():
    conn=sqlite3.connect(DB)
    conn.execute('CREATE TABLE IF NOT EXISTS marker (id TEXT PRIMARY KEY, value TEXT NOT NULL)')
    return conn

@app.tool(annotations=ToolAnnotations(readOnlyHint=True),structured_output=True)
def read_pilot_marker()->Marker:
    with sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True) as c:
        row=c.execute('SELECT value FROM marker WHERE id=?',('first',)).fetchone()
    return {'scope':'synthetic-local-only','marker':row[0] if row else None}

@app.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False),structured_output=True)
def record_pilot_marker(value: Literal['NORTHSTAR_MCP_PILOT_V1'])->Stored:
    with connection() as c:
        cur=c.execute('INSERT OR IGNORE INTO marker VALUES (?,?)',('first',value))
    return {'inserted':cur.rowcount==1,'scope':'synthetic-local-only'}

if __name__=='__main__':
    with connection(): pass
    app.run(transport='stdio')
```

```python
import asyncio,json,sys,time,hashlib
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from importlib.metadata import version

ROOT=Path(__file__).resolve().parent
SERVER=StdioServerParameters(command=sys.executable,args=[str(ROOT/'server.py')],cwd=str(ROOT))

def body(r):
    if r.structuredContent is not None: return r.structuredContent
    assert len(r.content)==1 and r.content[0].type=='text'
    return json.loads(r.content[0].text)

async def phase(write):
    start=time.monotonic()
    async with stdio_client(SERVER) as (rd,wr):
        async with ClientSession(rd,wr) as c:
            init=await c.initialize()
            tools=await c.list_tools()
            assert {t.name for t in tools.tools}=={'read_pilot_marker','record_pilot_marker'}
            before=await c.call_tool('read_pilot_marker',{})
            assert not before.isError
            d={'protocol':init.protocolVersion,'server':init.serverInfo.model_dump(mode='json'),'tools':[t.model_dump(mode='json') for t in tools.tools],'before':body(before)}
            if write:
                invalid=await c.call_tool('record_pilot_marker',{'value':'wrong-value'})
                assert invalid.isError
                absent=await c.call_tool('read_pilot_marker',{})
                assert body(absent)['marker'] is None
                valid=await c.call_tool('record_pilot_marker',{'value':'NORTHSTAR_MCP_PILOT_V1'})
                duplicate=await c.call_tool('record_pilot_marker',{'value':'NORTHSTAR_MCP_PILOT_V1'})
                assert not valid.isError and not duplicate.isError
                assert body(valid)['inserted'] is True and body(duplicate)['inserted'] is False
                d.update(invalid_rejected=bool(invalid.isError),first=body(valid),duplicate=body(duplicate))
            else:
                assert body(before)['marker']=='NORTHSTAR_MCP_PILOT_V1'
            d['elapsed_ms']=round((time.monotonic()-start)*1000,3)
            return d

async def main():
    first=await phase(True); second=await phase(False)
    receipt={'sdk':version('mcp'),'first_process':first,'fresh_process':second,'database_sha256':hashlib.sha256((ROOT/'pilot.sqlite3').read_bytes()).hexdigest(),'scope':'local stdio; synthetic; no remote access; no model calls; process restart only'}
    print(json.dumps(receipt,indent=2))
    (ROOT/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')

asyncio.run(main())
```

## Actual structured receipt
```json
{
  "sdk": "1.29.0",
  "first_process": {
    "protocol": "2025-11-25",
    "server": {
      "name": "northstar-isolated-pilot",
      "title": null,
      "version": "1.29.0",
      "websiteUrl": null,
      "icons": null
    },
    "tools": [
      {
        "name": "read_pilot_marker",
        "title": null,
        "description": "",
        "inputSchema": {
          "properties": {},
          "title": "read_pilot_markerArguments",
          "type": "object"
        },
        "outputSchema": {
          "properties": {
            "scope": {
              "title": "Scope",
              "type": "string"
            },
            "marker": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Marker"
            }
          },
          "required": [
            "scope",
            "marker"
          ],
          "title": "Marker",
          "type": "object"
        },
        "icons": null,
        "annotations": {
          "title": null,
          "readOnlyHint": true,
          "destructiveHint": null,
          "idempotentHint": null,
          "openWorldHint": null
        },
        "meta": null,
        "execution": null
      },
      {
        "name": "record_pilot_marker",
        "title": null,
        "description": "",
        "inputSchema": {
          "properties": {
            "value": {
              "const": "NORTHSTAR_MCP_PILOT_V1",
              "title": "Value",
              "type": "string"
            }
          },
          "required": [
            "value"
          ],
          "title": "record_pilot_markerArguments",
          "type": "object"
        },
        "outputSchema": {
          "properties": {
            "inserted": {
              "title": "Inserted",
              "type": "boolean"
            },
            "scope": {
              "title": "Scope",
              "type": "string"
            }
          },
          "required": [
            "inserted",
            "scope"
          ],
          "title": "Stored",
          "type": "object"
        },
        "icons": null,
        "annotations": {
          "title": null,
          "readOnlyHint": false,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        },
        "meta": null,
        "execution": null
      }
    ],
    "before": {
      "scope": "synthetic-local-only",
      "marker": null
    },
    "invalid_rejected": true,
    "first": {
      "inserted": true,
      "scope": "synthetic-local-only"
    },
    "duplicate": {
      "inserted": false,
      "scope": "synthetic-local-only"
    },
    "elapsed_ms": 881.221
  },
  "fresh_process": {
    "protocol": "2025-11-25",
    "server": {
      "name": "northstar-isolated-pilot",
      "title": null,
      "version": "1.29.0",
      "websiteUrl": null,
      "icons": null
    },
    "tools": [
      {
        "name": "read_pilot_marker",
        "title": null,
        "description": "",
        "inputSchema": {
          "properties": {},
          "title": "read_pilot_markerArguments",
          "type": "object"
        },
        "outputSchema": {
          "properties": {
            "scope": {
              "title": "Scope",
              "type": "string"
            },
            "marker": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Marker"
            }
          },
          "required": [
            "scope",
            "marker"
          ],
          "title": "Marker",
          "type": "object"
        },
        "icons": null,
        "annotations": {
          "title": null,
          "readOnlyHint": true,
          "destructiveHint": null,
          "idempotentHint": null,
          "openWorldHint": null
        },
        "meta": null,
        "execution": null
      },
      {
        "name": "record_pilot_marker",
        "title": null,
        "description": "",
        "inputSchema": {
          "properties": {
            "value": {
              "const": "NORTHSTAR_MCP_PILOT_V1",
              "title": "Value",
              "type": "string"
            }
          },
          "required": [
            "value"
          ],
          "title": "record_pilot_markerArguments",
          "type": "object"
        },
        "outputSchema": {
          "properties": {
            "inserted": {
              "title": "Inserted",
              "type": "boolean"
            },
            "scope": {
              "title": "Scope",
              "type": "string"
            }
          },
          "required": [
            "inserted",
            "scope"
          ],
          "title": "Stored",
          "type": "object"
        },
        "icons": null,
        "annotations": {
          "title": null,
          "readOnlyHint": false,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        },
        "meta": null,
        "execution": null
      }
    ],
    "before": {
      "scope": "synthetic-local-only",
      "marker": "NORTHSTAR_MCP_PILOT_V1"
    },
    "elapsed_ms": 633.646
  },
  "database_sha256": "7436c3120a1acd30bd0958f993e3230e4ea3b55d049f8c6c91446060153f28c7",
  "scope": "local stdio; synthetic; no remote access; no model calls; process restart only"
}
```

#!/usr/bin/env node
// Minimal read-only probe of a remote (Streamable HTTP) MCP server.
// Sends initialize + notifications/initialized + tools/list. Never prints secrets.
const url = process.argv[2];
const token = process.env.MCP_BEARER_TOKEN || null; // read at runtime, never stored
if (!url) { console.error('usage: MCP_BEARER_TOKEN=... node mcp_http_probe.mjs <url>'); process.exit(2); }

const headers = { 'content-type': 'application/json', accept: 'application/json, text/event-stream' };
if (token) headers.authorization = 'Bearer ' + token;

async function rpc(method, params, id) {
  const res = await fetch(url, { method: 'POST', headers, body: JSON.stringify({ jsonrpc: '2.0', id, method, params }) });
  const text = await res.text();
  let body = null;
  // Streamable HTTP may return SSE: parse `data:` lines
  const dataLines = text.split('\n').filter((l) => l.startsWith('data:')).map((l) => l.slice(5).trim());
  const payload = dataLines.length ? dataLines[dataLines.length - 1] : text;
  try { body = JSON.parse(payload); } catch { body = null; }
  return { httpStatus: res.status, ok: res.ok, body };
}

const out = { url, hasToken: !!token, results: [] };
try {
  const init = await rpc('initialize', { protocolVersion: '2024-11-05', capabilities: {}, clientInfo: { name: 'frontend-master-mcp-probe', version: '0.1.0' } }, 1);
  out.results.push({ step: 'initialize', httpStatus: init.httpStatus, ok: init.ok, serverInfo: init.body?.result?.serverInfo, protocolVersion: init.body?.result?.protocolVersion, error: init.body?.error || null });
  await fetch(url, { method: 'POST', headers, body: JSON.stringify({ jsonrpc: '2.0', method: 'notifications/initialized', params: {} }) }).catch(() => {});
  const tools = await rpc('tools/list', {}, 2);
  const list = tools.body?.result?.tools || [];
  out.results.push({ step: 'tools/list', httpStatus: tools.httpStatus, ok: tools.ok && !!tools.body?.result, count: list.length, tools: list.map((t) => t.name), error: tools.body?.error || null });
} catch (e) {
  out.results.push({ step: 'error', ok: false, message: String(e && e.message || e) });
}
console.log(JSON.stringify(out, null, 2));

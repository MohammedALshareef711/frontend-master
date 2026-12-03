#!/usr/bin/env node
// Minimal read-only MCP stdio client. Performs initialize -> notifications/initialized
// -> tools/list (and optional tools/call) against a locally spawned server.
// Never prints secrets; redacts env. No filesystem writes by this client.
import { spawn } from 'node:child_process';

const [, , command, ...rest] = process.argv;
// usage: node mcp_handshake.mjs <command> [args...] [--call name jsonArgs]
let args = rest;
let callName = null, callArgs = null;
const callIdx = args.indexOf('--call');
if (callIdx !== -1) {
  callName = args[callIdx + 1];
  callArgs = JSON.parse(args[callIdx + 2] || '{}');
  args = args.slice(0, callIdx);
}

if (!command) {
  console.error('usage: node mcp_handshake.mjs <command> [args...] [--call name jsonArgs]');
  process.exit(2);
}

// shell:false avoids argument-concatenation issues; call node + <pkg>/bin.js directly.
const child = spawn(command, args, { stdio: ['pipe', 'pipe', 'inherit'], shell: false, env: process.env });
let buf = '';
const pending = new Map();
let nextId = 1;
const results = [];

child.stdout.on('data', (d) => {
  buf += d.toString('utf8');
  let idx;
  while ((idx = buf.indexOf('\n')) !== -1) {
    const line = buf.slice(0, idx).trim();
    buf = buf.slice(idx + 1);
    if (!line) continue;
    let msg;
    try { msg = JSON.parse(line); } catch { continue; }
    if (msg.id !== undefined && pending.has(msg.id)) {
      pending.get(msg.id)(msg);
      pending.delete(msg.id);
    }
  }
});

function send(method, params) {
  const id = nextId++;
  return new Promise((resolve, reject) => {
    pending.set(id, resolve);
    child.stdin.write(JSON.stringify({ jsonrpc: '2.0', id, method, params }) + '\n');
    setTimeout(() => reject(new Error('timeout ' + method)), 25000);
  });
}
function notify(method, params) {
  child.stdin.write(JSON.stringify({ jsonrpc: '2.0', method, params }) + '\n');
}

const PROTOCOL = '2024-11-05';
try {
  const init = await send('initialize', {
    protocolVersion: PROTOCOL,
    capabilities: {},
    clientInfo: { name: 'frontend-master-mcp-probe', version: '0.1.0' },
  });
  results.push({ step: 'initialize', ok: !!init.result, serverInfo: init.result?.serverInfo, protocolVersion: init.result?.protocolVersion, capabilities: Object.keys(init.result?.capabilities || {}) });
  notify('notifications/initialized', {});
  const tools = await send('tools/list', {});
  const list = tools.result?.tools || [];
  results.push({ step: 'tools/list', ok: !!tools.result, count: list.length, tools: list.map((t) => ({ name: t.name, description: (t.description || '').slice(0, 80) })) });
  if (callName) {
    const call = await send('tools/call', { name: callName, arguments: callArgs || {} });
    const isErr = call.result?.isError === true || !!call.error;
    const content = call.result?.content || [];
    const textPreview = content.filter((c) => c.type === 'text').map((c) => (c.text || '').slice(0, 300)).join('\n');
    results.push({ step: 'tools/call', name: callName, ok: !isErr, isError: isErr, error: call.error || null, textPreview });
  }
} catch (e) {
  results.push({ step: 'error', ok: false, message: String(e && e.message || e) });
}

console.log(JSON.stringify({ command, args, results }, null, 2));
try { child.kill(); } catch {}
process.exit(0);

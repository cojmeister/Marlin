// Section/diagnostic render through the Sculta MCP server (the CLI has no --mode flag).
// usage: node section_render.mjs <out.png> <view> <mode> <file.sculta>...
// Files are concatenated; each script include()s what it needs.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
const [,, out, view, mode, ...files] = process.argv;
const root = path.dirname(new URL(import.meta.url).pathname);
const code = files.map(f => fs.readFileSync(path.resolve(root, f), 'utf8')).join('\n');
const p = spawn('npx', ['-y', '-p', 'sculta-3d', 'sculta-mcp', '--root', root], { stdio: ['pipe', 'pipe', 'inherit'] });
let buf = ''; const pending = new Map(); let id = 0;
p.stdout.on('data', d => { buf += d; let i; while ((i = buf.indexOf('\n')) >= 0) { const line = buf.slice(0, i); buf = buf.slice(i + 1); if (!line.trim()) continue; const m = JSON.parse(line); if (m.id != null && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } } });
const call = (method, params) => new Promise(r => { const i = ++id; pending.set(i, r); p.stdin.write(JSON.stringify({ jsonrpc: '2.0', id: i, method, params }) + '\n'); });
await call('initialize', { protocolVersion: '2024-11-05', capabilities: {}, clientInfo: { name: 'imu-mount', version: '1' } });
p.stdin.write(JSON.stringify({ jsonrpc: '2.0', method: 'notifications/initialized' }) + '\n');
const res = await call('tools/call', { name: 'eval', arguments: { code, strict: true, scene: true, out: [out], view, mode, size: 1000, inline: false } });
for (const c of (res.result?.content ?? [])) if (c.type === 'text') console.log(c.text.split('\n').filter(l => /^(OK|ERR|wrote|export|- )/i.test(l) || /error/i.test(l)).join('\n'));
if (res.error || res.result?.isError) { console.error(JSON.stringify(res.error ?? res.result).slice(0, 2000)); process.exitCode = 1; }
p.kill();

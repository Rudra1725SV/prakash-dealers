import {readFile,readdir,writeFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import assert from 'node:assert/strict';
const root=resolve(import.meta.dirname,'..'); let checks=0;
function check(condition,message){assert.ok(condition,message);checks++;}
async function walk(dir){let files=[];for(const e of await readdir(dir,{withFileTypes:true})){const p=resolve(dir,e.name);files.push(...e.isDirectory()?await walk(p):[p]);}return files;}
const cfg=JSON.parse(await readFile(resolve(root,'vercel.json')));
check(cfg.outputDirectory==='dist','Output isolation');
const h=Object.fromEntries(cfg.headers[0].headers.map(x=>[x.key,x.value]));
for(const rule of ["connect-src 'none'","form-action 'none'","frame-ancestors 'none'","object-src 'none'","base-uri 'none'"])check(h['Content-Security-Policy'].includes(rule),rule);
for(const key of ['Strict-Transport-Security','Permissions-Policy','X-Content-Type-Options','Referrer-Policy','X-Frame-Options'])check(!!h[key],key);
for(const tree of ['frontend','dist'])for(const file of await walk(resolve(root,tree))){
 check(!/\.(map|env|zip|py)$/.test(file),'No development artifact '+file);
 if(!/\.(js|html|css|json|svg)$/.test(file))continue;
 const s=await readFile(file,'utf8');
 check(!/(?:AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|ghp_[A-Za-z0-9]{36})/.test(s),'Credential pattern '+file);
 if(file.endsWith('.js')) check(!/innerHTML\s*=|eval\s*\(|document\.write|localStorage|sessionStorage|\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket/.test(s),'Unsafe DOM or transport '+file);
 if(file.endsWith('.html')){check(!/<script[^>]+src=["']https?:|\son\w+\s*=/i.test(s),'External scripts or inline handlers');if(s.includes('inquiry-form'))check(/name="contact"[^>]*readonly/.test(s)&&/name="name"[^>]*readonly/.test(s),'Sample-only identity fields');}
}
await writeFile(resolve(root,'security/results.json'),JSON.stringify({checks,status:'pass',scope:'source and production static acceptance'},null,2));console.log(`${checks} checks passed`);

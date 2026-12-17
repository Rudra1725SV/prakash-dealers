import {mkdir,copyFile,readFile,writeFile,rm,lstat,realpath} from 'node:fs/promises';
import {resolve,dirname,sep} from 'node:path';
import {createHash} from 'node:crypto';
const root=resolve(import.meta.dirname,'..'), src=resolve(root,'frontend'), out=resolve(root,'dist');
// Explicit public-file allowlist. Never recursively copy an entire directory.
const assets=JSON.parse(await readFile(resolve(root,'security/asset-sha256.json'),'utf8'));
const pages=['index.html','credits.html','properties/courtyard.html','properties/grove.html','properties/pavilion.html','properties/skyline.html','styles/main.css','scripts/main.js'];
const allowed=new Map(pages.map(p=>[p,null]));
for(const [raw,hash] of Object.entries(assets)){
 const p=raw.replaceAll('\\','/');
 if(!/^assets\/(?:favicon\.svg|fonts\/[a-z0-9-]+\.(?:woff2|txt)|images\/[a-z0-9-]+\.webp)$/i.test(p)||!/^[a-f0-9]{64}$/.test(hash)||allowed.has(p))throw Error('Invalid asset manifest entry: '+p);
 allowed.set(p,hash);
}
// Validate everything before removing the existing output.
for(const [p,hash] of allowed){
 const f=resolve(src,p), info=await lstat(f);
 if(!info.isFile()||info.isSymbolicLink()||!(await realpath(f)).startsWith((await realpath(src))+sep))throw Error('Invalid public file: '+p);
 if(hash && createHash('sha256').update(await readFile(f)).digest('hex')!==hash)throw Error('Asset hash mismatch: '+p);
}
await rm(out,{recursive:true,force:true}); await mkdir(out);
for(const p of allowed.keys()){const dest=resolve(out,p);await mkdir(dirname(dest),{recursive:true});await copyFile(resolve(src,p),dest);}
await writeFile(resolve(out,'404.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Page not found</title><h1>Page not found</h1><p><a href="/">Return to Prakash Dealers</a></p></html>');
console.log(`Built ${allowed.size+1} explicitly allowlisted static files; verified ${assets && Object.keys(assets).length} asset hashes.`);

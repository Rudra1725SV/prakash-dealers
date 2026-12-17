// Deliberately hostile test cases. This file is excluded by the production allowlist.
const violations=[];const results={};
document.addEventListener('securitypolicyviolation',e=>violations.push(e.effectiveDirective));
const inline=document.createElement('script');inline.textContent='window.inlineExecuted=true';document.body.append(inline);
const handler=document.createElement('img');handler.setAttribute('onerror','window.handlerExecuted=true');handler.src='/missing-probe-image';document.body.append(handler);
try{eval('window.evalExecuted=true');results.evalBlocked=false;}catch{results.evalBlocked=true;}
const external=document.createElement('script');external.src='https://example.invalid/probe.js';document.body.append(external);
fetch('/credits.html').then(()=>results.fetchBlocked=false).catch(()=>results.fetchBlocked=true);
const form=document.createElement('form');form.action='/blocked-submit';form.method='post';document.body.append(form);form.submit();
const base=document.createElement('base');base.href='https://example.invalid/';document.head.append(base);
setTimeout(()=>{
 results.inlineBlocked=!window.inlineExecuted&&violations.includes('script-src-elem');
 results.handlerBlocked=!window.handlerExecuted&&violations.includes('script-src-attr');
 results.externalScriptBlocked=violations.includes('script-src-elem')&&!window.externalExecuted;
 results.formBlocked=violations.includes('form-action');
 results.baseBlocked=violations.includes('base-uri')&&document.baseURI.startsWith(location.origin);
 document.querySelector('#results').textContent=JSON.stringify({results,violations},null,2);
},500);

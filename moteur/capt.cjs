let chromium;for(const m of ['playwright','/opt/npm-tools/node_modules/playwright'])try{chromium=require(m).chromium;break}catch{}
if(!chromium)throw new Error('npm i playwright');const http=require('http'),fs=require('fs');
const [,,page,port,...a]=process.argv;
http.createServer((q,s)=>{try{const f=fs.readFileSync('.'+q.url.split('?')[0]);s.setHeader('content-type',q.url.includes('.js')?'text/javascript':'text/html');s.end(f)}catch{s.statusCode=404;s.end()}}).listen(+port);
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('console',m=>{if(m.type()=='error')console.error(m.text().slice(0,900))});p.on('pageerror',e=>console.error(e.stack));await p.goto(`http://localhost:${port}/${page}`);await p.waitForFunction('window.ready',null,{timeout:60000});
const ts=a[0]=='r'?a.slice(1).join(' ').trim().split(/\s+/).map(Number):a.map(Number);
for(const t of ts){const T0=Date.now();const d=Buffer.from((await p.evaluate(`draw(${t})`)).slice(23),'base64');if(a[0]=='r'){const n=Buffer.alloc(4);n.writeUInt32LE(d.length);process.stdout.write(n);if(!process.stdout.write(d))await new Promise(r=>process.stdout.once('drain',r))}else{fs.writeFileSync(`s_${t}.jpg`,d);console.log(t,Date.now()-T0)}}
await b.close();process.stdout.end(()=>process.exit())})()

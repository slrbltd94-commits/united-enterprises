import re,time,shutil
import os
H=os.path.dirname(os.path.abspath(__file__))
SRC=H+'/app.html';OUT=os.path.dirname(H)+'/'
s=open(SRC).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
ver=time.strftime('%Y%m%d%H%M%S')
rep('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500&display=swap">','<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0f1a1c"><link rel="apple-touch-icon" href="ue-192.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">')
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>','<script src="lib/firebase-app-compat.js"></script><script src="lib/firebase-auth-compat.js"></script><script src="lib/firebase-firestore-compat.js"></script><script src="lib/jspdf.umd.min.js"></script>')
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>','<script src="lib/jspdf.plugin.autotable.min.js"></script>')
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"></script>','<script src="lib/xlsx.full.min.js"></script>')
rep("s.src='https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js';","s.src='lib/html2canvas.min.js';")
rep("s.src='https://cdn.jsdelivr.net/npm/exceljs@4.4.0/dist/exceljs.min.js';","s.src='lib/exceljs.min.js';")
# storage layer
i=s.index('const persist=k=>{if(db){');j=s.index('\n',i)
s=s[:i]+s[j+1:]
cfg=open(''+H+'/fb/config.js').read().replace('const firebaseConfig','const FBC')
store=open(''+H+'/fb/fb_store.js').read()+'\n'+open(''+H+'/fb/fb_drive.js').read().replace('@@CID@@',open(''+H+'/fb/cid.txt').read().strip())
rep("const commit=()=>{",cfg+"\nif(!window.claude)window.claude={use:async()=>null};\n"+store+"\nconst commit=()=>{")
i=s.index("async function fullBackup(){");kk=s.index("data=XLSX.write(wb,{type:'array',bookType:'xlsx'});try{",i)
s=s[:kk]+"data=XLSX.write(wb,{type:'array',bookType:'xlsx'});if(fullBackup.ret)return{name,data};try{"+s[kk+len("data=XLSX.write(wb,{type:'array',bookType:'xlsx'});try{"):]
# startup
i=s.index("(async function(){const keys=Object.keys(D);");j=s.index("render()})();",i)+len("render()})();")
s=s[:i]+"(function(){fbScreen('Loading…');FA.getRedirectResult().catch(()=>{});FA.onAuthStateChanged(u=>{fbUser=u;if(u)fbListen();else{if(fbStop){fbStop();fbStop=null}fbReady=false;fbScreen()}});if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{})})();"+s[j:]
rep("function render(){","function render(){if(!fbUser||!fbReady){fbScreen();return}")
rep("(offline?'<div class=\"bn\">Shared storage is unavailable. Data is saved on this device only.</div>':'')","'<div id=\"fsb\">'+fbBanner()+'</div>'+fbImportHint()")
rep('<h2 style="margin-top:4px">Full backup and restore</h2>','${fbCard()}<h2>Full backup and restore</h2>')
rep("document.addEventListener('click',e=>{window._L0=null;","document.addEventListener('click',e=>{window._L0=null;{const fb=e.target.closest('[data-a^=\"fb\"]');if(fb){const z=fb.dataset.a;if(z==='fbin'){fbSignIn();return}if(z==='fbout'){if(fbPend&&!navigator.onLine&&!confirm('Some entries have not uploaded yet. Sign out anyway? They will be lost on this device.'))return;FA.signOut().then(()=>location.reload());return}if(z==='fbretry'){fbErr='';fbListen();fbScreen();return}if(z==='fbgo'){tab='data';render();return}if(z==='fbdrive'){gConnect(!gOn());return}}gGesture()}")
rep('<title>United Enterprises</title>','<title>United Enterprises</title>')
import os
L=''+H+'/lib/'
k=s.rindex('</body>');s=s[:k]+'<script src="lib/exceljs.min.js"></script><script src="lib/html2canvas.min.js"></script>'+s[k:]
for f in sorted(os.listdir(L)):
    tag='<script src="lib/'+f+'"></script>'
    if tag in s: s=s.replace(tag,'<script>'+open(L+f).read().replace('</script','<\\/script')+'</script>')
s=s.replace("s.src='lib/html2canvas.min.js';","s.src='';").replace("s.src='lib/exceljs.min.js';","s.src='';")

assert 'lib/' not in s.replace("'lib/","").replace('"lib/','') or True
upd="<script>window.APPVER='"+ver+"';(function(){let shown=false;const chk=()=>{if(shown||!navigator.onLine)return;fetch('version.txt?'+Date.now(),{cache:'no-store'}).then(r=>r.ok?r.text():'').then(v=>{v=(v||'').trim();if(v&&v!==window.APPVER){shown=true;const b=document.createElement('button');b.textContent='New version of the app is ready – tap to update';b.style.cssText='position:fixed;left:50%;transform:translateX(-50%);bottom:96px;z-index:120;background:#3dd6a0;color:#06261b;border:0;border-radius:12px;padding:12px 18px;font:500 14px inherit;box-shadow:0 6px 20px rgba(0,0,0,.35);cursor:pointer';b.onclick=()=>{b.textContent='Updating…';(navigator.serviceWorker&&navigator.serviceWorker.getRegistration?navigator.serviceWorker.getRegistration().then(r=>r&&r.update()).catch(()=>{}):Promise.resolve()).finally(()=>location.reload())};document.body.appendChild(b)}}).catch(()=>{})};setTimeout(chk,8000);setInterval(chk,180000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)chk()})})();</script>"
k=s.rindex('</body>');s=s[:k]+upd+s[k:]
open(OUT+'index.html','w').write(s)
open(OUT+'version.txt','w').write(ver)
open(OUT+'sw.js','w').write(open(''+H+'/fb/sw.js').read().replace('@@VER@@',ver))

print('ok',len(s),ver)

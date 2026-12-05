import re
import os
H=os.path.dirname(os.path.abspath(__file__))
SRC=H+'/app.html'
os.makedirs(os.path.dirname(H)+'/desktop',exist_ok=True)
OUT=os.path.dirname(H)+'/desktop/United_Enterprises.html'
NPM=H+'/lib/'
s=open(SRC).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
lib=lambda p:'<script>'+open(NPM+p).read().replace('</script','<\\/script')+'</script>'
rep('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500&display=swap">','')
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>','@@JSPDF@@')
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>','@@AT@@')
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"></script>','@@XLSX@@')
rep('<title>United Enterprises</title>','<title>United Enterprises (offline)</title>')
# startup
i=s.index("(async function(){const keys=Object.keys(D);");j=s.index("render()})();",i)+len("render()})();")
s=s[:i]+"(async function(){const keys=Object.keys(D);offline=true;keys.forEach(k=>{try{const r=localStorage.getItem('ul_'+k);if(r)D[k]=JSON.parse(r)}catch(e){}});render();await fsInit();render()})();"+s[j:]
rep("try{localStorage.setItem('ul_'+k,JSON.stringify(D[k]))}catch(e){}};","try{localStorage.setItem('ul_'+k,JSON.stringify(D[k]))}catch(e){alert('Could not save on this computer. Take a Full backup now.')}scheduleBk()};")
rep("(offline?'<div class=\"bn\">Shared storage is unavailable. Data is saved on this device only.</div>':'')","'<div id=\"fsb\">'+fsBanner()+'</div>'")
# fullBackup return mode
i=s.index("async function fullBackup(){")
k=s.index("data=XLSX.write(wb,{type:'array',bookType:'xlsx'});try{",i)
s=s[:k]+"data=XLSX.write(wb,{type:'array',bookType:'xlsx'});if(fullBackup.ret)return{name,data};try{"+s[k+len("data=XLSX.write(wb,{type:'array',bookType:'xlsx'});try{"):]
# fs code + handlers + card
rep("function vstmtPDF(vid,m){",open(H+'/fb/desktop_fs.js').read()+"\nfunction vstmtPDF(vid,m){")
rep("if(z==='plist'){partyList(t.dataset.v);return}","if(z==='fschoose'){chooseFolder();return}if(z==='fsre'){reconnect();return}if(z==='fsrestore'){if(confirm('Replace the data in the app with the last backup from the folder?'))restoreFromFolder(false).then(ok=>{if(ok){render();alert('Restored')}});return}if(z==='plist'){partyList(t.dataset.v);return}")
rep('<h2 style="margin-top:4px">Full backup and restore</h2>','${fsCard()}<h2>Full backup and restore</h2>')
rep("s.src='https://cdn.jsdelivr.net/npm/exceljs@4.4.0/dist/exceljs.min.js';","s.src='';")
s=s.replace('@@JSPDF@@',lib('jspdf.umd.min.js')).replace('@@AT@@',lib('jspdf.plugin.autotable.min.js')).replace('@@XLSX@@',lib('xlsx.full.min.js')+lib('exceljs.min.js')+lib('html2canvas.min.js'))
assert 'libs/xlsx/0.18.5' not in s and 'jspdf/2.5.1/jspdf' not in s and 'fonts.googleapis' not in s
open(OUT,'w').write(s);print('ok',len(s))

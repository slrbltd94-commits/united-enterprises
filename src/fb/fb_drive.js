// ---------- Google Drive backup ----------
const GCID='@@CID@@',GSC='https://www.googleapis.com/auth/drive.file',GROOT='United_Enterprises Backup';
let gTC=null,gTok=null,gExp=0,gNeed=false,gBusy=false,gT1=null,gDue=0,gXlAt=0,gLast=null,gErr='';
try{const o=JSON.parse(localStorage.getItem('ul_gtok')||'null');if(o&&o.exp>Date.now()){gTok=o.t;gExp=o.exp}}catch(e){}
try{gLast=localStorage.getItem('ul_glast')}catch(e){}
const gAdmin=()=>!!(fbUser&&(fbUser.email||'').toLowerCase()===ADMIN_EMAIL);
const gOn=()=>{try{return gAdmin()&&localStorage.getItem('ul_gdrive')==='1'}catch(e){return false}};
function gLoad(){if(window.google&&google.accounts&&google.accounts.oauth2)return Promise.resolve();return new Promise((res,rej)=>{const s=document.createElement('script');s.src='https://accounts.google.com/gsi/client';s.async=true;s.onload=()=>res();s.onerror=()=>rej(new Error('Could not reach Google'));document.head.appendChild(s)})}
function gInit(){if(gTC||!(window.google&&google.accounts&&google.accounts.oauth2))return;gTC=google.accounts.oauth2.initTokenClient({client_id:GCID,scope:GSC,hint:fbUser&&fbUser.email||'',callback:r=>{if(r&&r.access_token){gTok=r.access_token;gExp=Date.now()+((+r.expires_in||3600)-120)*1000;try{localStorage.setItem('ul_gtok',JSON.stringify({t:gTok,exp:gExp}));localStorage.setItem('ul_gdrive','1')}catch(e){}gNeed=false;gErr='';updFsb();gRun(true)}else{gErr='Drive not connected';updFsb()}},error_callback:e=>{gErr=e&&e.type==='popup_closed'?'Drive backup waiting: tap Connect':'Drive: '+(e&&e.type||'error');updFsb()}})}
const gValid=()=>gTok&&Date.now()<gExp;
function gConnect(force){gInit();if(!gTC){gLoad().then(()=>{gInit();updFsb()}).catch(()=>{});alert('Loading Google… tap Connect again in a moment.');return}gTC.requestAccessToken({prompt:force?'consent':''})}
// called at the start of every click: renews an expired token inside a user tap (browsers allow pop-ups only then)
function gGesture(){if(gOn()&&gNeed&&!gValid()&&gTC&&navigator.onLine){gNeed=false;try{gTC.requestAccessToken({prompt:''})}catch(e){}}}
async function gApi(url,opt={}){const r=await fetch(url,{...opt,headers:{...(opt.headers||{}),Authorization:'Bearer '+gTok}});if(r.status===401){gTok=null;gNeed=true;throw new Error('auth')}if(!r.ok)throw new Error('Drive '+r.status);return r.json()}
const gIds=()=>{try{return JSON.parse(localStorage.getItem('ul_gids')||'{}')}catch(e){return{}}},gSaveIds=o=>{try{localStorage.setItem('ul_gids',JSON.stringify(o))}catch(e){}};
async function gFind(name,parent,folder){const q=`name='${name.replace(/'/g,"\\'")}' and trashed=false`+(parent?` and '${parent}' in parents`:'')+(folder?` and mimeType='application/vnd.google-apps.folder'`:'');const r=await gApi('https://www.googleapis.com/drive/v3/files?fields=files(id)&spaces=drive&q='+encodeURIComponent(q));return r.files&&r.files[0]&&r.files[0].id}
async function gFolder(name,parent){const I=gIds(),k='d:'+(parent||'')+':'+name;if(I[k])return I[k];let id=await gFind(name,parent,1);if(!id)id=(await gApi('https://www.googleapis.com/drive/v3/files?fields=id',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name,mimeType:'application/vnd.google-apps.folder',...(parent?{parents:[parent]}:{})})})).id;I[k]=id;gSaveIds(I);return id}
async function gPut(parent,name,data,mime){const I=gIds(),k='f:'+parent+':'+name;let id=I[k];if(!id){id=await gFind(name,parent);if(id){I[k]=id;gSaveIds(I)}}
const blob=data instanceof Blob?data:new Blob([data],{type:mime});
if(id){try{await gApi('https://www.googleapis.com/upload/drive/v3/files/'+id+'?uploadType=media&fields=id',{method:'PATCH',headers:{'Content-Type':mime},body:blob});return}catch(e){if(e.message!=='Drive 404')throw e;delete I[k];gSaveIds(I)}}
const fd=new FormData();fd.append('metadata',new Blob([JSON.stringify({name,parents:[parent]})],{type:'application/json'}));fd.append('file',blob);const r=await gApi('https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id',{method:'POST',body:fd});I[k]=r.id;gSaveIds(I)}
function gSchedule(){if(!gOn())return;gDue=1;clearTimeout(gT1);gT1=setTimeout(()=>gRun(false),4000)}
async function gRun(all){if(!gOn()||!fbReady||gBusy||!navigator.onLine)return;if(!gValid()){gNeed=true;updFsb();return}if(!gDue&&!all)return;gBusy=true;gDue=0;try{
const root=await gFolder(GROOT),daily=await gFolder('Daily',root),day=td(),at=new Date().toISOString(),json=JSON.stringify({app:'united-ledger',v:2,src:'online',at,data:Object.fromEntries(BK_KEYS.map(k=>[k,D[k]]))});
await gPut(root,'United_Enterprises_latest_backup.json',json,'application/json');await gPut(daily,'United_Enterprises_backup_'+day+'.json',json,'application/json');
if(all||Date.now()-gXlAt>10*60*1000){fullBackup.ret=1;const r=await fullBackup();fullBackup.ret=0;if(r&&r.data){const x=new Blob([r.data],{type:'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});await gPut(root,'United_Enterprises_Backup_LATEST.xlsx',x,x.type);await gPut(daily,'United_Enterprises_Backup_'+day+'.xlsx',x,x.type)}gXlAt=Date.now()}
gLast=new Date().toTimeString().slice(0,5);try{localStorage.setItem('ul_glast',gLast)}catch(e){}gErr=''}catch(e){fullBackup.ret=0;if(e.message==='auth')gDue=1;else{gErr='Drive backup failed ('+e.message+')';gDue=1}}finally{gBusy=false;updFsb();if(gDue&&gValid())gSchedule()}}
function gBanner(){if(!gAdmin())return '';if(!gOn())return ` · <button class="btn s" style="padding:2px 8px;font-size:11px" data-a="fbdrive">Connect Drive backup</button>`;if(gErr&&!gValid())return ` · <button class="btn s" style="padding:2px 8px;font-size:11px" data-a="fbdrive">${esc(gErr)}</button>`;if(!gValid())return ` · Drive backup: tap anywhere to resume${gLast?' (last '+gLast+')':''}`;return ` · Drive backup ${gBusy?'saving…':gLast?gLast:'on'}${gErr?' · <span class="rd">'+esc(gErr)+'</span>':''}`}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden'&&gDue&&gValid()){clearTimeout(gT1);gRun(false)}});
setInterval(()=>{if(gOn()&&!gValid()&&!gNeed){gNeed=true;updFsb()}},60000);
function gStart(){gLoad().then(()=>{gInit();updFsb();if(gValid())gRun(true);else if(gOn())gNeed=true}).catch(()=>{})}

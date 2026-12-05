"""Stylesheet and browser scripts for the wallet page."""

STYLE = """:root{
  --bg:#0a0f1c;--bg-soft:#0d1524;--sidebar:#0b1220;--panel:#101a2c;--panel-2:#0d1626;
  --border:#1d2a40;--border-strong:#2a3d5c;--text:#e8eef9;--muted:#8fa1bd;
  --accent:#4c8dff;--accent-2:#7db0ff;--success:#2fbf71;--danger:#ff6b7a;--warning:#f7b955;
  --shadow:0 18px 50px rgba(0,0,0,.35);--radius:16px;--radius-sm:10px;
  --font:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Inter,sans-serif;
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
  color-scheme:dark;
}
html[data-theme="light"]{
  --bg:#f3f6fb;--bg-soft:#eef3fa;--sidebar:#ffffff;--panel:#ffffff;--panel-2:#f7fafc;
  --border:#e1e8f2;--border-strong:#cbd7e8;--text:#0f1a2b;--muted:#5b6b84;
  --accent:#2563eb;--accent-2:#1d4ed8;--success:#14814a;--danger:#d92d45;--warning:#b7791f;
  --shadow:0 16px 40px rgba(15,35,60,.10);color-scheme:light;
}
*{box-sizing:border-box}
html,body{margin:0;min-height:100%}
body{
  background:
    radial-gradient(1100px 560px at 10% -12%,rgba(76,141,255,.12),transparent 60%),
    radial-gradient(900px 480px at 102% -4%,rgba(124,58,237,.10),transparent 55%),
    var(--bg);
  color:var(--text);font-family:var(--font);font-size:14px;line-height:1.55;
  -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;
}
a{color:var(--accent);text-decoration:none}
a:hover{color:var(--accent-2)}
h1,h2,h3{margin:0;line-height:1.25;letter-spacing:-.2px}
.app{display:grid;grid-template-columns:248px minmax(0,1fr);min-height:100vh}
.sidebar{
  position:sticky;top:0;height:100vh;display:flex;flex-direction:column;gap:22px;
  padding:22px 16px;background:linear-gradient(180deg,var(--sidebar),var(--panel-2));
  border-right:1px solid var(--border);
}
.brand{display:flex;align-items:center;gap:11px;padding:4px 6px;color:var(--text)}
.brand:hover{color:var(--text)}
.logo{
  width:40px;height:40px;border-radius:12px;display:grid;place-items:center;
  font-weight:800;font-size:19px;color:#fff;
  background:linear-gradient(135deg,#2563eb,#7c3aed);
  box-shadow:0 8px 24px rgba(37,99,235,.35);
}
.brand-text{display:flex;flex-direction:column;line-height:1.1}
.brand-text strong{font-size:15px;letter-spacing:.4px}
.brand-text small{color:var(--muted);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;margin-top:3px}
.nav{display:flex;flex-direction:column;gap:4px}
.nav-link{
  display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;
  color:var(--muted);font-weight:600;font-size:13px;border:1px solid transparent;
}
.nav-link svg{flex:none;opacity:.85}
.nav-link:hover{color:var(--text);background:rgba(255,255,255,.04)}
.nav-link.active{
  color:var(--text);
  background:linear-gradient(90deg,rgba(76,141,255,.18),rgba(76,141,255,.04));
  border-color:rgba(76,141,255,.25);
}
.nav-link.active svg{opacity:1;color:var(--accent)}
.sidebar-foot{margin-top:auto;display:flex;flex-direction:column;gap:9px;padding:4px 6px}
.sidebar-foot small{color:var(--muted);font-size:10.5px}
.pill{
  display:inline-flex;align-items:center;gap:7px;padding:6px 10px;border:1px solid var(--border);
  border-radius:999px;background:rgba(255,255,255,.03);color:var(--muted);font-size:11px;font-weight:600;
}
.dot,.live-dot{width:7px;height:7px;border-radius:50%;background:var(--success);box-shadow:0 0 0 4px rgba(47,191,113,.12)}
.dot.bad{background:var(--danger);box-shadow:0 0 0 4px rgba(255,107,122,.12)}
.main{min-width:0;display:flex;flex-direction:column}
.topbar{
  position:sticky;top:0;z-index:5;display:flex;align-items:center;justify-content:space-between;
  gap:18px;padding:16px 28px;border-bottom:1px solid var(--border);
  background:rgba(10,15,28,.62);backdrop-filter:blur(10px);
}
html[data-theme="light"] .topbar{background:rgba(255,255,255,.78)}
.page-title .eyebrow,.eyebrow{
  color:var(--muted);font-size:10.5px;font-weight:700;text-transform:uppercase;letter-spacing:.14em;
}
.page-title h1{font-size:20px;margin-top:3px}
.tools{display:flex;align-items:center;justify-content:flex-end;gap:10px;flex-wrap:wrap}
.search{
  display:flex;align-items:center;gap:8px;min-width:240px;padding:8px 11px;
  border:1px solid var(--border);border-radius:var(--radius-sm);background:var(--panel);
}
.search svg{color:var(--muted);flex:none}
.search input{width:100%;border:0;outline:0;background:transparent;color:var(--text);font:inherit;font-size:13px}
.search input::placeholder{color:var(--muted)}
.refresh-badge{
  display:inline-flex;align-items:center;gap:7px;padding:7px 10px;border:1px solid var(--border);
  border-radius:999px;background:var(--panel);color:var(--muted);font-size:11px;font-weight:600;
}
.icon-btn{
  display:grid;place-items:center;width:36px;height:36px;border:1px solid var(--border);
  border-radius:var(--radius-sm);background:var(--panel);color:var(--muted);cursor:pointer;
}
.icon-btn:hover{color:var(--text);border-color:var(--border-strong)}
.lang-switch{width:auto;padding:0 10px;font-size:12px;font-weight:600;text-decoration:none}
.icon-sun,.icon-moon{width:18px;height:18px}
.icon-moon{display:none}
html[data-theme="light"] .icon-sun{display:none}
html[data-theme="light"] .icon-moon{display:block}
.content{width:100%;max-width:1440px;margin:0 auto;padding:26px 28px 36px;flex:1}
.content>h2:first-child{display:none}
.content h2{font-size:16px;margin:24px 0 6px}
.footer{
  display:flex;justify-content:space-between;gap:18px;padding:15px 28px;border-top:1px solid var(--border);
  color:var(--muted);font-size:11px;
}
.eyebrow{margin-bottom:6px}
.hero{display:grid;grid-template-columns:minmax(0,1.65fr) minmax(280px,1fr);gap:16px;margin:6px 0 20px}
.hero-card,.panel,.metric,.chart{
  background:linear-gradient(180deg,var(--panel),var(--panel-2));
  border:1px solid var(--border);border-radius:var(--radius);box-shadow:var(--shadow);
}
.hero-card{padding:22px 24px;display:flex;align-items:center;justify-content:space-between;gap:18px}
.hero h2{font-size:24px}
.sub{margin:7px 0 0;color:var(--muted);font-size:12.5px;word-break:break-word}
.state{
  font-size:11.5px;font-weight:700;padding:7px 12px;border-radius:999px;white-space:nowrap;
  color:var(--success);border:1px solid rgba(47,191,113,.35);background:rgba(47,191,113,.10);
}
.state.bad{color:var(--danger);border-color:rgba(255,107,122,.35);background:rgba(255,107,122,.10)}
.mini{padding:18px 20px}
.mini .row{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid var(--border);font-size:12.5px}
.mini .row:last-child{border-bottom:0}
.mini .row span:first-child{color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(188px,1fr));gap:13px;margin:16px 0}
.metric{padding:16px 17px;position:relative;overflow:hidden}
.metric:after{
  content:"";position:absolute;inset:auto -20% -60% auto;width:120px;height:120px;border-radius:50%;
  background:radial-gradient(circle,rgba(76,141,255,.12),transparent 65%);pointer-events:none;
}
.metric .label{color:var(--muted);font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.1em}
.metric .value{font-size:22px;font-weight:750;margin-top:6px;letter-spacing:-.4px;overflow-wrap:anywhere}
.metric .hint{color:var(--muted);font-size:11px;margin-top:3px}
.charts{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}
.chart{padding:16px 18px}
.chart-head{display:flex;align-items:baseline;justify-content:space-between;gap:10px}
.chart h2{font-size:10.5px;text-transform:uppercase;letter-spacing:.1em;color:var(--muted);font-weight:700;margin:0}
.chart strong{font-size:13px}
.chart svg{
  width:100%;height:120px;display:block;margin-top:10px;border-radius:8px;
  background:linear-gradient(var(--border) 1px,transparent 1px);background-size:100% 28px;
}
table{
  width:100%;border-collapse:separate;border-spacing:0;margin-top:16px;font-size:12.5px;
  background:var(--panel);border:1px solid var(--border);border-radius:14px;overflow:hidden;
  box-shadow:var(--shadow);
}
th,td{padding:11px 14px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}
th{
  color:var(--muted);font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.09em;
  background:var(--panel-2);
}
tr:last-child td{border-bottom:0}
table tr:not(:first-child):hover td{background:rgba(76,141,255,.05)}
td:first-child{color:var(--text)}
td a{font-weight:600}
.hash{font-family:var(--mono);font-size:11px!important;font-weight:500!important;color:var(--muted);word-break:break-all;line-height:1.45}
.banner{
  border:1px solid rgba(255,107,122,.35);background:rgba(255,107,122,.08);color:var(--danger);
  padding:12px 14px;border-radius:12px;margin:14px 0;font-size:12.5px;
}
.muted{color:var(--muted)}
.empty{padding:22px;color:var(--muted);font-size:12.5px}
form.lookup{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:14px 0}
form.lookup input,form.lookup select,input[type="file"]{
  background:var(--panel);border:1px solid var(--border);color:var(--text);
  border-radius:var(--radius-sm);padding:10px 12px;font:inherit;font-size:13px;min-width:170px;
}
form.lookup input:focus,form.lookup select:focus{
  outline:0;border-color:var(--accent);box-shadow:0 0 0 3px rgba(76,141,255,.15);
}
form.lookup button,.btn{
  background:linear-gradient(180deg,var(--accent),#2f6fe0);color:#fff;border:0;
  border-radius:var(--radius-sm);padding:10px 16px;font:inherit;font-weight:700;cursor:pointer;
}
html[data-theme="light"] form.lookup button,html[data-theme="light"] .btn{background:linear-gradient(180deg,#2563eb,#1d4ed8)}
form.lookup button:hover,.btn:hover{filter:brightness(1.06)}
input[type="file"]{padding:8px 10px;cursor:pointer;max-width:100%}
@media(max-width:1100px){.hero{grid-template-columns:1fr}.charts{grid-template-columns:1fr}}
@media(max-width:900px){
  .app{grid-template-columns:1fr}
  .sidebar{
    position:static;height:auto;flex-direction:row;align-items:center;gap:14px;
    padding:12px 16px;border-right:0;border-bottom:1px solid var(--border);overflow-x:auto;
  }
  .brand{padding:0}
  .brand-text small{display:none}
  .nav{flex-direction:row;gap:4px}
  .nav-link{white-space:nowrap;padding:8px 10px;font-size:12px}
  .sidebar-foot{margin:0 0 0 auto;flex-direction:row;align-items:center;padding:0}
  .sidebar-foot small{display:none}
  .topbar{position:static;padding:14px 16px;flex-wrap:wrap}
  .content{padding:18px 16px 28px}
  .footer{padding:13px 16px}
}
@media(max-width:640px){
  .grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .metric .value{font-size:18px}
  .page-title h1{font-size:18px}
  .tools{width:100%}
  .search{flex:1;min-width:0}
  .hero-card{padding:18px}
  .hero h2{font-size:20px}
  form.lookup input,form.lookup select{min-width:0;flex:1 1 100%}
  form.lookup button{width:100%}
  th,td{padding:9px 10px}
}

.wallet-tabs{display:flex;flex-wrap:wrap;gap:2px;border-bottom:1px solid var(--border);margin:0 0 16px;overflow-x:auto}
.wallet-tab{
  appearance:none;border:0;background:transparent;color:var(--muted);padding:10px 14px;
  font:inherit;font-weight:700;font-size:13px;cursor:pointer;border-bottom:2px solid transparent;
  margin-bottom:-1px;white-space:nowrap;
}
.wallet-tab:hover{color:var(--text)}
.wallet-tab.active{color:var(--text);border-bottom-color:var(--accent)}
.wallet-panes{min-width:0}
.wallet-pane{display:none}
.wallet-pane.active{display:block}
.card{
  background:linear-gradient(180deg,var(--panel),var(--panel-2));border:1px solid var(--border);
  border-radius:var(--radius);box-shadow:var(--shadow);padding:20px 22px;
}
.section-head{margin-bottom:14px}
.section-head h2{font-size:16px;margin:0}
.section-head p{margin:4px 0 0;color:var(--muted);font-size:12px}
.wallet-pane form.lookup.form-grid{
  display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0;
}
.field{display:flex;flex-direction:column;gap:6px;min-width:0}
.field.full{grid-column:1/-1}
.field label{
  color:var(--muted);font-size:10.5px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;
}
.field input,.field select{width:100%;min-width:0}
.wallet-pane form.lookup.form-grid button{grid-column:1/-1;width:100%}
.file-drop{
  display:flex;align-items:center;justify-content:center;gap:9px;min-height:56px;padding:14px;
  border:1.5px dashed var(--border-strong);border-radius:12px;background:var(--panel-2);
  color:var(--muted);cursor:pointer;font-size:12px;font-weight:600;text-align:center;
}
.file-drop:hover{border-color:var(--accent);color:var(--text)}
.file-drop input{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
.card table{margin-top:14px;box-shadow:none}
.card .banner{margin-bottom:0}
#wallet-import-result h2{
  font-size:11px;text-transform:uppercase;letter-spacing:.09em;color:var(--muted);margin:16px 0 4px;
}

.or-divider{
  display:flex;align-items:center;gap:10px;margin:16px 0 12px;color:var(--muted);
  font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.12em;
}
.or-divider:before,.or-divider:after{content:"";height:1px;background:var(--border);flex:1}
textarea{
  width:100%;min-height:72px;resize:vertical;background:var(--panel);border:1px solid var(--border);
  color:var(--text);border-radius:var(--radius-sm);padding:10px 12px;font-family:var(--mono);
  font-size:11px;line-height:1.5;
}
textarea:focus{outline:0;border-color:var(--accent);box-shadow:0 0 0 3px rgba(76,141,255,.15)}
#wallet-private-key-import{width:100%;margin-top:8px}
#wallet-private-key-result{margin:8px 0 0;font-size:12px}
.link-btn{
  background:transparent;border:1px solid var(--border);color:var(--accent);
  border-radius:8px;padding:4px 10px;font:inherit;font-size:11px;font-weight:700;cursor:pointer;
}
.link-btn:hover{border-color:var(--accent);background:rgba(76,141,255,.08)}


@media(max-width:900px){.wallet-tab{padding:9px 11px}}
@media(max-width:640px){.wallet-pane form.lookup.form-grid{grid-template-columns:1fr}}
"""

WALLET_IMPORT_JS = r"""(function(){
  var input=document.getElementById('wallet-import');
  var out=document.getElementById('wallet-import-result');
  var ML=['ml_dsa_44','ml_dsa_65','ml_dsa_87'];
  var SIGNABLE=ML.concat(['slh_dsa_sha2_256s']);
  var SIGNABLE=['ml_dsa_44','ml_dsa_65','ml_dsa_87','slh_dsa_sha2_256s'];
  var SIG_SCHEME={2:'slh_dsa_sha2_256s',3:'ml_dsa_44',4:'ml_dsa_65',5:'ml_dsa_87'};
  var PK_SCHEME={64:'slh_dsa_sha2_256s',1312:'ml_dsa_44',1952:'ml_dsa_65',2592:'ml_dsa_87'};
  function hexToBytes(h){
    var s=String(h||'').replace(/^0x/i,''); var out=new Uint8Array(s.length/2);
    for(var i=0;i<out.length;i++){out[i]=parseInt(s.substr(i*2,2),16);} return out;
  }
  function bytesToHex(b){
    var s=''; for(var i=0;i<b.length;i++){s+=('0'+b[i].toString(16)).slice(-2);} return s;
  }
  function schemeOf(it){
    var pk=String(it.pk||'').replace(/^0x/i,'');
    if(pk.length%2===0 && PK_SCHEME[pk.length/2]){return PK_SCHEME[pk.length/2];}
    if(it.signatureType!=null && SIG_SCHEME[it.signatureType]){return SIG_SCHEME[it.signatureType];}
    return it.hashFunction||it.hash_function||'';
  }
  var HEXLEN={'ml_dsa_44':5120,'ml_dsa_65':8064,'ml_dsa_87':9792,'slh_dsa_sha2_256s':256};
  function esc(v){
    return String(v==null?'':v).replace(/[&<>"']/g,function(c){
      return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];
    });
  }
  function render(items, encrypted){
    out.innerHTML='';
    window.qscImported=items;
    window.qscWalletEncrypted=!!encrypted;
    var rows='', addresses=[];
    for(var i=0;i<items.length;i++){
      var it=items[i]; var a=it.address||it.qaddress||'';
      if(!a){continue;}
      var scheme=schemeOf(it);
      var type=(it.signatureType==null?'':it.signatureType);
      if(it._locked===undefined){it._locked=!!encrypted;}
      var ml=SIGNABLE.indexOf(scheme)>=0;
      var canTransfer=!it._locked && SIGNABLE.indexOf(scheme)>=0 && it.pk && it.hexseed;
      var action='';
      if(canTransfer){
        action='<button type="button" class="link-btn" data-transfer-index="'+i+'">Transfer</button>';
      }else if(ml && it.pk && it.hexseed && it._locked){
        action='<button type="button" class="link-btn" data-unlock-index="'+i+'">Unlock</button>';
      }else if(!ml && it.pk){
        action='<span class="muted">unsupported scheme</span>';
      }else{
        action='<span class="muted">view only</span>';
      }
      rows+='<tr><td class="hash">'+esc(a)+'</td><td>'+esc(scheme)+'</td>'+
            '<td id="wallet-balance-'+addresses.length+'">Loading...</td>'+
            '<td>'+esc(type)+'</td><td>'+action+'</td></tr>';
      addresses.push(a);
    }
    var exportBox=items.length?('<p class="export-row"><button type="button" class="btn" '+
      'id="wallet-export">Export wallet</button> <span id="wallet-export-result" class="muted">'+
      'Saves wallet.json on this computer; nothing is sent to the server.</span></p>'):'';
    out.innerHTML='<h2>Imported addresses</h2><table><tr><th>Address</th><th>Scheme</th>'+
                  '<th>Balance</th><th>Type</th><th>Action</th></tr>'+rows+'</table>'+exportBox;
    window.qscExportWallet=exportWallet;
    if(addresses.length){
      fetch('/api/wallet/addresses',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({addresses:addresses})}).then(function(r){return r.json();}).then(function(res){
          (res.results||[]).forEach(function(item,i){
            var el=document.getElementById('wallet-balance-'+i);
            if(el){el.textContent=item.error?'error':(item.balance||'-');}
          });
        }).catch(function(){
          for(var i=0;i<addresses.length;i++){
            var el=document.getElementById('wallet-balance-'+i); if(el){el.textContent='-';}
          }
        });
    }
    var sel=document.getElementById('transfer-address');
    if(sel){
      sel.innerHTML='';
      var added=0;
      for(var j=0;j<items.length;j++){
        var cit=items[j]; var ca=cit.address||cit.qaddress||'';
        var cs=schemeOf(cit);
        if(!ca || !cit.pk || !cit.hexseed){continue;}
        var label=ca+' - '+cs;
        if(cit._locked){label+=' (locked)';}
        if(SIGNABLE.indexOf(cs)<0){label+=' (unsupported)';}
        var opt=document.createElement('option'); opt.value=String(j);
        opt.textContent=label; sel.appendChild(opt); added++;
      }
      if(!added){
        var on=document.createElement('option'); on.value='';
        on.textContent='(no imported address with key material)';
        sel.appendChild(on);
      }
    }
  }
  function exportWallet(){
    var items=window.qscImported||[];
    var msg=document.getElementById('wallet-export-result');
    if(!items.length){return;}
    var locked=0;
    for(var i=0;i<items.length;i++){ if(items[i]._locked){locked++;} }
    if(locked && locked!==items.length){
      if(msg){msg.textContent='Unlock every address before exporting.';}
      return;
    }
    var addresses=[];
    for(var j=0;j<items.length;j++){
      var src=items[j], copy={};
      for(var k in src){ if(k!=='_locked'){copy[k]=src[k];} }
      if(!copy.address && copy.qaddress){copy.address=copy.qaddress;}
      delete copy.qaddress;
      addresses.push(copy);
    }
    var payload={addresses:addresses, encrypted:locked===items.length && items.length>0, version:1};
    var blob=new Blob([JSON.stringify(payload,null,2)],{type:'application/json'});
    var stamp=new Date().toISOString().replace(/[-:]/g,'').replace(/\..*/,'').replace('T','-');
    var a=document.createElement('a');
    a.href=URL.createObjectURL(blob);
    a.download='qsc-wallet-'+stamp+'.json';
    document.body.appendChild(a);
    a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href); a.remove();},1000);
    if(msg){msg.textContent='Exported '+addresses.length+' address'+
      (addresses.length===1?'':'es')+
      (payload.encrypted?' (encrypted; the passphrase is needed to re-import).':'.');}
  }
  window.qscRenderImported=render;
  function switchToTransfer(idx){
    var sel=document.getElementById('transfer-address');
    if(sel){sel.value=String(idx);}
    if(typeof window.qscShowWalletTab==='function'){
      window.qscShowWalletTab('transfer');
    }else{
      var tab=document.querySelector('[data-wallet-tab="transfer"]');
      if(tab){tab.click();}
    }
  }
  out.addEventListener('click',function(ev){
    var t=ev.target;
    var exportBtn=t && t.closest ? t.closest('#wallet-export') : null;
    if(exportBtn){
      ev.preventDefault();
      exportWallet();
      return;
    }
    var transferBtn=t && t.closest ? t.closest('[data-transfer-index]') : null;
    if(transferBtn){
      ev.preventDefault();
      switchToTransfer(transferBtn.getAttribute('data-transfer-index'));
      return;
    }
    var unlockBtn=t && t.closest ? t.closest('[data-unlock-index]') : null;
    if(!unlockBtn){return;}
    ev.preventDefault();
    var idx=parseInt(unlockBtn.getAttribute('data-unlock-index'),10);
    var items=window.qscImported||[];
    var it=items[idx];
    if(!it){return;}
    var passEl=document.getElementById('wallet-import-passphrase');
    var pass=passEl?passEl.value:'';
    if(!pass){
      if(passEl){passEl.focus();}
      window.alert('Enter the wallet passphrase above, then click Unlock.');
      return;
    }
    try{
      if(!window.QSCWalletCrypto || typeof window.QSCWalletCrypto.decrypt!=='function'){
        throw new Error('unlock helper not loaded');
      }
      var scheme=schemeOf(it);
      var hex=window.QSCWalletCrypto.decrypt(it.hexseed, pass);
      if(hex.indexOf('0x')===0 || hex.indexOf('0X')===0){hex=hex.slice(2);}
      var expected=HEXLEN[scheme];
      if(expected && (!/^[0-9a-fA-F]+$/.test(hex) || hex.length!==expected)){
        throw new Error('wrong passphrase or corrupted wallet');
      }
      it.hexseed=hex;
      it._locked=false;
      render(items,false);
    }catch(e){
      window.alert('Could not unlock: '+(e && e.message ? e.message : e));
    }
  });
  input.addEventListener('change',async function(){
    out.innerHTML='';
    var f=input.files[0]; if(!f){return;}
    try{
      var data=JSON.parse(await f.text());
      var items=[];
      if(Array.isArray(data)){items=data;}
      else if(Array.isArray(data.addresses)){items=data.addresses;}
      else if(data && (data.address||data.qaddress)){items=[data];}
      if(!items.length){out.textContent='No addresses found in this wallet file.';return;}
      render(items, !!data.encrypted);
    }catch(e){out.textContent='Could not parse this wallet file: '+e;}
    finally{input.value='';}
  });
})();"""
WALLET_TRANSFER_JS = r"""
(function(){
  var form=document.getElementById('transfer-form');
  if(!form){return;}
  var out=document.getElementById('transfer-result');
  var SIGNABLE=['ml_dsa_44','ml_dsa_65','ml_dsa_87','slh_dsa_sha2_256s'];
  var SIG_SCHEME={2:'slh_dsa_sha2_256s',3:'ml_dsa_44',4:'ml_dsa_65',5:'ml_dsa_87'};
  var PK_SCHEME={64:'slh_dsa_sha2_256s',1312:'ml_dsa_44',1952:'ml_dsa_65',2592:'ml_dsa_87'};
  function schemeOf(it){
    var pk=String(it.pk||'').replace(/^0x/i,'');
    if(pk.length%2===0 && PK_SCHEME[pk.length/2]){return PK_SCHEME[pk.length/2];}
    if(it.signatureType!=null && SIG_SCHEME[it.signatureType]){return SIG_SCHEME[it.signatureType];}
    return it.hashFunction||it.hash_function||'';
  }
  function hexToBytes(h){
    var s=String(h||'').replace(/^0x/i,''); var out=new Uint8Array(s.length/2);
    for(var i=0;i<out.length;i++){out[i]=parseInt(s.substr(i*2,2),16);} return out;
  }
  function bytesToHex(b){
    var s=''; for(var i=0;i<b.length;i++){s+=('0'+b[i].toString(16)).slice(-2);} return s;
  }
  form.addEventListener('submit', async function(ev){
    ev.preventDefault();
    out.textContent='';
    try{
      var items=window.qscImported||[];
      var sel=document.getElementById('transfer-address');
      var it=items[parseInt(sel.value,10)];
      if(!it){ throw new Error('Import a wallet first.'); }
      var scheme=schemeOf(it);
      if(SIGNABLE.indexOf(scheme)<0){
        throw new Error('Unsupported signature scheme: '+scheme);
      }
      if(it._locked){
        var passEl=document.getElementById('transfer-passphrase');
        var pass=passEl?passEl.value:'';
        if(!pass){ throw new Error('Enter the wallet passphrase to sign with this encrypted address.'); }
        if(!window.QSCWalletCrypto || typeof window.QSCWalletCrypto.decrypt!=='function'){
          throw new Error('Unlock helper not loaded; refresh the page.');
        }
        var hex=window.QSCWalletCrypto.decrypt(it.hexseed, pass);
        if(hex.indexOf('0x')===0 || hex.indexOf('0X')===0){hex=hex.slice(2);}
        var need={'ml_dsa_44':5120,'ml_dsa_65':8064,'ml_dsa_87':9792}[scheme];
        if(need && (!/^[0-9a-fA-F]+$/.test(hex) || hex.length!==need)){
          throw new Error('Wrong wallet passphrase or corrupted key.');
        }
        it.hexseed=hex; it._locked=false;
        var setTo=sel.value;
        if(typeof window.qscRenderImported==='function'){
          window.qscRenderImported(items,false);
          var sel2=document.getElementById('transfer-address');
          if(sel2){sel2.value=setTo;}
        }
      }
      var sk=it.hexseed||'', pk=it.pk||'', from=it.address||it.qaddress||'';
      if(!sk||!pk||!from){ throw new Error('Wallet entry is missing key material.'); }
      var to=(document.getElementById('transfer-to').value||'').trim();
      var amountQ=parseFloat(document.getElementById('transfer-amount').value);
      var feeQ=parseFloat(document.getElementById('transfer-fee').value||'0');
      if(!(amountQ>0)){ throw new Error('Enter an amount greater than 0.'); }
      if(!(feeQ>=0)){ throw new Error('Fee must be >= 0.'); }
      var amount=Math.round(amountQ*1e9), fee=Math.round(feeQ*1e9);
      var prep=await fetch('/api/transfer/prepare',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({pk:pk,from:from,to:to,amount:amount,fee:fee})});
      var p=await prep.json();
      if(!prep.ok || p.error){ throw new Error(p.error||('prepare failed ('+prep.status+')')); }
      var sig;
      if(scheme==='slh_dsa_sha2_256s'){
        if(!window.sphincs || typeof window.sphincs.signDetached!=='function'){
          throw new Error('SLH-DSA signer not loaded; refresh the page.');
        }
        var full=await window.sphincs.signDetached(hexToBytes(p.hash), hexToBytes(sk));
        if(full.length===29794){full=full.subarray(2);}
        sig=bytesToHex(full);
      }else{
        if(!window.QSCPQ){ throw new Error('Signer not loaded; refresh the page.'); }
        sig=QSCPQ.sign(scheme, p.hash, sk);
      }
      var sub=await fetch('/api/transfer/submit',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({tx:p.tx,signature:sig})});
      var r=await sub.json();
      if(!sub.ok || r.error){ throw new Error(r.error||('submit failed ('+sub.status+')')); }
      out.textContent='Submitted: '+r.code+(r.description?(' - '+r.description):'')+(r.txhash?(' | '+r.txhash):'');
    }catch(e){ out.textContent='Transfer failed: '+(e && e.message ? e.message : e); }
  });
})();
"""

WALLET_TRANSFER_JS = r"""
(function(){
  var form=document.getElementById('transfer-form');
  if(!form){return;}
  var out=document.getElementById('transfer-result');
  var SIGNABLE=['ml_dsa_44','ml_dsa_65','ml_dsa_87','slh_dsa_sha2_256s'];
  var SIG_SCHEME={2:'slh_dsa_sha2_256s',3:'ml_dsa_44',4:'ml_dsa_65',5:'ml_dsa_87'};
  var PK_SCHEME={64:'slh_dsa_sha2_256s',1312:'ml_dsa_44',1952:'ml_dsa_65',2592:'ml_dsa_87'};
  function schemeOf(it){
    var pk=String(it.pk||'').replace(/^0x/i,'');
    if(pk.length%2===0 && PK_SCHEME[pk.length/2]){return PK_SCHEME[pk.length/2];}
    if(it.signatureType!=null && SIG_SCHEME[it.signatureType]){return SIG_SCHEME[it.signatureType];}
    return it.hashFunction||it.hash_function||'';
  }
  function hexToBytes(h){
    var s=String(h||'').replace(/^0x/i,''); var out=new Uint8Array(s.length/2);
    for(var i=0;i<out.length;i++){out[i]=parseInt(s.substr(i*2,2),16);} return out;
  }
  function bytesToHex(b){
    var s=''; for(var i=0;i<b.length;i++){s+=('0'+b[i].toString(16)).slice(-2);} return s;
  }
  form.addEventListener('submit', async function(ev){
    ev.preventDefault();
    out.textContent='';
    try{
      var items=window.qscImported||[];
      var sel=document.getElementById('transfer-address');
      var it=items[parseInt(sel.value,10)];
      if(!it){ throw new Error('Import a wallet first.'); }
      var scheme=schemeOf(it);
      if(SIGNABLE.indexOf(scheme)<0){
        throw new Error('Unsupported signature scheme: '+scheme);
      }
      if(it._locked){
        var passEl=document.getElementById('transfer-passphrase');
        var pass=passEl?passEl.value:'';
        if(!pass){ throw new Error('Enter the wallet passphrase to sign with this encrypted address.'); }
        if(!window.QSCWalletCrypto || typeof window.QSCWalletCrypto.decrypt!=='function'){
          throw new Error('Unlock helper not loaded; refresh the page.');
        }
        var hex=window.QSCWalletCrypto.decrypt(it.hexseed, pass);
        if(hex.indexOf('0x')===0 || hex.indexOf('0X')===0){hex=hex.slice(2);}
        var need={'ml_dsa_44':5120,'ml_dsa_65':8064,'ml_dsa_87':9792}[scheme];
        if(need && (!/^[0-9a-fA-F]+$/.test(hex) || hex.length!==need)){
          throw new Error('Wrong wallet passphrase or corrupted key.');
        }
        it.hexseed=hex; it._locked=false;
        var setTo=sel.value;
        if(typeof window.qscRenderImported==='function'){
          window.qscRenderImported(items,false);
          var sel2=document.getElementById('transfer-address');
          if(sel2){sel2.value=setTo;}
        }
      }
      var sk=it.hexseed||'', pk=it.pk||'', from=it.address||it.qaddress||'';
      if(!sk||!pk||!from){ throw new Error('Wallet entry is missing key material.'); }
      var to=(document.getElementById('transfer-to').value||'').trim();
      var amountQ=parseFloat(document.getElementById('transfer-amount').value);
      var feeQ=parseFloat(document.getElementById('transfer-fee').value||'0');
      if(!(amountQ>0)){ throw new Error('Enter an amount greater than 0.'); }
      if(!(feeQ>=0)){ throw new Error('Fee must be >= 0.'); }
      var amount=Math.round(amountQ*1e9), fee=Math.round(feeQ*1e9);
      var prep=await fetch('/api/transfer/prepare',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({pk:pk,from:from,to:to,amount:amount,fee:fee})});
      var p=await prep.json();
      if(!prep.ok || p.error){ throw new Error(p.error||('prepare failed ('+prep.status+')')); }
      var sig;
      if(scheme==='slh_dsa_sha2_256s'){
        if(!window.sphincs || typeof window.sphincs.signDetached!=='function'){
          throw new Error('SLH-DSA signer not loaded; refresh the page.');
        }
        var full=await window.sphincs.signDetached(hexToBytes(p.hash), hexToBytes(sk));
        if(full.length===29794){full=full.subarray(2);}
        sig=bytesToHex(full);
      }else{
        if(!window.QSCPQ){ throw new Error('Signer not loaded; refresh the page.'); }
        sig=QSCPQ.sign(scheme, p.hash, sk);
      }
      var sub=await fetch('/api/transfer/submit',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({tx:p.tx,signature:sig})});
      var r=await sub.json();
      if(!sub.ok || r.error){ throw new Error(r.error||('submit failed ('+sub.status+')')); }
      out.textContent='Submitted: '+r.code+(r.description?(' - '+r.description):'')+(r.txhash?(' | '+r.txhash):'');
    }catch(e){ out.textContent='Transfer failed: '+(e && e.message ? e.message : e); }
  });
})();
"""

WALLET_TABS_JS = r"""(function(){
  var tabs=document.querySelectorAll('[data-wallet-tab]');
  var panes=document.querySelectorAll('[data-wallet-pane]');
  function show(name){
    tabs.forEach(function(t){t.classList.toggle('active',t.getAttribute('data-wallet-tab')===name);});
    panes.forEach(function(p){p.classList.toggle('active',p.getAttribute('data-wallet-pane')===name);});
    try{history.replaceState(null,'',location.pathname+location.search+'#'+name);}catch(e){}
  }
  window.qscShowWalletTab=show;
  tabs.forEach(function(t){t.addEventListener('click',function(){show(t.getAttribute('data-wallet-tab'));});});
  var initial=location.hash.replace('#','');
  if(!document.querySelector('[data-wallet-pane="'+initial+'"]')){initial='create';}
  show(initial);
})();
"""

WALLET_PRIVATE_KEY_JS = r"""(function(){
  var input=document.getElementById('wallet-private-key');
  var btn=document.getElementById('wallet-private-key-import');
  var msg=document.getElementById('wallet-private-key-result');
  if(!input||!btn){return;}
  var TYPES={ml_dsa_44:3,ml_dsa_65:4,ml_dsa_87:5,slh_dsa_sha2_256s:2};
  btn.addEventListener('click',async function(){
    msg.textContent='';
    var raw=(input.value||'').trim().replace(/^0x/i,'').replace(/\s+/g,'');
    if(!/^[0-9a-fA-F]+$/.test(raw)||raw.length%2){
      msg.textContent='Invalid hex private key.';return;
    }
    var bytes=raw.length/2, scheme=null;
    if(bytes===2560){scheme='ml_dsa_44';}
    else if(bytes===4032){scheme='ml_dsa_65';}
    else if(bytes===4896){scheme='ml_dsa_87';}
    else if(bytes===128){scheme='slh_dsa_sha2_256s';}
    if(!scheme){msg.textContent='Unrecognized private-key length ('+bytes+' bytes).';return;}
    try{
      var pk;
      if(scheme==='slh_dsa_sha2_256s'){
        pk=raw.slice(128);
      }else{
        if(!window.QSCPQ||typeof QSCPQ.publicKey!=='function'){
          throw new Error('Signer not loaded; refresh the page.');
        }
        pk=QSCPQ.publicKey(scheme, raw);
      }
      var res=await fetch('/api/wallet/address-from-pk',{method:'POST',
        headers:{'Content-Type':'application/json'},body:JSON.stringify({pk:pk})});
      var data=await res.json();
      if(!res.ok||data.error){throw new Error(data.error||('address derivation failed ('+res.status+')'));}
      var item={address:data.address,pk:pk,hexseed:raw,hashFunction:scheme,
                signatureType:TYPES[scheme],height:0,index:0};
      if(typeof window.qscRenderImported!=='function'){
        throw new Error('Importer not ready; refresh the page.');
      }
      window.qscRenderImported([item], false);
      input.value='';
      msg.textContent='Private key imported. Balance is below; use the Transfer tab for ML-DSA keys.';
    }catch(e){msg.textContent='Import failed: '+(e&&e.message?e.message:e);}
  });
})();
"""

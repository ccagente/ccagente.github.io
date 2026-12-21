// Rede primeiro, cache como reserva para abrir sem internet.
const C='cc-agente-v8';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(C).then(k=>k.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})));
});
// Aviso das 10h30: o servidor do CC Gestor manda {"corpo":"..."} e aqui vira a notificação do celular.
const HOJE_URL=()=>new URL('./#hoje',self.registration.scope).href;
self.addEventListener('push',e=>{
  let corpo='Toque para conferir o que chegou hoje.';
  if(e.data){try{const d=e.data.json();if(d&&typeof d.corpo==='string'&&d.corpo)corpo=d.corpo}catch(_){const t=e.data.text();if(t)corpo=t}}
  e.waitUntil(self.registration.showNotification('CC Agente',{body:corpo,icon:'icon.png',badge:'icon.png',tag:'cc-agente-dia',renotify:true}));
});
// Toque no aviso: abre o app em Hoje (ou traz para a frente o que já está aberto).
self.addEventListener('notificationclick',e=>{
  e.notification.close();
  e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(l=>{
    const c=l.find(w=>w.url.startsWith(self.registration.scope));
    if(!c)return clients.openWindow(HOJE_URL());
    return c.focus().then(w=>(w||c).navigate(HOJE_URL())).catch(()=>c.focus&&c.focus());
  }));
});
// O navegador trocou o endereço de aviso: inscreve de novo e avisa o servidor (o antigo sai sozinho no próximo envio).
self.addEventListener('pushsubscriptionchange',e=>{
  const k=e.oldSubscription&&e.oldSubscription.options&&e.oldSubscription.options.applicationServerKey;
  if(!k)return;
  e.waitUntil(self.registration.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:k})
    .then(s=>fetch('https://xafsjtnsuqsgxbfopgvq.supabase.co/functions/v1/api/aviso',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({acao:'entrar',inscricao:s.toJSON()})}))
    .catch(()=>{}));
});

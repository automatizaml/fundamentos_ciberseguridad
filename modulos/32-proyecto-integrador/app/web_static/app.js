// ES modules sin dependencias. Todo dato dinámico entra como texto, nunca HTML.
const root=document.querySelector('#app');
const views=[['overview','▦','Panel general'],['documents','▤','Documentos'],['signature','✎','Firma simulada'],['search','⌕','Búsqueda RAG'],['users','◉','Usuarios y tenant'],['mfa','◆','Seguridad de acceso'],['audit','≡','Auditoría'],['monitor','▥','Monitoreo'],['assets','▧','Activos y agentes'],['soc','◈','Centro SOC'],['siem','▣','Explorador SIEM'],['backup','↻','Continuidad'],['compliance','✓','Cumplimiento'],['labs','◇','Laboratorios']];
const messages={invalid_credentials:'Credenciales incorrectas.',invalid_session:'Sesión expirada o revocada. Vuelve a ingresar.',forbidden:'Tu rol no tiene permiso para esta operación.',not_found:'Recurso no encontrado o no autorizado.',stale_version:'La versión cambió. Abre el documento otra vez antes de editar.',digest_mismatch:'El hash no coincide con la versión.',idempotency_conflict:'La clave se usó con otra intención.',invalid_size:'El texto debe ocupar entre 1 y 65.536 bytes UTF-8.',invalid_request:'Revisa los datos ingresados.',login_limited:'Demasiados intentos. Espera un minuto.',session_limit:'Límite de sesiones activas. Espera su expiración.',origin_denied:'Origen no autorizado. Usa la URL HTTPS del runbook.',restore_pending:'La instancia está en cuarentena.',drill_busy:'Ejercicio ocupado o en pausa. Espera 10 segundos.',explicit_confirmation_required:'Debes confirmar explícitamente.',login_exists:'Ese alias ya está registrado.',user_limit:'Se alcanzó el límite de cuentas del tenant.',protected_account:'La cuenta gestora está protegida.',stale_identity:'Otro cambio modificó esta cuenta. Actualiza la lista.',mfa_required:'Introduce tu código TOTP o un código de recuperación.',invalid_factor:'Segundo factor inválido, vencido o ya utilizado. Si usaste TOTP, espera un nuevo código.',mfa_limited:'Demasiados intentos de seguridad. Espera un minuto.',reauth_failed:'No se pudo verificar la contraseña actual.',enrollment_expired:'La configuración venció o fue sustituida. Inicia nuevamente.',mfa_enrollment_required:'Activa MFA en Seguridad de acceso antes de administrar identidades.'};
Object.assign(messages,{asset_limit:'Se alcanzó la cuota de activos.',asset_exists:'La etiqueta ya existe.',stale_asset:'Otro cambio modificó el activo. Actualiza el panel.',agent_sequence:'Secuencia no válida.',agent_rate:'Frecuencia superior a la permitida.',agent_clock:'Reloj fuera de tolerancia.',invalid_agent:'Credencial de agente inválida.'});
const labels={hr:'Recursos humanos',operations:'Operaciones',reader:'Lector',editor:'Editor',manager:'Gestor',login_ok:'Inicio de sesión',logout:'Cierre de sesión',document_created:'Documento creado',document_read:'Documento leído',document_list:'Listado consultado',document_updated:'Versión actualizada',document_suppressed:'Documento suprimido',intent_recorded:'Intención registrada',retrieval:'Búsqueda realizada',user_created:'Usuario creado',user_role_changed:'Rol modificado',user_enabled:'Usuario habilitado',user_disabled:'Usuario deshabilitado',user_sessions_revoked:'Sesiones de usuario revocadas',other_sessions_revoked:'Otras sesiones revocadas',mfa_login_totp:'Ingreso con TOTP',mfa_login_recovery:'Ingreso con recuperación',mfa_setup_started:'Configuración MFA iniciada',mfa_activated:'MFA activado o sustituido',mfa_recovery_used:'Prueba con recuperación',mfa_recovery_rotated:'Códigos de recuperación rotados'};
Object.assign(labels,{asset_created:'Activo registrado',asset_rotated:'Credencial rotada',asset_disabled:'Activo deshabilitado',agent_first_heartbeat:'Primera muestra recibida',pending:'Pendiente',stale:'Sin reporte reciente',reported:'Reportando',critical:'Crítico',attention:'Revisar',disabled:'Deshabilitado',disk_capacity:'Capacidad de disco',memory_pressure:'Presión de memoria',load_pressure:'Carga por CPU',certificate_expiry:'Vencimiento de certificado',ssh_password_auth:'SSH por contraseña (config. estática)',metrics_unknown:'Medición incompleta',warning:'Advertencia',info:'Información',active:'Activo',not_active:'No activo',unknown:'Desconocido'});
Object.assign(messages,{soc_stale:'El caso o la política cambió; actualiza antes de modificar.',soc_closed:'El caso está cerrado.',soc_integrity:'Evidencia local incoherente. Detén el análisis y revisa la instancia.',soc_transition:'La transición no está permitida.',soc_unverified:'No se puede cerrar: la señal no está recuperada o retirada; ejecuta una evaluación.',explicit_confirmation_required:'Confirma el cierre explícitamente.'});
Object.assign(labels,{open:'Nuevo',acknowledged:'Reconocido',investigating:'En investigación',resolved:'Cerrado',present:'Activa',clear:'Recuperada',inactive:'Retirada',recovered:'Recuperación observada',retired:'Retirada sin verificación',agent_stale:'Pérdida de comunicación',required_service:'Servicio requerido no activo',multiple_signals:'Señales coincidentes',opened:'Caso abierto',escalated:'Escalamiento',signal_changed:'Cambio de señal',assigned:'Asignación',transition:'Transición',action:'Acción',soc_opened:'Caso SOC abierto',soc_escalated:'Escalamiento SOC',soc_signal_changed:'Cambio de señal SOC',soc_assigned:'Asignación SOC',soc_transition:'Transición SOC',soc_action:'Acción SOC',soc_rules_updated:'Reglas SOC modificadas',capacity_review:'Revisar capacidad',service_health_review:'Revisar salud del servicio',certificate_review:'Revisar certificado',configuration_review:'Revisar configuración',connectivity_review:'Revisar comunicación',evidence_review:'Revisar evidencia',validate_retest:'Validar retest',planned:'Planificada',completed:'Completada',blocked:'Bloqueada'});
Object.assign(messages,{siem_mode:'La procedencia no puede cambiar en el mismo stream del activo. Usa un activo de laboratorio separado.',siem_sequence:'Secuencia de eventos incompatible; revisa el estado privado del agente.',siem_clock:'Hora de eventos fuera de tolerancia.',siem_rate:'Espera al menos cinco segundos.',siem_queue_full:'Cola llena; conserva el lote pendiente y procesa el laboratorio.',siem_integrity:'Integridad del evento incoherente. Revisión operativa requerida.'});
Object.assign(labels,{siem_auth_burst:'Ráfaga de fallos de autenticación',siem_http_errors:'Ráfaga HTTP 5xx',siem_multi_source_auth:'Fallos de autenticación en varias fuentes',siem_change_service:'Cambio y servicio detenido coincidentes',siem_first_batch:'Primer lote SIEM recibido',siem_batch_held:'Lote SIEM retenido',linux_auth_failure:'Autenticación Linux fallida',linux_auth_success:'Autenticación Linux correcta',linux_config_change:'Cambio de configuración Linux',nginx_http_4xx:'HTTP 4xx',nginx_http_5xx:'HTTP 5xx',postgres_auth_failure:'Autenticación PostgreSQL fallida',postgres_connection_error:'Error de conexión PostgreSQL',application_auth_failure:'Autenticación aplicación fallida',application_auth_success:'Autenticación aplicación correcta',application_access_denied:'Acceso denegado en aplicación',application_error:'Error de aplicación',docker_service_stopped:'Servicio Docker detenido',docker_service_started:'Servicio Docker iniciado',collector_gap:'Registros descartados por el colector',collector_checkpoint:'Checkpoint del emisor',held:'Retenido',authentication:'Autenticación',authorization:'Autorización',availability:'Disponibilidad',coverage:'Cobertura',change:'Cambio',collector:'Colector',application:'Aplicación',postgres:'PostgreSQL',docker:'Docker',nginx:'Nginx',linux:'Linux'});
Object.assign(messages,{history_unavailable:'Instala y prepara la extensión histórica offline.',history_revision:'La política cambió. Actualiza antes de guardar.',history_mode:'El archivo continuo sólo admite evidencia sintética.',history_integrity:'HOLD: evidencia histórica incoherente o no disponible. No elimines archivos ni registros pendientes.'});
Object.assign(labels,{history_batch_committed:'Lote histórico confirmado',history_policy_changed:'Política histórica modificada'});
let actor=null, page='overview', generation=0, draftIntent=null, chosenPurpose='operations', notice=null;
const txt=(v)=>String(v??'');
function el(tag,props={},...children){
  const n=document.createElement(tag);
  for(const [k,v] of Object.entries(props)){
    if(k==='class')n.className=v;else if(k==='on')n.addEventListener('click',v);
    else if(k==='submit')n.addEventListener('submit',v);else if(k==='change')n.addEventListener('change',v);
    else if(k==='disabled'||k==='required'||k==='checked'){n[k]=Boolean(v);}
    else if(k==='value')n.value=v;else n.setAttribute(k,txt(v));
  }
  for(const c of children.flat(Infinity)){if(c!==null&&c!==undefined)n.append(c instanceof Node?c:document.createTextNode(txt(c)));}
  return n;
}
const div=(cls,...parts)=>el('div',{class:cls},...parts), p=(v,cls='')=>el('p',{class:cls},v), h2=v=>el('h2',{},v);
const btn=(title,run,style='',disabled=false)=>el('button',{class:'btn '+style,type:'button',on:run,disabled},title);
const card=(title,...children)=>div('card',h2(title),children);
const pill=v=>el('span',{class:'pill'},labels[v]||v);
const date=v=>new Intl.DateTimeFormat('es-CL',{dateStyle:'short',timeStyle:'short'}).format(new Date(v*1000));
const manager=()=>actor?.role==='manager', writer=()=>actor?.role==='manager'||actor?.role==='editor';
function feedback(message,kind=''){if(notice){notice.textContent=message;notice.className='notice '+kind;}}
function lock(button,task){return async e=>{button.disabled=true;try{await task(e);}catch(err){feedback(err.message,'error');}finally{button.disabled=false;}};}
async function api(path,method='GET',body){
  const requestActor=actor;
  const opts={method,credentials:'same-origin',cache:'no-store',headers:{Accept:'application/json','X-Lab32-Request':'1'}};
  if(method!=='GET'){opts.headers['X-Lab32-Request']='1';opts.headers['Content-Type']='application/json';if(method!=='DELETE')opts.body=JSON.stringify(body??{});}
  let r;try{r=await fetch('/ui/api'+path,opts);}catch{throw Error('No se pudo conectar al laboratorio. Comprueba TLS y servidor.');}
  if(r.status===204)return null;
  let data;try{data=await r.json();}catch{throw Error('Respuesta inesperada del servidor.');}
  if(!r.ok){if(r.status===401&&data.error==='invalid_session'&&path!=='/login'&&actor&&actor===requestActor){actor=null;draftIntent=null;loginScreen(messages.invalid_session);}throw Error(messages[data.error]||'Operación rechazada ('+r.status+').');}
  return data;
}
function brand(){return div('brand',div('brandmark','32'),div('',el('strong',{},'LAB32'),el('small',{},'Seguridad aplicada')));}
function loginScreen(error=''){
  generation++;root.replaceChildren();
  const login=el('input',{id:'login',name:'login',autocomplete:'username',required:true,maxlength:'80',placeholder:'lab-a-manager'});
  const password=el('input',{id:'password',name:'password',type:'password',autocomplete:'current-password',required:true,maxlength:'128'});
  const factor=el('input',{id:'factor',name:'factor',type:'password',maxlength:'32',autocomplete:'one-time-code',placeholder:'6 dígitos o código de recuperación'});
  notice=div('notice'+(error?' error':''),error);notice.setAttribute('role','status');
  const submit=el('button',{class:'btn',type:'submit'},'Ingresar al laboratorio');
  const form=el('form',{class:'form',submit:async e=>{e.preventDefault();submit.disabled=true;feedback('Verificando identidad…');try{actor=await api('/login','POST',{login:login.value,password:password.value,...(factor.value.trim()?{factor:factor.value.trim()}: {})});password.value='';factor.value='';page='overview';await navigate('overview');}catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},el('label',{for:'login'},'Usuario',login),el('label',{for:'password'},'Contraseña',password),el('label',{for:'factor'},'Segundo factor (si está habilitado)',factor),submit);
  root.append(div('login',div('intro',brand(),div('',p('PROYECTO INTEGRADOR · MÓDULO 32','kicker'),el('h1',{},'Seguridad que puedes practicar.'),p('Explora un SaaS documental con separación de organizaciones, cifrado, auditoría y continuidad operativa.')),p('Entorno local de aprendizaje · Solo datos sintéticos','foot')),div('loginpane',div('loginform',h2('Inicia sesión'),p('Accede con una de las cuentas ficticias creadas al inicializar el laboratorio.'),notice,form,p('Las credenciales se generan en .lab32-credentials.json. No uses contraseñas reales ni compartas ese archivo.','muted')))));
}
function shell(){
  const items=views.map(([id,icon,title])=>el('button',{type:'button','aria-current':id===page?'page':'false',on:()=>navigate(id)},el('span',{class:'glyph','aria-hidden':'true'},icon),title));
  const logout=btn('Cerrar sesión',async()=>{try{await api('/logout','POST');actor=null;draftIntent=null;loginScreen();}catch(err){feedback(err.message,'error');}},'secondary');
  const sidebar=el('aside',{class:'sidebar'},brand(),el('nav',{class:'nav','aria-label':'Secciones'},items),div('userbox',div('',el('strong',{},actor.tenant),p(labels[actor.role])),logout));
  notice=div('notice');notice.setAttribute('role','status');notice.setAttribute('aria-live','polite');
  const main=el('main',{class:'main'},notice);
  root.replaceChildren(div('shell',sidebar,main));return main;
}
function header(title,subtitle){return div('header',div('',el('h1',{},title),p(subtitle)),el('span',{class:'status'},'Entorno de laboratorio'));}
function table(headers,rows,empty='Sin registros todavía.'){
  if(!rows.length)return div('empty',empty);
  return div('tablewrap',el('table',{},el('thead',{},el('tr',{},headers.map(v=>el('th',{scope:'col'},v)))),el('tbody',{},rows.map(row=>el('tr',{},row.map(v=>el('td',{},v)))))));
}
function metric(label,n,detail){return div('card metric',el('span',{},label),el('strong',{},n),el('small',{},detail));}
function bars(series){if(!series.length)return div('empty','Todavía no hay actividad.');const max=Math.max(...series.map(s=>s.n),1);return div('bars',series.map(s=>div('barrow',div('barlabel',labels[s.event]||s.event,el('strong',{},s.n)),el('progress',{max,value:s.n,'aria-label':labels[s.event]||s.event}))));}
function eventTable(rows,full=false){return table(full?['Secuencia','Fecha','Evento','Objeto','Huella']:['Fecha','Evento','Objeto'],rows.map(r=>[...(full?[r.seq]:[]),date(r.stamp),pill(r.event),el('span',{class:'mono'},r.obj),...(full?[el('span',{class:'mono',title:r.hash},r.hash.slice(0,16)+'…')]:[])]));}
function selectPurpose(value=chosenPurpose){
  const sel=el('select',{'aria-label':'Finalidad'},el('option',{value:'operations'},'Operaciones'),el('option',{value:'hr'},'Recursos humanos'));sel.value=value;return sel;
}
async function overview(main){
  main.append(header('Panel general','Actividad y documentos del ámbito autorizado.'));
  const data=await api('/overview');if(!main.isConnected)return;
  main.append(div('cards',metric('Documentos visibles',(data.documents.hr||0)+(data.documents.operations||0),'Versiones vigentes'),metric('Intenciones',data.intents,'Registros de firma simulada'),metric('Eventos de auditoría',data.events,manager()?'Tenant actual':'Mi actividad'),metric('Estado',data.ready?'Listo':'Pendiente','Base de datos y servicio')));
  main.append(div('grid',card('Actividad por evento',bars(data.series)),card('Documentos por finalidad',bars([{event:'Operaciones',n:data.documents.operations||0},{event:'Recursos humanos',n:data.documents.hr||0}]),div('actions',btn('Ver documentos',()=>navigate('documents'))))),div('section',card('Actividad reciente',eventTable(data.recent))));
}
function detailFields(d){return el('dl',{class:'meta'},[['ID',d.id],['Versión',d.version],['Finalidad',labels[d.purpose]],['SHA-256',d.digest]].map(([k,v])=>div('',el('dt',{},k),el('dd',{class:k==='SHA-256'||k==='ID'?'mono':''},v))));}
async function documents(main){
  main.append(header('Documentos','Administra textos ficticios cifrados y sus versiones.'));
  const purpose=selectPurpose(), left=card('Documentos disponibles'), list=div(''), right=card('Detalle del documento',p('Selecciona un documento para consultar su contenido.'));
  const load=async()=>{const selected=purpose.value;chosenPurpose=selected;const data=await api('/docs?purpose='+selected);if(!main.isConnected||purpose.value!==selected)return;list.replaceChildren(table(['Documento','Versión','Acción'],data.map(d=>[el('span',{class:'mono'},d.id),d.version,btn('Abrir',()=>openDoc(d.id),'secondary small')])));};
  async function openDoc(id){try{const d=await api('/docs/'+id);if(!main.isConnected)return;right.replaceChildren(h2('Detalle del documento'),detailFields(d),el('pre',{class:'detail'},d.text));const actions=div('actions');if(writer())actions.append(btn('Editar versión',()=>editDoc(d),'secondary'));actions.append(btn('Registrar intención',()=>{draftIntent=d;navigate('signature');}));if(manager())actions.append(btn('Suprimir',async()=>{if(!confirm('¿Restringir este documento? No es borrado físico.'))return;try{await api('/docs/'+id,'DELETE');right.replaceChildren(h2('Documento suprimido'),p('La supresión lógica se registró.'));await load();feedback('Documento suprimido.','success');}catch(err){feedback(err.message,'error');}},'danger'));right.append(actions);}catch(err){feedback(err.message,'error');}}
  function editDoc(d=null){
    right.replaceChildren(h2(d?'Nueva versión':'Nuevo documento'));
    const kind=selectPurpose(d?.purpose||purpose.value), text=el('textarea',{rows:'8',maxlength:'65536',required:true,placeholder:'Escribe datos ficticios…'});text.value=d?.text||'';
    const size=p('0 bytes UTF-8','muted');function count(){size.textContent=new TextEncoder().encode(text.value).length+' / 65.536 bytes UTF-8';}text.addEventListener('input',count);count();
    const save=el('button',{class:'btn',type:'submit'},d?'Guardar nueva versión':'Crear documento');
    const form=el('form',{class:'form',submit:async e=>{e.preventDefault();save.disabled=true;try{const out=await api(d?'/docs/'+d.id:'/docs',d?'PUT':'POST',d?{expected_version:d.version,text:text.value}:{purpose:kind.value,text:text.value});if(!d)purpose.value=kind.value;await load();await openDoc(out.id);feedback('Documento guardado.','success');}catch(err){feedback(err.message,'error');}finally{save.disabled=false;}}},...(d?[]:[el('label',{},'Finalidad',kind)]),el('label',{},'Contenido',text),size,save);
    right.append(form);
  }
  purpose.addEventListener('change',()=>load().catch(e=>feedback(e.message,'error')));
  left.append(div('toolbar',purpose,writer()?btn('Nuevo documento',()=>editDoc()):null),list);
  main.append(div('split',left,right));await load();
}
async function signature(main){
  main.append(header('Firma simulada','Vincula una confirmación explícita al hash y versión. No es firma electrónica legal.'));
  const formCard=card('Nueva intención'), history=card('Intenciones registradas'), kind=selectPurpose(draftIntent?.purpose), pick=el('select',{'aria-label':'Documento'}), show=div(''), check=el('input',{type:'checkbox',required:true}), confirmLabel=el('label',{class:'checkbox'},check,'Confirmo la intención sobre esta versión y contenido ficticio.');
  let current=null, key=null;
  const submit=el('button',{class:'btn',type:'submit',disabled:true},'Registrar intención');
  async function choose(){current=null;key=null;check.checked=false;submit.disabled=true;show.replaceChildren();if(!pick.value)return;const d=await api('/docs/'+pick.value);if(pick.value!==d.id||!main.isConnected)return;current=d;key=crypto.randomUUID();show.append(detailFields(d),el('pre',{class:'detail'},d.text));submit.disabled=false;}
  async function fill(selected=''){const k=kind.value, rows=await api('/docs?purpose='+k);if(kind.value!==k||!main.isConnected)return;pick.replaceChildren(el('option',{value:''},'Seleccionar documento'),rows.map(d=>el('option',{value:d.id},d.id+' · v'+d.version)));if(selected)pick.value=selected;await choose();}
  async function loadHistory(){const rows=await api('/intents');history.replaceChildren(h2('Intenciones registradas'),table(['Fecha','Documento','Versión','ID intención'],rows.map(r=>[date(r.created),el('span',{class:'mono'},r.doc),r.version,el('span',{class:'mono'},r.id)])));}
  const form=el('form',{class:'form',submit:async e=>{e.preventDefault();if(!current||!check.checked)return;submit.disabled=true;try{const r=await api('/docs/'+current.id+'/intent','POST',{version:current.version,digest:current.digest,idempotency_key:key,confirm:true});feedback((r.replayed?'Intención ya registrada: ':'Intención registrada: ')+r.intent_id,'success');await loadHistory();}catch(err){feedback(err.message,'error');}finally{submit.disabled=!current;}}},el('label',{},'Finalidad',kind),el('label',{},'Documento',pick),show,confirmLabel,submit);
  kind.addEventListener('change',()=>fill().catch(e=>feedback(e.message,'error')));pick.addEventListener('change',()=>choose().catch(e=>feedback(e.message,'error')));
  formCard.append(form);main.append(div('split',formCard,history));const selected=draftIntent?.id||'';draftIntent=null;await fill(selected);await loadHistory();
}
async function search(main){
  main.append(header('Búsqueda RAG','Recuperación léxica local, filtrada por permisos antes del descifrado.'));
  const kind=selectPurpose(), q=el('input',{maxlength:'256',required:true,placeholder:'Ej. contrato operaciones'}), results=card('Resultados',p('Ingresa palabras para buscar coincidencias.')), submit=el('button',{class:'btn',type:'submit'},'Buscar');
  const f=el('form',{class:'form',submit:async e=>{e.preventDefault();submit.disabled=true;try{const rows=await api('/retrieve','POST',{purpose:kind.value,query:q.value});results.replaceChildren(h2('Resultados'),table(['Documento','Versión','Coincidencias','Acción'],rows.map(r=>[el('span',{class:'mono'},r.id),r.version,r.score,btn('Leer',async()=>{try{const d=await api('/docs/'+r.id);results.append(div('section',detailFields(d),el('pre',{class:'detail'},d.text)));}catch(err){feedback(err.message,'error');}},'secondary small')]),'No hay coincidencias autorizadas.'));}catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},el('label',{},'Finalidad',kind),el('label',{},'Consulta',q),submit,p('No usa modelos de lenguaje externos ni embeddings. Máximo cinco coincidencias.','muted'));
  main.append(div('split',card('Consultar documentos',f),results));
}
async function users(main){
  main.append(header('Usuarios y tenant','Administra identidades ficticias, permisos y sesiones de tu organización.'));
  const identity=await api('/users'), settings=await api('/settings');if(!main.isConnected)return;
  const account=card('Mi organización',el('dl',{class:'meta'},div('',el('dt',{},'Tenant'),el('dd',{},identity.tenant)),div('',el('dt',{},'Rol'),el('dd',{},labels[actor.role])),div('',el('dt',{},'Identidad'),el('dd',{class:'mono'},actor.uid))),
    p('Gestor: alta y gestión de lectores y editores de su tenant. Las cuentas gestoras están protegidas.','muted'));
  const session=card('Seguridad de mi sesión');
  async function sessionStatus(data){
    session.replaceChildren(h2('Seguridad de mi sesión'),
      el('dl',{class:'meta'},div('',el('dt',{},'Activas'),el('dd',{},data.active_sessions)),div('',el('dt',{},'Expira'),el('dd',{},date(data.current_expires))),div('',el('dt',{},'Política'),el('dd',{},data.policy.session_seconds+' segundos · máximo '+data.policy.session_limit+' sesiones'))),
      p('Revoca todas tus otras sesiones sin cerrar la actual.','muted'));
    const revoke=btn('Cerrar otras sesiones',async()=>{if(!confirm('¿Revocar las otras sesiones de tu cuenta?'))return;revoke.disabled=true;try{
      const out=await api('/sessions/revoke-others','POST');await sessionStatus(await api('/settings'));await refresh();feedback('Sesiones revocadas: '+out.revoked_sessions+'.','success');
    }catch(err){feedback(err.message,'error');}finally{revoke.disabled=false;}},'secondary',data.active_sessions<=1);
    session.append(div('actions',revoke));
  }
  const usersCard=card(manager()?'Usuarios del tenant':'Mi cuenta'), listing=div(''), admin=div('');
  function roleSelect(value){const select=el('select',{'aria-label':'Rol'},el('option',{value:'reader'},'Lector'),el('option',{value:'editor'},'Editor'));select.value=value;return select;}
  async function refresh(){
    const d=await api('/users');if(!main.isConnected)return;
    listing.replaceChildren(table(['Usuario','Rol','Estado','Sesiones activas',...(manager()?['Acciones']:[])],d.users.map(u=>{
      const state=u.enabled?'Habilitado':'Deshabilitado';
      const actions=u.role==='manager'?p('Protegido','muted'):div('actions',btn('Editar',()=>edit(u),'secondary small'),btn('Revocar',async()=>{if(!confirm('¿Revocar todas las sesiones de '+u.login+'?'))return;try{const result=await api('/users/'+u.id+'/revoke','POST');await refresh();feedback('Sesiones revocadas: '+result.revoked_sessions+'.','success');}catch(err){feedback(err.message,'error');}},'danger small',u.active_sessions===0));
      return [u.login,pill(u.role),state,u.active_sessions,...(manager()?[actions]:[])];
    })));
  }
  function edit(u){
    const role=roleSelect(u.role), enabled=el('input',{type:'checkbox',checked:!!u.enabled});
    const submit=el('button',{class:'btn',type:'submit'},'Guardar cambios');
    const form=el('form',{class:'form',submit:async e=>{e.preventDefault();if(!confirm('El cambio revoca las sesiones activas de esta cuenta. ¿Continuar?'))return;submit.disabled=true;try{
      const result=await api('/users/'+u.id,'PUT',{expected_revision:u.revision,role:role.value,enabled:enabled.checked});admin.replaceChildren();await refresh();feedback(result.changed?'Cambios guardados; sesiones revocadas: '+result.revoked_sessions+'.':'No hubo cambios.','success');
    }catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},el('label',{},'Rol',role),el('label',{class:'checkbox'},enabled,'Cuenta habilitada'),p('Revisión actual: '+u.revision,'muted'),div('actions',submit,btn('Cancelar',()=>admin.replaceChildren(),'secondary')));
    admin.replaceChildren(div('section',card('Editar '+u.login,form)));
  }
  function create(){
    const alias=el('input',{required:true,minlength:'3',maxlength:'20',pattern:'[a-z][a-z0-9-]{2,19}',placeholder:'ej. analista',autocomplete:'off'}),role=roleSelect('reader');
    const submit=el('button',{class:'btn',type:'submit'},'Crear cuenta');
    const form=el('form',{class:'form',submit:async e=>{e.preventDefault();submit.disabled=true;try{
      const out=await api('/users','POST',{alias:alias.value,role:role.value});if(!main.isConnected)return;
      const credential=el('input',{type:'text',readonly:'readonly','aria-label':'Contraseña inicial',autocomplete:'off',value:out.initial_password});
      admin.replaceChildren(div('section',card('Cuenta creada',p('Usuario: '+out.login),p('Contraseña ficticia aleatoria. Se entrega una sola vez; no se puede recuperar en esta pantalla. No compartas ni reutilices credenciales reales.'),el('label',{},'Contraseña inicial',credential),div('actions',btn('Ocultar credencial',()=>{credential.value='';admin.replaceChildren();},'secondary')))));
      await refresh();feedback('Cuenta creada. Conserva la credencial sólo en tu laboratorio.','success');
    }catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},el('label',{},'Alias',alias),p('Usuario resultante: '+identity.tenant+'-user-[alias]','muted'),el('label',{},'Rol',role),div('actions',submit,btn('Cancelar',()=>admin.replaceChildren(),'secondary')));
    admin.replaceChildren(div('section',card('Crear identidad ficticia',form)));
  }
  usersCard.append(manager()?div('actions',btn('Crear usuario',create),p('Límite: '+settings.policy.tenant_user_limit+' cuentas por tenant.','muted')):null,listing,admin);
  await sessionStatus(settings);main.append(div('grid',account,session),div('section',usersCard));await refresh();
}
function recoveryScreen(codes){
  actor=null;draftIntent=null;generation++;root.replaceChildren();
  const list=div('recovery-grid',codes.map(code=>el('code',{class:'recovery-code'},code)));
  const assent=el('input',{type:'checkbox'});
  const next=btn('Volver a iniciar sesión',()=>{if(assent.checked){list.replaceChildren();codes.fill('');loginScreen();}},'',true);
  assent.addEventListener('change',()=>{next.disabled=!assent.checked;});
  root.append(div('recovery-screen',card('Guarda tus códigos de recuperación',
    p('Los códigos sólo se muestran una vez. Se cerraron todas las sesiones anteriores. Guarda estos códigos ficticios en un lugar privado del laboratorio; cada uno sirve una sola vez junto con tu contraseña. No uses ni publiques credenciales reales.'),
    list,el('label',{class:'checkbox'},assent,'Confirmo que he guardado los códigos de este laboratorio.'),p('Para volver a entrar con TOTP, espera que aparezca un código nuevo en el autenticador.','muted'),div('actions',next))));
}
async function mfaView(main){
  main.append(header('Seguridad de acceso','Gestiona el segundo factor de tu propia cuenta.'));
  const status=await api('/mfa');if(!main.isConnected)return;
  const state=card('Autenticación multifactor',div('meta',div('',el('dt',{},'Estado'),el('dd',{},status.enabled?'TOTP activo':'No configurado')),div('',el('dt',{},'Códigos'),el('dd',{},status.recovery_remaining+' disponibles')),div('',el('dt',{},'Período'),el('dd',{},status.period_seconds+' segundos'))),p(status.manager_policy?'La política exige MFA para la administración de identidades por gestores.':'MFA es opcional al inicio; una vez activado es obligatorio para iniciar sesión.','muted'));
  const flow=card(status.enabled?'Sustituir autenticador':'Configurar autenticador');
  function startForm(){
    const pwd=el('input',{type:'password',required:true,maxlength:'128',autocomplete:'current-password'});
    const proof=el('input',{type:'password',required:status.enabled,maxlength:'32',autocomplete:'one-time-code'});
    const submit=el('button',{class:'btn',type:'submit'},'Generar configuración');
    const form=el('form',{class:'form',submit:async e=>{e.preventDefault();submit.disabled=true;try{
      const data=await api('/mfa/start','POST',{password:pwd.value,...(status.enabled?{factor:proof.value.trim()}: {})});
      pwd.value='';proof.value='';if(!main.isConnected)return;confirmForm(data);
    }catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},el('label',{},'Contraseña actual',pwd),
      status.enabled?el('label',{},'TOTP nuevo o recuperación sin usar',proof):null,
      p(status.enabled?'El autenticador anterior seguirá activo hasta confirmar el nuevo. Para sustituirlo si lo perdiste necesitas otra prueba de recuperación válida.':'El alta exige tu contraseña y la prueba de posesión del nuevo autenticador.','muted'),submit);
    flow.replaceChildren(h2(status.enabled?'Sustituir autenticador':'Configurar autenticador'),form);
  }
  function confirmForm(data){
    const secret=el('input',{readonly:'readonly',type:'text',value:data.secret_base32,autocomplete:'off'});
    const code=el('input',{required:true,maxlength:'6',pattern:'[0-9]{6}',inputmode:'numeric',autocomplete:'one-time-code'});
    const submit=el('button',{class:'btn',type:'submit'},'Confirmar y activar');
    const form=el('form',{class:'form',submit:async e=>{e.preventDefault();submit.disabled=true;try{
      const out=await api('/mfa/confirm','POST',{enrollment:data.enrollment,code:code.value});secret.value='';data.secret_base32='';code.value='';recoveryScreen(out.recovery_codes);
    }catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},p('En tu aplicación de autenticación de aula, agrega una cuenta manual con clave Base32, TOTP, SHA-1, 6 dígitos y 30 segundos. No envíes la clave a un servicio externo.'),el('label',{},'Clave de configuración',secret),p('Vence: '+date(data.expires),'muted'),el('label',{},'Código del nuevo autenticador',code),div('actions',submit,btn('Cancelar',()=>{secret.value='';data.secret_base32='';startForm();},'secondary')));
    flow.replaceChildren(h2('Confirma el autenticador'),form);
  }
  startForm();main.append(div('grid',state,flow));
  if(status.enabled){
    const pwd=el('input',{type:'password',required:true,maxlength:'128',autocomplete:'current-password'}),code=el('input',{required:true,pattern:'[0-9]{6}',maxlength:'6',inputmode:'numeric',autocomplete:'one-time-code'});
    const submit=el('button',{class:'btn',type:'submit'},'Renovar códigos');
    const f=el('form',{class:'form',submit:async e=>{e.preventDefault();if(!confirm('¿Invalidar todos los códigos anteriores y cerrar sesiones?'))return;submit.disabled=true;try{
      const out=await api('/mfa/rotate','POST',{password:pwd.value,factor:code.value});pwd.value='';code.value='';recoveryScreen(out.recovery_codes);
    }catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},el('label',{},'Contraseña actual',pwd),el('label',{},'TOTP sin utilizar',code),submit);
    main.append(div('section',card('Renovar recuperación',p('Requiere el autenticador activo. Los códigos anteriores se invalidan; no hay desactivación de MFA ni recuperación sin pruebas de posesión.'),f)));
  }
}
async function audit(main){
  main.append(header('Auditoría','Eventos del ámbito autorizado y comprobación de la cadena HMAC.'));
  const data=await api('/audit');const results=card('Verificación de integridad',p(manager()?'Comprueba enlaces, secuencias y HMAC del tenant (hasta 5.000 eventos).':'La verificación completa está reservada al gestor.'));
  if(manager()){const b=btn('Verificar cadena',async()=>{b.disabled=true;try{const r=await api('/audit/check');feedback(r.status==='valid'?'Cadena válida: '+r.checked+' eventos. No sustituye un ancla externa.':r.status==='limit'?'Límite de verificación local alcanzado.':'Cadena inconsistente.',r.status==='valid'?'success':'error');}catch(err){feedback(err.message,'error');}finally{b.disabled=false;}});results.append(div('actions',b));}
  main.append(results,div('section',card('Últimos 100 eventos',eventTable(data,true))));
}
async function monitor(main){
  main.append(header('Monitoreo','Métricas derivadas de auditoría, sin revelar actividad de otros tenants.'));
  const d=await api('/overview');main.append(div('cards',metric('Disponibilidad',d.ready?'Listo':'No listo','Consulta de estado'),metric('Eventos',d.events,'Ámbito autorizado'),metric('Intenciones',d.intents,'Registros'),metric('Tipos de evento',d.series.length,'Agrupación registrada')),div('grid',card('Actividad registrada',bars(d.series)),card('Alcance',p('Este panel no representa latencia, CPU, disponibilidad histórica ni métricas globales. El endpoint Prometheus es interno.'),div('actions',btn('Actualizar',()=>navigate('monitor'),'secondary')))));
}
function drillWidget(){const box=card('Ensayo de recuperación y aislamiento',p('Crea una base y claves efímeras, opera exclusivamente con datos nuevos, cifra un respaldo y restaura en cuarentena. No toca la instancia en uso.'));const out=div('section');const run=btn('Ejecutar ensayo',async()=>{run.disabled=true;out.replaceChildren(p('Ejecutando controles…'));try{const d=await api('/drills/restore','POST');out.replaceChildren(div('stack',d.checks.map(x=>div('checkitem',el('span',{class:x.ok?'good':'bad'},x.ok?'✓':'×'),el('span',{},x.label))),p('Tamaño del respaldo sintético: '+d.bytes+' bytes.')));feedback(d.ok?'Ensayo aprobado.':'Ensayo con controles fallidos.',d.ok?'success':'error');}catch(err){out.replaceChildren();feedback(err.message,'error');}finally{run.disabled=false;}},'',!manager());box.append(div('actions',run),!manager()?p('Operación reservada al gestor.','muted'):null,out);return box;}
function backupView(main){main.append(header('Continuidad y recuperación','Prueba restauración sin intervenir datos activos.'),div('grid',drillWidget(),card('Procedimiento operativo',p('La copia completa de una instancia exige acceso operativo separado. Nunca se descarga desde un tenant.'),el('pre',{class:'pre'},'python -m app.cli backup copia.enc\npython -m app.cli ledger supresiones.json\npython -m app.cli restore copia.enc supresiones.json candidato.db'),p('Los comandos son para el sandbox local. Candidato RESTORE_PENDING; validar antes de una promoción manual.','muted'))));}
function compliance(main){main.append(header('Cumplimiento','Evidencias de aula y controles pendientes para una salida real a producción.'),card('Matriz de madurez',table(['Control','Estado','Evidencia o pendiente'],[['Separación de tenants',pill('Local'),'ACL y ensayo 404'],['Cifrado de documentos',pill('Local'),'AES-GCM y versiones'],['Cadena de auditoría',pill('Local'),'Verificación HMAC; ancla externa pendiente'],['Continuidad',pill('Local'),'Restore aislado en cuarentena'],['Administración de acceso',pill('Local'),'Roles acotados y revocación de sesiones'],['Segundo factor TOTP',pill('Local'),'Prueba de posesión y recuperación de un uso'],['Identidad federada',pill('Pendiente'),'IdP, WebAuthn y recuperación supervisada'],['PostgreSQL / RLS',pill('Pendiente'),'Pruebas staging'],['Firma legal',pill('Pendiente'),'Análisis jurídico, flujo y evidencias'],['Gobierno y privacidad',pill('Pendiente'),'Evaluación jurídica, clasificación y contratos'],['Distribución / operación',pill('Pendiente'),'CI, carga, monitoreo y respuesta a incidentes']])));}
function labs(main){main.append(header('Laboratorios','Practica los controles del proyecto con datos sintéticos.'),div('grid',drillWidget(),card('Practicar en la aplicación',div('stack',p('1. Crea un documento de operaciones y uno de RRHH.'),p('2. Prueba una nueva versión y revisa el hash.'),p('3. Registra una intención confirmada; repite el envío para verificar idempotencia.'),p('4. Busca palabras y consulta la auditoría.'),p('5. Cierra sesión e ingresa como otro rol o tenant para observar restricciones.'),div('actions',btn('Ir a documentos',()=>navigate('documents'))))),card('Pruebas reproducibles',el('pre',{class:'pre'},'python -m unittest discover -s tests -v'),p('Usa los laboratorios escritos del módulo 32 para inspeccionar contratos, excepciones y amenazas. Los tests de CLI no se ejecutan a través de la interfaz.'))));}
async function assetsView(main){
  main.append(header('Activos y agentes','Inventario por organización y telemetría de laboratorio autenticada.'));
  if(!manager()){main.append(card('Acceso restringido',p('Solo gestores pueden administrar y consultar el inventario.')));return;}
  const stats=div('cards'), secret=div('section'), inventory=card('Inventario'), list=div(''), detail=card('Detalle',p('Selecciona un activo.'));
  const label=el('input',{required:true,maxlength:'60',placeholder:'vm-laboratorio-01',autocomplete:'off'});
  const submit=el('button',{class:'btn',type:'submit'},'Registrar activo');
  const percent=v=>v==null?'—':v+'%';
  const when=v=>v==null?'—':date(v);
  function reveal(r){
    const field=el('input',{type:'text',readonly:'readonly',value:r.agent_token,autocomplete:'off',spellcheck:'false','aria-label':'Credencial de agente de una sola visualización'});
    secret.replaceChildren(card('Credencial emitida',p('Guárdala en el archivo privado del agente. No se volverá a mostrar. No pegues el valor en comandos, chats ni logs.'),field,btn('Ocultar y eliminar de la pantalla',()=>{field.value='';secret.replaceChildren();},'secondary')));
  }
  const form=el('form',{class:'form',submit:async e=>{e.preventDefault();submit.disabled=true;try{const r=await api('/assets','POST',{label:label.value.trim()});if(!main.isConnected)return;label.value='';reveal(r);await load();feedback('Activo registrado. Guarda la credencial antes de navegar.','success');}catch(err){feedback(err.message,'error');}finally{submit.disabled=false;}}},el('label',{},'Etiqueta ficticia',label),submit);
  async function load(){
    const d=await api('/assets');if(!main.isConnected)return;
    const rows=d.assets;
    stats.replaceChildren(metric('Activos',rows.length,'Cuota: '+d.limit),metric('Reportando',rows.filter(x=>['reported','attention','critical'].includes(x.state)).length,'Últimos 180 segundos'),metric('Sin reporte',rows.filter(x=>['pending','stale'].includes(x.state)).length,'Pendientes u obsoletos'),metric('Críticos',rows.filter(x=>x.state==='critical').length,'Reglas locales'));
    list.replaceChildren(table(['Activo','Estado','Último reporte','Memoria','Disco','Detalle'],rows.map(x=>[x.label,pill(x.state),when(x.last_received),percent(x.latest?.memory_used_pct),percent(x.latest?.disk_used_pct),btn('Abrir',()=>open(x.id),'secondary small')])));
  }
  async function open(id){
    try{
      const d=await api('/assets/'+id);if(!main.isConnected)return;const x=d.asset,m=x.latest;
      const controls=div('actions',btn(x.enabled?'Rotar credencial':'Habilitar con nueva credencial',()=>change(x,'rotate'),'secondary'),btn('Deshabilitar',()=>change(x,'disable'),'danger',!x.enabled));
      const metrics=table(['Métrica','Valor'],[['Modo',m?.mode??'—'],['Última recepción',when(x.last_received)],['Carga normalizada por CPU',percent(m?.load_per_cpu_pct)],['Memoria usada',percent(m?.memory_used_pct)],['Disco usado',percent(m?.disk_used_pct)],['Días certificado',m?.cert_days_remaining??'—'],['SSH (config. estática)',m?.ssh_password_auth??'—'],...Object.entries(m?.services??{}).map(([k,v])=>[k,labels[v]||v])]);
      detail.replaceChildren(h2(x.label),pill(x.state),controls,metrics,h2('Hallazgos de la última muestra'),table(['Regla','Severidad'],x.findings.map(f=>[labels[f.code]||f.code,pill(f.severity)]),'No hay hallazgos según las reglas actuales. No demuestra seguridad.'),h2('Historial · últimas 48 muestras'),table(['Recibida','Modo','Secuencia','Memoria','Disco'],d.samples.map(r=>[when(r.received),r.payload.mode,r.sequence,percent(r.payload.memory_used_pct),percent(r.payload.disk_used_pct)])));
    }catch(err){feedback(err.message,'error');}
  }
  async function change(x,action){
    if(!confirm(action==='rotate'?'¿Invalidar la credencial actual y emitir otra?':'¿Revocar el agente? Se conservará su historial acotado.'))return;
    try{const r=await api('/assets/'+x.id+'/'+action,'POST',{expected_revision:x.revision});if(!main.isConnected)return;secret.replaceChildren();if(r.agent_token)reveal(r);await load();await open(x.id);feedback('Cambio registrado.','success');}catch(err){feedback(err.message,'error');}
  }
  inventory.append(form,div('actions',btn('Actualizar',()=>load().catch(e=>feedback(e.message,'error')),'secondary')),list);
  main.append(stats,secret,div('split',inventory,detail),p('Sin canales de ejecución remota. Reportar no equivale a estar seguro. Muestras sintéticas de forma predeterminada.','muted'));await load();
}
async function socView(main){
  main.append(header('Centro SOC','Gestión de hallazgos y casos de laboratorio por organización.'));
  if(!manager()&&actor?.role!=='editor'){main.append(card('Acceso restringido',p('No tienes acceso a casos SOC.')));return;}
  const stats=div('cards'), queue=card('Cola de casos'), tableBox=div(''), detail=card('Detalle del caso',p('Selecciona un caso para revisar evidencia y seguimiento.')), summary=div('section'), policyBox=div('section'), notices=card('Notificaciones internas');
  const filter=el('select',{'aria-label':'Filtrar casos'},...[['open_cases','Casos abiertos'],['all','Todos'],['critical','Prioridad crítica'],['resolved','Cerrados']].map(([v,n])=>el('option',{value:v},n)));
  let model=null,selected=null,requestNo=0;
  function priority(v){return el('span',{class:'soc-severity sev-'+v},labels[v]||v);}
  function renderQueue(){
    if(!model)return;
    const rows=model.cases.filter(x=>filter.value==='all'||(filter.value==='resolved'?x.workflow==='resolved':filter.value==='critical'?x.workflow!=='resolved'&&x.peak==='critical':x.workflow!=='resolved'));
    tableBox.replaceChildren(table(['Activo / regla','Prioridad','Estado','Responsable','Abrir'],rows.map(x=>[div('',el('strong',{},x.asset_label),p(labels[x.rule]||x.rule,'muted')),priority(x.peak),div('',pill(x.workflow),p(labels[x.signal]||x.signal,'muted')),x.owner_login||'Sin asignar',btn('Abrir',()=>open(x.id),'secondary small')]),'No hay casos en esta vista.'));
  }
  filter.addEventListener('change',renderQueue);
  async function load(){
    const d=await api('/soc');if(!main.isConnected)return;model=d;
    const active=d.cases.filter(x=>x.workflow!=='resolved'),critical=active.filter(x=>x.peak==='critical'),unassigned=active.filter(x=>!x.owner),closed=d.cases.length-active.length;
    stats.replaceChildren(metric('Casos abiertos',active.length,'Sin cierre'),metric('Prioridad crítica',critical.length,'Severidad máxima observada'),metric('Sin responsable',unassigned.length,'Casos activos'),metric('Cerrados',closed,'Historial disponible'));
    const groups=new Map();for(const x of active){const g=groups.get(x.asset_label)||{active:0,critical:0,unknown:0};g.active++;if(x.peak==='critical')g.critical++;if(x.signal==='unknown')g.unknown++;groups.set(x.asset_label,g);}
    summary.replaceChildren(card('Exposición operativa por activo',p('Conteos de casos, no puntuación de riesgo ni diagnóstico de intrusión.','muted'),table(['Activo','Abiertos','Críticos','Señal desconocida'],[...groups].map(([k,v])=>[k,v.active,v.critical,v.unknown]),'Sin casos abiertos visibles.'),manager()?p('Cuota de casos: '+d.cases.length+' / '+d.case_limit+' · evaluaciones sin registrar por saturación: '+d.overflow.n,d.overflow.n?'bad':'muted'):null));
    notices.replaceChildren(h2('Notificaciones internas'),table(['Fecha','Activo / regla','Evento'],d.notifications.map(n=>[date(n.stamp),btn(n.asset_label+' · '+(labels[n.rule]||n.rule),()=>open(n.incident),'secondary small'),labels[n.kind]||n.kind]),'Sin notificaciones.'),p('Últimos 20 eventos relevantes visibles. No se envían mensajes externos.','muted'));
    renderQueue();if(manager())renderRules(d);
  }
  async function mutate(id,path,body){
    try{await api('/soc/'+id+'/'+path,'POST',body);if(!main.isConnected)return;await load();await open(id);feedback('Cambio registrado.','success');}catch(err){feedback(err.message,'error');}
  }
  async function open(id){
    const n=++requestNo;selected=id;
    try{
      const d=await api('/soc/'+id);if(!main.isConnected||n!==requestNo)return;const x=d.case;
      const next={open:'acknowledged',acknowledged:'investigating',investigating:'resolved'}[x.workflow],controls=div('actions');
      const meta=table(['Campo','Valor'],[['Estado',pill(x.workflow)],['Señal',pill(x.signal)],['Prioridad máxima',priority(x.peak)],['Severidad última',priority(x.severity)],['Responsable',x.owner_login||'Sin asignar'],['Observaciones',x.occurrences],['Apertura',date(x.opened_at)],['Última observación positiva',date(x.last_seen)],['Resolución',x.resolution?labels[x.resolution]:'—']]);
      if(next){
        const allowed=next!=='resolved'||['clear','inactive'].includes(x.signal);
        controls.append(btn(next==='resolved'?'Cerrar caso':next==='acknowledged'?'Reconocer caso':'Iniciar investigación',()=>{const confirmClose=next==='resolved'?confirm(x.signal==='inactive'?'¿Cerrar como retirado, sin recuperación verificada?':'¿Cerrar con recuperación observada?'):false;if(next==='resolved'&&!confirmClose)return;mutate(id,'transition',{expected_revision:x.revision,workflow:next,confirm:confirmClose});},'',!allowed));
        if(manager()){
          const owner=el('select',{'aria-label':'Responsable'},el('option',{value:''},'Sin asignar'),model.assignees.map(u=>el('option',{value:u.id},u.login)));
          owner.value=x.owner??'';controls.append(el('label',{},'Asignación',owner),btn('Guardar responsable',()=>mutate(id,'assign',{expected_revision:x.revision,owner:owner.value||null}),'secondary'));
        }
        const actionSelect=el('select',{'aria-label':'Acción correctiva'},['capacity_review','service_health_review','certificate_review','configuration_review','connectivity_review','evidence_review','validate_retest'].map(v=>el('option',{value:v},labels[v])));
        const outcome=el('select',{'aria-label':'Resultado'},['planned','completed','blocked'].map(v=>el('option',{value:v},labels[v])));
        controls.append(el('label',{},'Acción declarada (no ejecuta nada)',actionSelect),el('label',{},'Resultado declarado',outcome),btn('Registrar acción',()=>mutate(id,'action',{expected_revision:x.revision,action:actionSelect.value,outcome:outcome.value}),'secondary'));
        if(next==='resolved'&&!allowed)controls.append(p('Cierre bloqueado hasta recuperación observada o retirada explícita de la señal.','muted'));
      }
      function evidence(title,e,digest){return div('soc-evidence',h2(title),table(['Campo','Valor'],[['Evaluación',date(e.evaluated_at)],['Modo',e.mode||'—'],[e.source==='siem'?'Evento de referencia':'Muestra',e.sample_no||'—'],...(e.source==='siem'?[['Cobertura declarada',e.coverage?'Suficiente para ventana':'Incompleta'],['Referencias SIEM',e.event_refs?.join(', ')||'—']]:[]),['Señal',pill(e.signal)],['Valor',JSON.stringify(e.value)],['Umbral',JSON.stringify(e.threshold)],['Revisión de política',e.policy_revision]]),p('SHA-256 · '+digest,'mono muted'));}
      detail.replaceChildren(h2(x.asset_label+' · '+(labels[x.rule]||x.rule)),meta,controls,evidence('Primera evidencia',x.first_evidence,x.first_evidence_sha256),evidence('Última evaluación registrada',x.last_evidence,x.last_evidence_sha256),h2('Cronología'),p('Integridad local verificada. Registros conservados: '+d.events.length+' de '+x.event_index+'.','muted'),table(['Fecha','Evento','Detalle'],d.events.map(e=>[date(e.stamp),labels[e.kind]||e.kind,el('pre',{class:'pre'},JSON.stringify(e.details,null,2))]),'No hay eventos.'));
    }catch(err){if(n===requestNo)feedback(err.message,'error');}
  }
  function renderRules(d){
    const cfg=d.rules;
    const fields=[['disk_warning','Disco advertencia (%)',50,98],['disk_critical','Disco crítico (%)',51,100],['memory_warning','Memoria advertencia (%)',50,100],['load_warning','Carga por CPU (%)',100,1000],['certificate_warning_days','Días certificado',1,90],['stale_seconds','Sin comunicación (s)',90,3600],['correlation_min','Señales coincidentes mínimas',2,4]];
    const nums=fields.map(([key,title,min,max])=>[key,el('input',{type:'number',required:true,min,max,step:'1',value:cfg[key],'aria-label':title}),title]);
    const codes=['disk_capacity','memory_pressure','load_pressure','certificate_expiry','ssh_password_auth','metrics_unknown','agent_stale','required_service','multiple_signals'];
    const checks=codes.map(k=>[k,el('input',{type:'checkbox',checked:cfg.enabled.includes(k)})]);
    const services=['ssh','nginx','postgres','docker'].map(k=>[k,el('input',{type:'checkbox',checked:cfg.required_services.includes(k)})]);
    const save=el('button',{type:'submit',class:'btn'},'Guardar reglas');
    const form=el('form',{class:'form',submit:async e=>{e.preventDefault();save.disabled=true;try{const config={...Object.fromEntries(nums.map(([k,n])=>[k,Number(n.value)])),enabled:checks.filter(([,n])=>n.checked).map(([k])=>k),required_services:services.filter(([,n])=>n.checked).map(([k])=>k)};await api('/soc/rules','PUT',{expected_revision:d.rules_revision,config});await load();if(selected)await open(selected);feedback('Reglas actualizadas y evaluadas.','success');}catch(err){feedback(err.message,'error');}finally{save.disabled=false;}}},div('soc-rule-grid',nums.map(([,n,title])=>el('label',{},title,n))),h2('Reglas activas'),div('soc-rule-grid',checks.map(([k,n])=>el('label',{class:'checkbox'},n,labels[k]||k))),h2('Servicios requeridos'),p('Sólo selecciona unidades que deban reportar activas en los activos de aula.'),div('soc-rule-grid',services.map(([k,n])=>el('label',{class:'checkbox'},n,k))),save);
    policyBox.replaceChildren(card('Política de detección · revisión '+d.rules_revision,p('Reglas declarativas acotadas. Cambiar la política no ejecuta acciones en un servidor.'),form));
  }
  queue.append(div('toolbar',filter,btn('Actualizar',async()=>{try{await load();if(selected)await open(selected);}catch(err){feedback(err.message,'error');}},'secondary'),manager()?btn('Evaluar activos',async()=>{try{const r=await api('/soc/sweep','POST');await load();if(selected)await open(selected);feedback('Evaluación completada: '+r.assets+' activos, '+r.opened+' casos nuevos.','success');}catch(err){feedback(err.message,'error');}}):null),tableBox);
  main.append(stats,summary,div('split',queue,detail),div('section',notices),policyBox);
  await load();
}
async function historyPanel(main,overview){
  const when=v=>v==null?'—':date(v);
  const panel=card('Historial continuo'),status=div('metrics'),controls=div('actions'),results=div(''),query=div('siem-filters'),resilienceArea=div('resilience-panel');
  panel.append(p('Búsqueda unificada de evidencia sintética caliente, pendiente y archivada. El historial se conserva desde la activación.','muted'),status,controls,resilienceArea,query,results);
  main.append(panel);
  let revision=0,cursor=null,seq=0;
  const seconds=el('input',{type:'number',min:'900',max:'86400',step:'1','aria-label':'Retención caliente en segundos'});
  const quota=el('input',{type:'number',min:'128',max:'2000',step:'1','aria-label':'Límite caliente'});
  const source=el('select',{'aria-label':'Fuente histórica'},el('option',{value:''},'Todas'),...[...new Set(overview.catalog.map(x=>x.source))].map(x=>el('option',{value:x},labels[x]||x)));
  const code=el('select',{'aria-label':'Evento histórico'},el('option',{value:''},'Todos'),...overview.catalog.map(x=>el('option',{value:x.code},labels[x.code]||x.code)));
  const asset=el('select',{'aria-label':'Activo histórico'},el('option',{value:''},'Todos'),...overview.assets.map(a=>el('option',{value:a.id},a.label)));
  const from=el('input',{type:'datetime-local','aria-label':'Desde recepción'}),to=el('input',{type:'datetime-local','aria-label':'Hasta recepción'});
  const next=btn('Siguiente página',()=>search(cursor),'secondary',true);
  async function search(before=null){
    const id=++seq;
    try{
      const q=new URLSearchParams({limit:'25'});
      if(before)q.set('before',String(before));
      for(const [key,field] of [['source',source],['code',code],['asset',asset]])if(field.value)q.set(key,field.value);
      if(from.value)q.set('received_from',String(Math.floor(new Date(from.value).getTime()/1000)));
      if(to.value)q.set('received_to',String(Math.floor(new Date(to.value).getTime()/1000)));
      const d=await api('/siem/history/events?'+q);
      if(!panel.isConnected||id!==seq)return;
      cursor=d.next_before;next.disabled=!cursor;
      results.replaceChildren(table(['Nº / recepción','Activo','Fuente / evento','Estado','Integridad'],d.events.map(e=>[div('',el('strong',{},e.event_no),p(when(e.received),'muted')),overview.assets.find(a=>a.id===e.asset)?.label||e.asset,div('',el('strong',{},labels[e.code]||e.code),p(labels[e.source]||e.source,'muted')),e.tier==='hot'?'Caliente':e.tier==='pending'?'Pendiente de sellado':'Archivo confirmado','Verificada localmente']),'Sin coincidencias históricas.'),div('actions',btn('Primera página',()=>search(),'secondary'),next,p(d.events.length+' registros','muted')));
    }catch(e){results.replaceChildren(p(e.message));next.disabled=true;}
  }
  async function load(){
    const d=await api('/siem/history/status');
    if(!panel.isConnected)return;
    status.replaceChildren();controls.replaceChildren();resilienceArea.replaceChildren();query.replaceChildren();results.replaceChildren();
    if(!d.available){status.append(p('Extensión no disponible. '+(d.active?'Política activa: revisa el almacén antes de operar.':'Instalación opcional según runbook.'),'muted'));return;}
    status.append(p(d.storage_mode==='dual-s3'?'Custodia dual S3 · 2 copias requeridas para confirmar; scrub verifica ambas.':'Custodia local · una copia; no WORM.','muted'));
    status.append(metric('Generación criptográfica',d.crypto_generation===0?'Legado v1':d.crypto_generation,'Generación activa; no certifica las claves antiguas'));
    if(d.active&&d.storage_mode==='dual-s3'){
      const health=div(''),check=btn('Comprobar resiliencia',async()=>{
        check.disabled=true;
        health.replaceChildren(p('Comprobando hasta cuatro lotes recientes…','muted'));
        try{
          const x=await api('/siem/history/resilience');
          const title={HOLD:'HOLD',DEGRADED:'Degradado',EXPIRING:'Retención próxima a vencer',EMPTY:'Sin lotes',OBSERVED:'Observados sin incidencias'}[x.state]||'Desconocido';
          health.replaceChildren(p(title+' · '+x.scanned+' de '+x.total_batches+' lotes · '+(x.complete?'inventario completo':'muestra parcial')+' · '+when(x.at)),
            table(['Réplica','Verificados','Próximos a vencer','No disponibles','HOLD'],Object.entries(x.replicas).map(([k,r])=>[k.toUpperCase(),r.ok,r.expiring,r.unavailable,r.hold])),
            p('Vencimiento mínimo observado: '+when(x.earliest_retention)+' · Sin reparación automática. No certifica RPO/RTO.','muted'));
        }catch(e){health.replaceChildren(p(e.message));}finally{check.disabled=false;}
      },'secondary');
      controls.append(check);resilienceArea.append(health);
    }
    revision=d.policy?.revision||0;seconds.value=d.policy?.hot_seconds||86400;quota.value=d.policy?.hot_limit||2000;
    if(d.active){
      status.append(metric('Pendientes',d.pending,'Máximo '+d.outbox_cap),metric('Archivados',d.indexed,'Máximo '+d.history_cap),metric('Lotes',d.batches,'Confirmados'),metric('Conciliación',d.reconciled?'Cuadra':'HOLD',d.capacity_hold?'Capacidad agotada':'Conteos de metadatos; no scrub completo'));
      status.append(p('Podados antes de activar: '+d.policy.prior_pruned+' · cursor de activación: '+d.policy.activation_cursor+(d.oldest_pending?' · pendiente más antiguo: '+when(d.oldest_pending):''),'muted'));
    }else status.append(p('Desactivado. Al activar, las futuras podas se conservan en la cola histórica; no se recuperan podas anteriores.','muted'));
    const save=btn(d.active?'Actualizar política':'Activar archivo',async()=>{
      if(!window.confirm('Confirmar política de retención sintética. No existe eliminación automática del historial ni desactivación en esta versión.'))return;
      save.disabled=true;
      try{await api('/siem/history/policy','POST',{expected_revision:revision,hot_seconds:Number(seconds.value),hot_limit:Number(quota.value)});await load();feedback('Política histórica guardada.','success');}
      catch(e){feedback(e.message,'error');}finally{save.disabled=false;}
    });
    controls.append(el('label',{},'Segundos calientes',seconds),el('label',{},'Eventos calientes',quota),save,btn('Actualizar estado',load,'secondary'));
    if(d.active){
      query.append(el('label',{},'Activo',asset),el('label',{},'Fuente',source),el('label',{},'Evento',code),el('label',{},'Desde',from),el('label',{},'Hasta',to),btn('Buscar histórico',()=>search()));
      await search();
    }
  }
  await load();
}
async function siemView(main){
  let historyOverview=null;
  main.append(header('Explorador SIEM','Eventos normalizados de laboratorio, cola persistente y correlación temporal.'));
  if(!manager()){main.append(card('Acceso restringido',p('Sólo el gestor puede consultar eventos. Los editores conservan acceso a casos SOC asignados.')));return;}
  const stats=div('cards'), healthBox=div('section'), operational=div('section'), list=card('Eventos normalizados'), result=div(''), detail=card('Detalle del evento',p('Selecciona un registro para verificar su evidencia.')), rulesBox=div('section');
  const mode=el('select',{'aria-label':'Procedencia'},el('option',{value:''},'Todas'),el('option',{value:'synthetic'},'Simulada'),el('option',{value:'local_vm'},'Exportación local'));
  const source=el('select',{'aria-label':'Fuente'}), code=el('select',{'aria-label':'Evento'}), asset=el('select',{'aria-label':'Activo'});
  const hours=el('select',{'aria-label':'Ventana de búsqueda'},...[1,4,12,24].map(v=>el('option',{value:v},v+' h')));hours.value='24';
  const prev=btn('Página anterior',()=>{if(history.length>1){history.pop();search(history[history.length-1]);}},'secondary small',true);
  const next=btn('Página siguiente',()=>{if(cursor){history.push(cursor);search(cursor);}},'secondary small',true);
  let history=[null],cursor=null,searchId=0;
  const when=v=>v==null?'—':date(v);
  const severity=v=>el('span',{class:'soc-severity sev-'+v},labels[v]||v);
  function options(node,items,placeholder){const v=node.value;node.replaceChildren(el('option',{value:''},placeholder),items.map(([x,n])=>el('option',{value:x},n)));if(items.some(([x])=>x===v))node.value=v;}
  async function load(){
    const d=await api('/siem');if(!main.isConnected)return;
    historyOverview=d;
    const pending=d.queue.pending?.n||0,held=d.queue.held?.n||0;
    stats.replaceChildren(metric('Indexados',d.retained,'Ventana caliente '+(d.limits.retention_seconds/60)+' min · máximo '+d.limits.events),metric('Pendientes',pending,'Lotes en cola'),metric('Retenidos por revisión',held,'Lotes no procesables'),metric('Casos SIEM abiertos',d.case_open,'Consultar Centro SOC'));
    const statusNames={not_started:'Sin ejecución',recent:'Ciclo reciente',backoff:'Espera por fallo',stale:'Sin dato reciente',clock:'Reloj incoherente',awaiting:'Sin primer lote',inactive:'Inactivo',held:'Retenido',pending:'Por indexar',synthetic:'Simulado',unreported:'Sin reporte vigente',degraded:'Degradado declarado',declared_drained:'Archivos al día (declarado)',drained:'Al día',backlog:'Atraso',partial:'Línea parcial',not_sampled:'Sin muestreo'};
    const w=d.worker;
    healthBox.replaceChildren(div('grid',card('Worker SIEM',
      pill(statusNames[w.state]||w.state),table(['Indicador','Valor'],[['Último intento',when(w.last_attempt)],['Último éxito',when(w.last_success)],['Próximo turno',when(w.next_due)],['Ciclos exitosos',w.cycles],['Fallos acumulados',w.failures],['Fallos consecutivos',w.failure_streak],['Duración del último ciclo',w.last_duration_ms+' ms'],['Último error',w.last_error||'—']]),p('Estado del último ciclo confirmado; no prueba que el proceso esté vivo en este instante.','muted')),
      card('Supervisión de colectores',table(['Activo','Estado','Último lote','Pend. / retenidos'],d.collectors.map(x=>[x.label,statusNames[x.state]||x.state,when(x.last_received),x.pending+' / '+x.held]),'Sin activos.'),
      p('Los reportes son declaraciones del lector de archivos. No acreditan cobertura del productor.','muted'))),
      card('Progreso por fuente (último reporte indexado)',table(['Activo','Fuente','Reporte','Estado','Leídos','Ignorados','Inválidos','Bytes pendientes','Rotaciones'],d.collectors.flatMap(x=>x.sources.map(r=>[x.label,labels[r.source]||r.source,x.report_age_seconds==null?'—':x.report_age_seconds+' s',statusNames[r.state]||r.state,r.seen,r.ignored,r.invalid,r.remaining_bytes==null?'—':r.remaining_bytes,r.rotations])),'Sin reportes locales v2.')));
    options(source,[...new Set(d.catalog.map(x=>x.source))].map(x=>[x,labels[x]||x]),'Todas las fuentes');
    options(code,d.catalog.map(x=>[x.code,labels[x.code]||x.code]),'Todos los eventos');
    options(asset,d.assets.map(x=>[x.id,x.label]),'Todos los activos');
    const delay=(name,x)=>[name,x.mean_seconds==null?'—':x.mean_seconds+' s',x.n];
    operational.replaceChildren(div('grid',card('Procesamiento',p('Última evaluación: '+when(d.stats.last_tick)),p('Total procesado: '+d.stats.processed_events+' registros · '+d.stats.processed_batches+' lotes.'),p('Registros podados: '+d.stats.pruned+'.'),p('Indexados tras más de 300 s: '+d.pipeline.late+' de '+d.pipeline.n+' retenidos.'),p('Latencia media de indexación: '+(d.pipeline.mean_seconds==null?'—':d.pipeline.mean_seconds+' s')+'.'),p('Cobertura degradada por cuota: '+(d.stats.gap_until>=d.now?'Sí, hasta '+when(d.stats.gap_until):'No detectada'),d.stats.gap_until>=d.now?'bad':'muted'),table(['Fuente','Procedencia','Registros'],d.sources.map(x=>[labels[x.source]||x.source,x.mode==='local_vm'?'Local declarada':'Simulada',x.n]),'Sin registros.')),card('Tiempos operativos del SOC',table(['Medida','Media','Casos'],[delay('Recepción → apertura',d.metrics.receipt_to_case),delay('Apertura → reconocimiento',d.metrics.ack),delay('Apertura → cierre',d.metrics.resolution)]),p('Sólo casos con timestamps disponibles. No mide comienzo real de ataques ni SLA; abiertos sin cierre no se incluyen.','muted'),btn('Abrir Centro SOC',()=>navigate('soc'),'secondary'))),card('Cola · primeras 20 entradas',table(['Activo','Secuencia','Recepción','Estado','Motivo'],d.queue_preview.map(q=>[q.asset_label,q.sequence,when(q.received),pill(q.state),q.reason||'—']),'Cola vacía.')));
    rulesBox.replaceChildren(card('Reglas temporales de esta versión',table(['Regla','Ventana','Condición'],[['Fallos de autenticación','120 s','≥ 5; crítica ≥ 12'],['HTTP 5xx','120 s','≥ 5; crítica ≥ 20'],['Fallos en varias fuentes','300 s','≥ 2 fuentes y ≥ 3 fallos'],['Cambio + servicio detenido','300 s','Ambos tipos presentes']]),p('Coexistencia en el mismo activo y generación; no implica intrusión ni causalidad. Umbrales cerrados de aula.','muted')));
  }
  async function search(before=null){
    const n=++searchId,q=new URLSearchParams({hours:hours.value,limit:'50'});
    if(mode.value)q.set('mode',mode.value);if(source.value)q.set('source',source.value);if(code.value)q.set('code',code.value);if(asset.value)q.set('asset',asset.value);if(before)q.set('before',String(before));
    try{
      const d=await api('/siem/events?'+q);if(!main.isConnected||n!==searchId)return;cursor=d.next_before;
      result.replaceChildren(table(['Nº / recepción','Activo','Fuente / evento','Severidad','Cantidad','Detalle'],d.events.map(e=>[div('',el('strong',{},e.event_no),p(when(e.received),'muted')),e.asset_label,div('',el('strong',{},labels[e.code]||e.code),p((labels[e.source]||e.source)+' · '+(e.mode==='local_vm'?'Local declarada':'Simulada'),'muted')),severity(e.severity),e.count,btn('Ver',()=>open(e.event_no),'secondary small')]),'No hay eventos para estos filtros.'),div('actions',prev,next,p(d.events.length+' registros en esta página','muted')));
      prev.disabled=history.length<=1;next.disabled=!cursor;
    }catch(err){feedback(err.message,'error');}
  }
  async function open(no){
    try{
      const d=await api('/siem/events/'+no);if(!main.isConnected)return;const e=d.event;
      detail.replaceChildren(h2(labels[e.code]||e.code),severity(e.severity),p('Integridad local verificada · registro '+e.event_no,'muted'),table(['Campo','Valor'],[['Activo',e.asset_label],['Fuente',labels[e.source]||e.source],['Procedencia',e.mode==='local_vm'?'Exportación local declarada':'Simulada'],['Categoría',labels[e.category]||e.category],['Cantidad declarada',e.count],['Observado por emisor',when(e.observed)],['Recibido',when(e.received)],['Indexado',when(e.processed)],['Lote',e.batch_seq],['Posición',e.offset_no]]),p('SHA-256 · '+d.sha256,'mono muted'),p('Sólo proyección normalizada. No se almacena texto del registro. La procedencia declarada no certifica autenticidad de origen.','muted'));
    }catch(err){feedback(err.message,'error');}
  }
  const apply=btn('Buscar',()=>{history=[null];search();});
  const process=btn('Procesar cola',async()=>{process.disabled=true;try{const d=await api('/siem/process','POST');await load();history=[null];await search();feedback('Lotes '+d.batches+' · eventos '+d.events+' · casos nuevos '+d.opened+' · retenidos '+d.held,'success');}catch(e){feedback(e.message,'error');}finally{process.disabled=false;}});
  list.append(div('siem-filters',el('label',{},'Activo',asset),el('label',{},'Procedencia',mode),el('label',{},'Fuente',source),el('label',{},'Evento',code),el('label',{},'Recibido en',hours)),div('actions',apply),result);
  main.append(stats,div('actions',process,btn('Actualizar',async()=>{try{await load();history=[null];await search();}catch(e){feedback(e.message,'error');}},'secondary')),healthBox,operational,div('split',list,detail),rulesBox,p('El ACK del emisor confirma cola, no detección. El worker autónomo puede operar en instancia de aula; también existe tick manual. No ejecuta acciones en servidores. Los checkpoints locales no certifican cobertura.','muted'));
  await load();await search();
  if(historyOverview&&main.isConnected)await historyPanel(main,historyOverview);
}
const renderers={overview,documents,signature,search,users,mfa:mfaView,audit,monitor,assets:assetsView,soc:socView,siem:siemView,backup:backupView,compliance,labs};
async function navigate(id){if(!actor)return loginScreen();page=renderers[id]?id:'overview';const seq=++generation;const main=shell();try{await renderers[page](main);}catch(err){if(seq===generation&&actor)feedback(err.message,'error');}}
try{actor=await api('/me');await navigate('overview');}catch{loginScreen();}

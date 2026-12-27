// Candidato de aceptación visual: fixture nuevo local, CA del laboratorio y pin SPKI.
const {chromium}=require(process.env.LAB32_PLAYWRIGHT||'playwright');
const fs=require('node:fs'),https=require('node:https'),assert=require('node:assert/strict');
const dir=process.env.LAB32_BROWSER_ROOT,pin=process.env.LAB32_BROWSER_PIN;
if(!dir||!pin)throw Error('Faltan LAB32_BROWSER_ROOT y LAB32_BROWSER_PIN');
const users=JSON.parse(fs.readFileSync(dir+'/data-credentials.json','utf8')),ca=fs.readFileSync(dir+'/tls/ca.pem');
function push(token){
 const observed_at=Math.floor(Date.now()/1000);
 const body=JSON.stringify({schema_version:1,sequence:1,mode:'synthetic',events:[{source:'linux',code:'linux_auth_failure',observed_at,count:6},{source:'application',code:'application_auth_failure',observed_at,count:3},{source:'collector',code:'collector_checkpoint',observed_at,count:1}]});
 return new Promise((resolve,reject)=>{const req=https.request('https://127.0.0.1:9443/agent/v1/events',{method:'POST',ca,headers:{Authorization:'Agent '+token,'Content-Type':'application/json','Content-Length':Buffer.byteLength(body)}},res=>{res.resume();res.on('end',()=>res.statusCode===200?resolve():reject(Error('queue status '+res.statusCode)));});req.on('error',reject);req.setTimeout(5000,()=>req.destroy(Error('timeout')));req.end(body);});
}
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.LAB32_CHROMIUM||undefined,args:['--ignore-certificate-errors-spki-list='+pin]});
 const context=await browser.newContext({viewport:{width:1440,height:900}}),page=await context.newPage(),errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 async function login(name){
  await page.getByLabel('Usuario',{exact:true}).fill(name);
  await page.getByLabel('Contraseña',{exact:true}).fill(users.find(r=>r.login===name).password);
  await page.getByRole('button',{name:'Ingresar al laboratorio'}).click();
  await page.getByRole('heading',{name:'Panel general'}).waitFor();
 }
 async function go(name){await page.getByRole('button',{name,exact:true}).click();await page.getByRole('heading',{name,exact:true,level:1}).waitFor();}
 try{
  await page.goto('https://127.0.0.1:9443/');await login('lab-a-manager');await go('Activos y agentes');
  await page.getByLabel('Etiqueta ficticia').fill('vm-browser-siem');await page.getByRole('button',{name:'Registrar activo'}).click();
  const field=page.getByLabel('Credencial de agente de una sola visualización');await field.waitFor();await push(await field.inputValue());
  await page.getByRole('button',{name:'Ocultar y eliminar de la pantalla'}).click();
  await go('Explorador SIEM');await page.getByRole('row').filter({hasText:'vm-browser-siem'}).waitFor();await page.getByRole('button',{name:'Procesar cola'}).click();
  await page.getByRole('row').filter({hasText:'Autenticación Linux fallida'}).waitFor();
  await page.getByLabel('Fuente',{exact:true}).selectOption('linux');
  await page.getByRole('button',{name:'Buscar',exact:true}).click();
  await page.getByRole('row').filter({hasText:'Autenticación Linux fallida'}).getByRole('button',{name:'Ver',exact:true}).click();
  await page.getByText('Integridad local verificada',{exact:false}).waitFor();
  await page.getByRole('button',{name:'Abrir Centro SOC'}).click();
  await page.getByRole('row').filter({hasText:'Ráfaga de fallos de autenticación'}).first().waitFor();
  await page.getByRole('button',{name:'Cerrar sesión'}).click();await login('lab-a-reader');await go('Explorador SIEM');
  await page.getByRole('heading',{name:'Acceso restringido'}).waitFor();
  assert.deepEqual(errors,[]);console.log('PASS_SIEM_BROWSER_FIXTURE');
 }finally{await browser.close();}
})().catch(e=>{console.error('HOLD_SIEM_BROWSER:',e.message);process.exitCode=1;});

// Aceptación visual v1.6: exportación local propia, CA y pin SPKI efímeros.
const {chromium}=require(process.env.LAB32_PLAYWRIGHT||'playwright');
const fs=require('node:fs'),https=require('node:https'),assert=require('node:assert/strict');
const dir=process.env.LAB32_BROWSER_ROOT,pin=process.env.LAB32_BROWSER_PIN;
if(!dir||!pin)throw Error('Faltan LAB32_BROWSER_ROOT y LAB32_BROWSER_PIN');
const users=JSON.parse(fs.readFileSync(dir+'/data-credentials.json','utf8')),ca=fs.readFileSync(dir+'/tls/ca.pem');
function push(token){
 const {spawnSync}=require('node:child_process'),path=require('node:path');
 const input=dir+'/exports',state=dir+'/collector-state',tokenPath=dir+'/collector-token';
 fs.mkdirSync(input,{mode:0o700});fs.mkdirSync(state,{mode:0o700});
 fs.writeFileSync(tokenPath,token,{mode:0o600,flag:'wx'});
 const observed_at=new Date().toISOString();
 const raw=JSON.stringify({timestamp:observed_at,event:'auth_failure',message:'PRIVATE_TEST_CANARY'})+'\n';
 fs.writeFileSync(input+'/application.jsonl',raw.repeat(6),{mode:0o600,flag:'wx'});
 const result=spawnSync(process.env.LAB32_PYTHON||'python',['-m','app.agent_logs','--authorized-isolated-linux-vm',
  '--input-dir',input,'--state-dir',state,'--token-file',tokenPath,'--ca',dir+'/tls/ca.pem','--source','application.jsonl'],{encoding:'utf8'});
 if(result.status!==0)throw Error('local collector failed: '+result.status);
 assert.equal(JSON.parse(result.stdout).seen,6);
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
  await page.getByLabel('Etiqueta ficticia').fill('vm-browser-logs');await page.getByRole('button',{name:'Registrar activo'}).click();
  const field=page.getByLabel('Credencial de agente de una sola visualización');await field.waitFor();push(await field.inputValue());
  await page.getByRole('button',{name:'Ocultar y eliminar de la pantalla'}).click();
  await go('Explorador SIEM');await page.getByRole('row').filter({hasText:'vm-browser-logs'}).waitFor();await page.getByRole('button',{name:'Procesar cola'}).click();
  await page.getByRole('row').filter({hasText:'Autenticación aplicación fallida'}).first().waitFor();
  await page.getByLabel('Fuente',{exact:true}).selectOption('application');
  await page.getByLabel('Procedencia',{exact:true}).selectOption('local_vm');
  await page.getByRole('button',{name:'Buscar',exact:true}).click();
  await page.getByRole('row').filter({hasText:'Autenticación aplicación fallida'}).first().getByRole('button',{name:'Ver',exact:true}).click();
  await page.getByText('Integridad local verificada',{exact:false}).waitFor();
  await page.getByText('Exportación local declarada',{exact:true}).waitFor();
  assert.equal(await page.getByText('PRIVATE_TEST_CANARY',{exact:false}).count(),0);
  await page.getByLabel('Procedencia',{exact:true}).selectOption('synthetic');
  await page.getByRole('button',{name:'Buscar',exact:true}).click();
  await page.getByText('No hay eventos para estos filtros.').waitFor();
  await page.getByRole('button',{name:'Abrir Centro SOC'}).click();
  await page.getByRole('row').filter({hasText:'Ráfaga de fallos de autenticación'}).first().waitFor();
  await page.getByRole('button',{name:'Cerrar sesión'}).click();await login('lab-a-reader');await go('Explorador SIEM');
  await page.getByRole('heading',{name:'Acceso restringido'}).waitFor();
  assert.deepEqual(errors,[]);console.log('PASS_LOCAL_LOGS_BROWSER_FIXTURE');
 }finally{await browser.close();}
})().catch(e=>{console.error('HOLD_LOCAL_LOGS_BROWSER:',e.message);process.exitCode=1;});

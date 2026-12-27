const {chromium}=require(process.env.LAB32_PLAYWRIGHT||'playwright');
const fs=require('node:fs');
const https=require('node:https');
const assert=require('node:assert/strict');
const dir=process.env.LAB32_BROWSER_ROOT,pin=process.env.LAB32_BROWSER_PIN;
if(!dir||!pin)throw Error('Faltan LAB32_BROWSER_ROOT y LAB32_BROWSER_PIN');
const rows=JSON.parse(fs.readFileSync(dir+'/data-credentials.json','utf8'));
const ca=fs.readFileSync(dir+'/tls/ca.pem');
function push(token){
  const body=JSON.stringify({schema_version:1,sequence:1,observed_at:Math.floor(Date.now()/1000),mode:'synthetic',uptime_seconds:3600,cpu_count:2,load_per_cpu_pct:35,memory_used_pct:61,disk_used_pct:97,ssh_password_auth:'disabled',cert_days_remaining:45,services:{ssh:'active',nginx:'active',postgres:'active',docker:'unknown'}});
  return new Promise((resolve,reject)=>{const req=https.request('https://127.0.0.1:9443/agent/v1/heartbeat',{method:'POST',ca,headers:{Authorization:'Agent '+token,'Content-Type':'application/json','Content-Length':Buffer.byteLength(body)}},res=>{res.resume();res.on('end',()=>res.statusCode===200?resolve():reject(Error('heartbeat status '+res.statusCode)));});req.on('error',reject);req.setTimeout(5000,()=>req.destroy(Error('timeout')));req.end(body);});
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.LAB32_CHROMIUM||undefined,args:['--ignore-certificate-errors-spki-list='+pin]});
  const context=await browser.newContext({viewport:{width:1440,height:900}});
  const page=await context.newPage();const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  async function login(name){
    await page.getByLabel('Usuario',{exact:true}).fill(name);
    await page.getByLabel('Contraseña',{exact:true}).fill(rows.find(r=>r.login===name).password);
    await page.getByRole('button',{name:'Ingresar al laboratorio'}).click();
    await page.getByRole('heading',{name:'Panel general'}).waitFor();
  }
  async function go(name){await page.getByRole('button',{name,exact:true}).click();await page.getByRole('heading',{name,exact:true,level:1}).waitFor();}
  try{
    await page.goto('https://127.0.0.1:9443/');await login('lab-a-manager');
    await go('Activos y agentes');
    await page.getByLabel('Etiqueta ficticia').fill('vm-browser-soc');
    await page.getByRole('button',{name:'Registrar activo'}).click();
    const credential=page.getByLabel('Credencial de agente de una sola visualización');
    await credential.waitFor();const token=await credential.inputValue();
    await push(token);
    await page.getByRole('button',{name:'Ocultar y eliminar de la pantalla'}).click();
    await go('Centro SOC');await page.getByRole('row').filter({hasText:'vm-browser-soc'}).first().waitFor();
    await page.getByRole('row').filter({hasText:'Capacidad de disco'}).getByRole('button',{name:'Abrir'}).click();
    await page.getByRole('heading',{name:'Primera evidencia'}).waitFor();
    await page.getByRole('button',{name:'Reconocer caso'}).click();
    await page.getByRole('button',{name:'Iniciar investigación'}).waitFor();
    await page.getByLabel('Responsable',{exact:true}).selectOption({label:'lab-a-editor'});
    await page.getByRole('button',{name:'Guardar responsable'}).click();
    await page.getByText('Cambio registrado.',{exact:true}).waitFor();
    await page.getByRole('button',{name:'Cerrar sesión'}).click();
    await login('lab-a-editor');await go('Centro SOC');
    await page.getByRole('row').filter({hasText:'Capacidad de disco'}).getByRole('button',{name:'Abrir'}).click();
    await page.getByRole('heading',{name:'Primera evidencia'}).waitFor();
    assert.equal(await page.getByRole('button',{name:'Guardar reglas'}).count(),0);
    assert.equal(await page.getByRole('button',{name:'Guardar responsable'}).count(),0);
    assert.deepEqual(errors,[]);
    if(process.env.LAB32_SCREENSHOTS)await page.screenshot({path:process.env.LAB32_SCREENSHOTS+'/soc-editor.png',fullPage:true});
    console.log('PASS_SOC_BROWSER_FIXTURE');
  }finally{await browser.close();}
})().catch(e=>{console.error('HOLD_SOC_BROWSER:',e.message);process.exitCode=1;});

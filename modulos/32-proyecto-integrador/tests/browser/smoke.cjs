// Requiere Playwright y Chromium instalados localmente. Ejecutar con un sandbox nuevo.
// LAB32_BROWSER_PIN: SHA-256 SPKI del certificado EFÍMERO del laboratorio.
// Sin bypass general de errores TLS. No utilizar el pin de otro servidor.
const {chromium}=require(process.env.LAB32_PLAYWRIGHT||'playwright');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const dir=process.env.LAB32_BROWSER_ROOT;
const pin=process.env.LAB32_BROWSER_PIN;
if(!dir||!pin)throw Error('Faltan LAB32_BROWSER_ROOT y LAB32_BROWSER_PIN');
const users=JSON.parse(fs.readFileSync(dir+'/data-credentials.json','utf8'));
const password=name=>users.find(x=>x.login===name).password;
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.LAB32_CHROMIUM||undefined,args:['--ignore-certificate-errors-spki-list='+pin]});
  const context=await browser.newContext({viewport:{width:1440,height:900}});
  const page=await context.newPage();const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  async function login(name){
    await page.getByLabel('Usuario',{exact:true}).fill(name);
    await page.getByLabel('Contraseña',{exact:true}).fill(password(name));
    await page.getByRole('button',{name:'Ingresar al laboratorio'}).click();
    await page.getByRole('heading',{name:'Panel general'}).waitFor();
    await page.getByText('Documentos visibles',{exact:true}).waitFor();
  }
  const go=async(name)=>{await page.getByRole('button',{name,exact:true}).click();await page.getByRole('heading',{name,exact:true,level:1}).waitFor();};
  const screenshot=async(name)=>{if(process.env.LAB32_SCREENSHOTS)await page.screenshot({path:process.env.LAB32_SCREENSHOTS+'/'+name+'.png',fullPage:true});};
  try{
    await page.goto('https://127.0.0.1:9443/');
    await page.getByRole('heading',{name:'Inicia sesión'}).waitFor();await screenshot('login');
    await login('lab-a-manager');
    const cookies=await context.cookies();const cookie=cookies.find(c=>c.name==='__Host-lab32');
    assert(cookie?.httpOnly&&cookie?.secure&&cookie?.sameSite==='Strict');
    assert(!await page.evaluate(()=>document.cookie.includes('__Host-lab32')));
    await go('Documentos');
    await page.getByRole('button',{name:'Nuevo documento'}).click();
    await page.getByLabel('Contenido').fill('Ficticio alfa beta <img src=x onerror=alert(1)>');
    await page.getByRole('button',{name:'Crear documento'}).click();
    await page.getByText('Documento guardado.',{exact:true}).waitFor();
    assert.equal(await page.locator('.detail img').count(),0);
    await page.getByRole('button',{name:'Editar versión'}).click();
    await page.getByLabel('Contenido').fill('Ficticio contrato operaciones alfa');
    await page.getByRole('button',{name:'Guardar nueva versión'}).click();
    await page.getByText('Documento guardado.',{exact:true}).waitFor();
    await page.getByRole('button',{name:'Registrar intención'}).click();
    await page.getByText('Ficticio contrato operaciones alfa',{exact:true}).waitFor();
    await page.getByRole('checkbox').check();
    await page.getByRole('button',{name:'Registrar intención'}).click();
    await page.getByText(/^Intención registrada:/).waitFor();
    await page.getByRole('button',{name:'Registrar intención'}).click();
    await page.getByText(/^Intención ya registrada:/).waitFor();
    await go('Búsqueda RAG');
    await page.getByLabel('Consulta').fill('contrato');
    await page.getByRole('button',{name:'Buscar',exact:true}).click();
    await page.getByRole('button',{name:'Leer',exact:true}).waitFor();
    await page.getByRole('button',{name:'Leer',exact:true}).click();
    await page.getByText('Ficticio contrato operaciones alfa',{exact:true}).waitFor();
    await go('Usuarios y tenant');await page.getByText('lab-a-manager',{exact:true}).waitFor();
    await go('Auditoría');await page.getByRole('button',{name:'Verificar cadena'}).click();
    await page.getByText(/^Cadena válida:/).waitFor();
    await go('Monitoreo');await page.getByText('Tipos de evento',{exact:true}).waitFor();
    await page.getByRole('button',{name:'Continuidad',exact:true}).click();
    await page.getByRole('button',{name:'Ejecutar ensayo'}).click();
    await page.getByText('Ensayo aprobado.',{exact:true}).waitFor();
    await go('Cumplimiento');await go('Laboratorios');
    await go('Panel general');await page.getByText('Documentos visibles',{exact:true}).waitFor();await screenshot('dashboard');
    await page.setViewportSize({width:390,height:844});await screenshot('mobile');
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth));
    await page.getByRole('button',{name:'Cerrar sesión'}).click();
    await page.getByRole('heading',{name:'Inicia sesión'}).waitFor();
    await login('lab-b-reader');
    await go('Documentos');await page.getByText('Sin registros todavía.',{exact:true}).waitFor();
    assert.equal(await page.getByRole('button',{name:'Nuevo documento'}).count(),0);
    await page.getByRole('button',{name:'Cerrar sesión'}).click();
    await page.getByRole('heading',{name:'Inicia sesión'}).waitFor();
    assert.deepEqual(errors,[]);
    console.log('OK: login, cookie, XSS texto, documento, versión, idempotencia, búsqueda, usuarios, HMAC, métricas, restore, cumplimiento, labs, móvil, logout, tenant y rol.');
  }finally{await browser.close();}
})().catch(e=>{console.error(e.message);process.exitCode=1;});

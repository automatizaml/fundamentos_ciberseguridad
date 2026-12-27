// Prueba visual opt-in, Chromium con pin del certificado efímero propio.
// No captura pantallas de claves/códigos ni imprime secretos. Fixture separado nuevo.
const { chromium }=require(process.env.LAB32_PLAYWRIGHT||'playwright');
const fs=require('node:fs');
const {createHmac}=require('node:crypto');
const assert=require('node:assert/strict');
const dir=process.env.LAB32_BROWSER_ROOT,pin=process.env.LAB32_BROWSER_PIN;
if(!dir||!pin)throw Error('Falta configuración de laboratorio');
const reader=JSON.parse(fs.readFileSync(dir+'/data-credentials.json','utf8')).find(x=>x.login==='lab-a-reader');
function totp(base32){
  // Genera código sólo con la clave del fixture recién enrolado, mediante la biblioteca HMAC.
  const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ234567';
  let bits=0,carry=0,bytes=[];
  for(const ch of base32.replace(/=+$/,'')){carry=(carry<<5)|alphabet.indexOf(ch);bits+=5;if(bits>=8){bits-=8;bytes.push((carry>>bits)&255);}}
  const buf=Buffer.alloc(8);buf.writeBigUInt64BE(BigInt(Math.floor(Date.now()/30000)));
  const h=createHmac('sha1',Buffer.from(bytes)).update(buf).digest(),offset=h[h.length-1]&15;
  return String((h.readUInt32BE(offset)&0x7fffffff)%1000000).padStart(6,'0');
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.LAB32_CHROMIUM||undefined,
    args:['--ignore-certificate-errors-spki-list='+pin]});
  try{
    const ctx=await browser.newContext({viewport:{width:1280,height:900}}),page=await ctx.newPage();
    const errors=[];page.on('pageerror',()=>errors.push('pageerror'));
    async function login(factor){
      await page.getByLabel('Usuario',{exact:true}).fill(reader.login);
      await page.getByLabel('Contraseña',{exact:true}).fill(reader.password);
      if(factor)await page.getByLabel('Segundo factor (si está habilitado)',{exact:true}).fill(factor);
      await page.getByRole('button',{name:'Ingresar al laboratorio'}).click();
    }
    await page.goto('https://127.0.0.1:9443/');
    await login();
    await page.getByRole('heading',{name:'Panel general',exact:true}).waitFor();
    await page.getByRole('button',{name:'Seguridad de acceso',exact:true}).click();
    await page.getByLabel('Contraseña actual',{exact:true}).fill(reader.password);
    await page.getByRole('button',{name:'Generar configuración'}).click();
    const setup=await page.getByLabel('Clave de configuración').inputValue();
    await page.getByLabel('Código del nuevo autenticador').fill(totp(setup));
    await page.getByRole('button',{name:'Confirmar y activar'}).click();
    await page.getByRole('heading',{name:'Guarda tus códigos de recuperación'}).waitFor();
    assert.equal(await page.locator('.recovery-code').count(),8);
    const code=await page.locator('.recovery-code').first().textContent();
    await page.getByRole('checkbox').check();
    await page.getByRole('button',{name:'Volver a iniciar sesión'}).click();
    assert.equal(await page.locator('.recovery-code').count(),0);
    await login(code);
    await page.getByRole('heading',{name:'Panel general'}).waitFor();
    await page.getByRole('button',{name:'Seguridad de acceso',exact:true}).click();
    await page.getByText('7 disponibles',{exact:true}).waitFor();
    await page.getByRole('button',{name:'Cerrar sesión'}).click();
    await login(code);
    await page.getByText(/Segundo factor inválido/).waitFor();
    assert.deepEqual(errors,[]);
    console.log('OK: enrolamiento, recuperación, revocación y replay en navegador');
  }finally{await browser.close();}
})().catch(()=>{console.error('HOLD_BROWSER_MFA');process.exitCode=1;});

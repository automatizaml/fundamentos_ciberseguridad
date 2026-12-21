import assert from 'node:assert/strict';
import {test} from 'node:test';
import {ponerTexto,enlaceInterno,mismoOrigen} from './dom.mjs';
test('texto se asigna al sumidero fijo',()=>{
 const n={textContent:'',set innerHTML(_){throw new Error('no debe usar HTML');}};
 assert.equal(ponerTexto(n,'Informe <Q1> & cierre'),n);
 assert.equal(n.textContent,'Informe <Q1> & cierre');
});
test('tipo',()=>assert.throws(()=>ponerTexto({},1),TypeError));
test('tamaño',()=>assert.throws(()=>ponerTexto({},'a'.repeat(121)),TypeError));
test('ruta fija',()=>assert.equal(enlaceInterno('documentos'),'/portal/documentos'));
test('ruta no reconocida',()=>assert.throws(()=>enlaceInterno('otro'),TypeError));
test('origen igual',()=>assert.equal(mismoOrigen('https://portal.lab.test','https://portal.lab.test'),true));
test('host diferente',()=>assert.equal(mismoOrigen('https://portal.lab.test','https://api.lab.test'),false));
test('puerto diferente',()=>assert.equal(mismoOrigen('https://portal.lab.test','https://portal.lab.test:8443'),false));
test('fuera del fixture',()=>assert.equal(mismoOrigen('https://otro.lab.test','https://otro.lab.test'),false));

// Adaptador mínimo DOM. En Node se comprueba contrato con doble de nodo, no DOM real.
export function ponerTexto(nodo, dato) {
  if (typeof dato !== 'string' || dato.length < 1 || dato.length > 120) throw new TypeError('texto');
  nodo.textContent = dato;
  return nodo;
}
export function enlaceInterno(id) {
  const destinos = new Map([['inicio','/portal'], ['documentos','/portal/documentos']]);
  if (!destinos.has(id)) throw new TypeError('destino');
  return destinos.get(id);
}
export function mismoOrigen(a,b) {
  const permitidos = new Set(['https://portal.lab.test','https://api.lab.test','https://portal.lab.test:8443']);
  if (!permitidos.has(a) || !permitidos.has(b)) return false;
  return new URL(a).origin === new URL(b).origin;
}
if (process.argv[1] && process.argv[1].endsWith('/dom.mjs')) {
  const nodo={textContent:''};
  ponerTexto(nodo,'Informe <Q1> & cierre');
  console.log(JSON.stringify({texto:nodo.textContent, enlace:enlaceInterno('documentos'),mismo:mismoOrigen('https://portal.lab.test','https://api.lab.test')}));
}

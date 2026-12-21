# Plantillas de aula (18)

CSV con cabeceras, completar con datos ficticios. No añadir secretos, datos de clientes ni direcciones reales. Usa NO_OBSERVADO o PENDIENTE para evidencia ausente.

- [inventario](inventario.csv): activo,rol,distribucion,version,kernel,owner,entorno,estado
- [identidad](identidad.csv): sujeto,uid_simbolico,grupo,rol,proposito,fecha_revision
- [permisos](permisos.csv): objeto,owner,grupo,mode,acl,accion_legitima,accion_denegada,resultado
- [ssh](ssh.csv): actor,origen,destino,metodo,hostkey_verificada,contexto,resultado
- [sudo](sudo.csv): rol,comando_permitido,argumentos,owner_binario,positivo,negativo,estado
- [unit](unit.csv): unidad,directiva,esperado,observado,justificacion,estado
- [recursos](recursos.csv): unidad,recurso,unidad_medida,baseline,limite,pico,alerta
- [red](red.csv): origen,destino,protocolo,puerto,familia,identidad,capa,decision
- [mac](mac.csv): perfil,objeto,operacion,esperado,observado,estado
- [sysctl](sysctl.csv): clave,esperado,observado,persistencia,justificacion,estado
- [parches](parches.csv): paquete,edicion,aviso,instalado,corregido,aplicable,reboot,retest
- [auditoria](auditoria.csv): fuente,evento,objetivo,actor,retencion,volumen,perdidas
- [timeline](timeline.csv): evento,utc_original,boot,monotonico,incertidumbre,fuente,hecho_o_hipotesis
- [respaldo](respaldo.csv): id_copia,alcance,utc,punto,hash,restore,RPO,RTO,estado
- [cambio](cambio.csv): id_cambio,autorizador,ventana,consola,backup,canario,aborto,rollback,retest
- [excepciones](excepciones.csv): control,riesgo,justificacion,compensatorio,owner,vencimiento,estado
- [evidencia](evidencia.csv): id_control,herramienta,version,utc,metodo,resultado,limitacion,estado
- [gate](gate.csv): control,criticidad,oraculo_positivo,oraculo_negativo,estado,owner,siguiente_paso

# Plantillas (18)

Sólo encabezados CSV para datos sintéticos. No añadir secretos ni datos privados. Marcar pendiente si falta evidencia.

- [inventario](inventario.csv): activo,vm,engine,compose,arch,kernel,owner,estado
- [materiales](materiales.csv): commit,base_digest,plataforma,lock,toolchain,contexto
- [oci](oci.csv): index_digest,manifest_digest,config_digest,layer_digest,diffid,plataforma
- [runtime](runtime.csv): servicio,uid,gid,nnp,caps,seccomp,mac,readonly,estado
- [red](red.csv): origen,destino,protocolo,puerto,familia,necesidad,positivo,negativo
- [volume](volume.csv): servicio,fuente,tipo,destino,modo,owner,estado
- [secretos](secretos.csv): servicio,id_referencia,version,proposito,owner,vencimiento
- [recursos](recursos.csv): servicio,cpu,mem_mib,pids,pico,alerta,reserva
- [sbom](sbom.csv): digest,plataforma,generador,version,fecha,cobertura
- [vex](vex.csv): digest,componente,id_finding,estado,evidencia,autorizador,expiry
- [firma](firma.csv): digest,identidad,issuer,trust_root,verificacion,estado
- [procedencia](procedencia.csv): digest,source,builder,build_type,materials,verificado
- [ci](ci.csv): job,trigger,runner,permissions,secret_refs,output,estado
- [health](health.csv): servicio,endpoint_fixture,gracia,intervalo,timeout,retries,oraculo
- [restore](restore.csv): copia_id,punto_utc,alcance,digest,RPO,RTO,resultado
- [release](release.csv): revision,actual,nuevo,aprobador,canary,aborto,rollback,retest
- [evidencia](evidencia.csv): control,fecha_utc,herramienta,version,resultado,limite,owner
- [gate](gate.csv): control,criticidad,positivo,negativo,estado,excepcion,vencimiento,siguiente

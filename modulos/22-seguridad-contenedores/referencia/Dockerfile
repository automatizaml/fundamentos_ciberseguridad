# Sólo para sonda estática propia. No requiere imagen base externa.
FROM scratch
COPY --chown=0:0 --chmod=0555 probe /probe
USER 10001:10001
ENTRYPOINT ["/probe"]

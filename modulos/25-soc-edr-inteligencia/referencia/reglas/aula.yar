// Sólo texto inocuo de fixture, nunca explorar directorios ni muestras reales.
rule Aula25_ControlPositivo
{
    meta:
        purpose = "Coincidencia sobre texto artificial y control negativo"
    strings:
        $marker = "AULA25_CONTROL_POSITIVO" ascii
    condition:
        $marker and filesize < 128
}

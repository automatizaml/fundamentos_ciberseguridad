terraform {
  required_version = ">= 1.4.0"
}

variable "region_aula" {
  type    = string
  default = "cl-aula"
  validation {
    condition     = contains(["cl-aula", "region-b-aula"], var.region_aula)
    error_message = "Region simbolica fuera de perfil."
  }
}

variable "db_publica" {
  type    = bool
  default = false
}

variable "encrypted" {
  type    = bool
  default = true
}

# terraform_data: provider integrado de Terraform, dato ficticio.
# No representa un servicio de nube ni crea VMs, redes o bases.
resource "terraform_data" "intencion_aula" {
  input = {
    region    = var.region_aula
    db_public = var.db_publica
    encrypted = var.encrypted
  }

  lifecycle {
    precondition {
      condition     = !var.db_publica && var.encrypted
      error_message = "La intencion exige DB privada y cifrado."
    }
  }
}

output "intencion" {
  value = terraform_data.intencion_aula.input
}

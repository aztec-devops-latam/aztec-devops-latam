terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

resource "local_file" "nota" {
  filename = "${path.module}/hola.txt"
  content  = "Archivo creado por el provider local.\n"
}

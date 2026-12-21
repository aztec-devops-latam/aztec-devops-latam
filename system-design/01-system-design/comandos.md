# System Design 01 · Comandos por minuto

[Transcripción del episodio](https://aztecdevopslatam.live/system-design/introduccion/) · [Guía](README.md)

## Cómo preparar los ejemplos

Necesitas Python 3.10 o posterior. Si ya tienes el repositorio, entra directamente en la carpeta del episodio. Ejecuta los bloques desde esa carpeta.

```bash
git clone git@github.com:aztec-devops-latam/aztec-devops-latam.git
cd aztec-devops-latam/system-design/01-system-design
```

El catálogo de prueba ya incluye 30 artistas. Puedes hacer todas las búsquedas sin instalar paquetes.

## 00:14 · Guardar el catálogo completo

```bash
python3 01_eager_loading/main.py Coldplay --albums
```

Anota el valor de «Retenida» y los álbumes que devuelve. [Ver la carga completa](01_eager_loading/artists.py).

## 01:07 · Conservar solo el índice

```bash
python3 02_lazy_loading/main.py Coldplay --albums
```

Compara los resultados con los de la primera ejecución. El [índice de artistas](02_lazy_loading/artists.py) conserva nombres e identificadores. Al buscar a Coldplay se vuelve a leer su ficha.

## 01:30 · Seguir una búsqueda en el proyecto original del laboratorio

```bash
python3 03_unstructured/main.py
```

Prueba con Coldplay y luego con un nombre inexistente. Pulsa Enter en una línea vacía para salir.

## 02:18 · Repetir la búsqueda con MVC

```bash
python3 04_mvc_refactor/main.py
```

Prueba los mismos nombres. ¿Dónde cambiarías la lectura de datos si el catálogo pasara a una base de datos? [Revisar el modelo](04_mvc_refactor/model.py).

## 11:49 · Inspeccionar el provider local

Con Terraform CLI instalado y acceso a Internet, revisa el [recurso local](05_terraform_examples/local_file/main.tf). El plan muestra qué archivo se crearía.

```bash
cd 05_terraform_examples/local_file
terraform init
terraform validate
terraform plan
cd ../..
```

## 12:22 · Comparar curl y HCL

```bash
cat 05_terraform_examples/aws_s3/curl_s3_example.sh
cat 05_terraform_examples/aws_s3/main.tf
```

Estos comandos solo muestran la [petición con curl](05_terraform_examples/aws_s3/curl_s3_example.sh) y la [declaración en HCL](05_terraform_examples/aws_s3/main.tf). No necesitas credenciales para leerlas. HCL significa HashiCorp Configuration Language.

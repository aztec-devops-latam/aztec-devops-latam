# System Design 01 · Diseñar sistemas es aprender a tomar decisiones

Para mostrar los álbumes de un artista, ¿cuánto del catálogo necesitas mantener en memoria?

En este episodio partimos de una aplicación de música en Python. Probamos dos formas de leer el mismo catálogo, medimos la memoria que ocupa cada una y reorganizamos el código para poder cambiar el almacenamiento sin reescribir el menú.

[Transcripción por capítulos](https://aztecdevopslatam.live/system-design/introduccion/) · [Comandos por minuto](comandos.md)

## Busca tu primer artista

Necesitas **Python 3.10 o posterior**. Los ejemplos usan la biblioteca estándar e incluyen un [catálogo de prueba](data/) con 30 artistas y dos álbumes ficticios por artista.

Desde la raíz del repositorio, ejecuta lo siguiente. Usa la misma carpeta para los demás ejemplos.

```bash
cd system-design/01-system-design
python3 01_eager_loading/main.py Coldplay --albums
```

Después de las métricas de memoria verás estas líneas.

```text
Coldplay -> artist_01
2021-04-12 Demo 1-1
2022-04-12 Demo 1-2
```

El identificador `artist_01` conecta la [ficha del artista](data/artists/artist_01.json) con su [lista de álbumes](data/albums/artist_01.json).

## Compara el uso de memoria

```bash
python3 01_eager_loading/main.py "Artista 02" --albums
python3 02_lazy_loading/main.py "Artista 02" --albums
```

Ambos programas devuelven los mismos álbumes. ¿Qué cambia antes de hacer la primera búsqueda?

| Estrategia | Al iniciar | Al buscar |
| --- | --- | --- |
| [Carga completa (*eager loading*)](01_eager_loading/artists.py) | Guarda todas las fichas en una lista. | Recorre la lista hasta encontrar el nombre. |
| [Carga bajo demanda (*lazy loading*)](02_lazy_loading/artists.py) | Lee todas las fichas para construir un índice de nombres e identificadores. | Busca el identificador en el índice y vuelve a abrir la ficha elegida. |

Compara el valor **Retenida**. Indica cuánta memoria de las asignaciones que rastrea Python sigue en uso justo antes de la consulta. **Pico** indica el máximo durante la carga. Estas cifras cubren solo una parte de la memoria del proceso y pueden variar entre equipos.

El índice ahorra memoria porque descarta las biografías después de leerlas. A cambio, cada consulta vuelve a leer una ficha del disco. Si dos artistas compartieran nombre, ¿cómo cambiarías el índice?

## Sigue una consulta desde el menú

```bash
python3 03_unstructured/main.py
python3 04_mvc_refactor/main.py
```

En cada menú prueba `Coldplay`, `Artista 02` e `Inexistente`. Pulsa Enter con la línea vacía para salir del primero y pasar al segundo. Repite para terminar.

En la [primera versión](03_unstructured/), las funciones de búsqueda también imprimen resultados. En la [versión inspirada en MVC](04_mvc_refactor/), sigue el recorrido de una consulta por tres archivos.

1. La [vista](04_mvc_refactor/main.py) pide el nombre y muestra los álbumes.
2. El [controlador](04_mvc_refactor/controller.py) coordina la búsqueda.
3. El [modelo](04_mvc_refactor/model.py) lee los archivos JSON.

Si mañana el catálogo se mudara a PostgreSQL, ¿qué partes del programa podrías conservar?

## Explora Terraform

El [ejemplo local](05_terraform_examples/local_file/main.tf) declara un archivo llamado `hola.txt`. Para inspeccionar el plan necesitas Terraform CLI y acceso al registro de proveedores durante la instalación inicial.

```bash
cd 05_terraform_examples/local_file
terraform init
terraform validate
terraform plan
cd ../..
```

Busca `local_file.nota` en el plan. Estos comandos permiten revisar los cambios sin crear `hola.txt`.

Para comparar dos formas de crear un bucket de S3, lee la [declaración de Terraform](05_terraform_examples/aws_s3/main.tf) y la [solicitud directa con curl](05_terraform_examples/aws_s3/curl_s3_example.sh). Puedes estudiar ambos archivos sin una cuenta de AWS. Aplicar esa configuración o ejecutar el script con `--crear` puede crear recursos reales y generar costos.

[Volver a los episodios](../../README.md)

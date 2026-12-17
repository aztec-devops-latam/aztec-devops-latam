# Publicar el episodio de Shebang

El HTML se genera desde el README del episodio, comandos.md, los ejemplos, el SRT y los capítulos. La página funciona sin servicios externos. Solo carga el reproductor de YouTube al solicitarlo.

En `config.json` completa `github` con el propietario y repositorio reales separados por una barra, `youtube_id` con los once caracteres del identificador del video y `creditos` con una lista de textos aprobados por sus autores. Por ejemplo, cada entrada puede incluir el nombre público, el aporte y la referencia del PR. Sin identificador de video se puede leer y descargar el material. Los enlaces de GitHub se deducen en un sitio de proyecto bajo github.io, pero para el dominio personalizado conviene definirlos expresamente.

Ejecuta desde la raíz del repositorio con Python 3.12.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r sitio/requirements.txt
python sitio/generar.py
bash comprobar.sh
git diff --check
```

Abre `docs/index.html`, busca EPOCHSECONDS, copia un comando, descarga las dos versiones de myscript.sh y comprueba los enlaces. Sube los cambios de origen y la página generada en el mismo PR. El sitio se publica desde `main`, carpeta `/docs`. Para actualizar la guía, edita las fuentes y vuelve a generar el HTML.

La opción `--local` crea una segunda vista privada en la carpeta hermana `Lanzamiento`. Esta vista espera el MP4 de producción en la carpeta hermana Shebang-T2. La publicación se limita a `docs`.

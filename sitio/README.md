# Publicar el episodio de Shebang

## Publicación automática

En GitHub, selecciona **Settings → Pages → Build and deployment → Source → GitHub Actions** una sola vez. Usa la dirección gratuita del proyecto, sin configurar un dominio personalizado.

El flujo [Publicar en GitHub Pages](../.github/workflows/pages.yml) comprueba los ejemplos y genera el sitio en cada pull request hacia `main`. Cuando los cambios llegan a `main`, publica el resultado en [GitHub Pages](https://aztec-devops-latam.github.io/aztec-devops-latam/). Si activas Pages después del primer push, abre **Actions → Publicar en GitHub Pages → Run workflow** y elige `main`.

El flujo genera el sitio en una carpeta temporal limpia. Solo publica los archivos que escribe el generador. La versión actual incluye el episodio de Shebang. Para incorporar otros episodios habrá que ampliar el generador.

## Vista previa local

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

Abre `docs/index.html`, busca EPOCHSECONDS, copia un comando, descarga las dos versiones de myscript.sh y comprueba los enlaces. Edita las fuentes para cambiar la página. El flujo reconstruye el HTML en cada publicación, aunque la vista previa de `docs/` no se haya actualizado.

La opción `--local` crea una segunda vista privada en la carpeta hermana `Lanzamiento`. Esta vista espera el MP4 de producción en la carpeta hermana Shebang-T2. La publicación se limita a `docs`.

# Comandos de Fundamentos 01 · Shebang

## Preparar una copia temporal

Desde la raíz del repositorio, abre Bash y prepara un directorio temporal. Así puedes repetir la edición del video sin cambiar los archivos de Git. Si descargaste un ZIP, `chmod` restaura los permisos necesarios en la copia.

```bash
bash
```

```bash
cd fundamentos/01-shebang
episodio="$PWD"
taller=$(mktemp -d)
cp sin-shebang/myscript.sh echo.sh tiempo.sh mac.sh portable.sh "$taller/"
cd "$taller"
chmod +x ./*.sh
```

Ejecuta los bloques de tu plataforma en esta carpeta. Cuando cambies de shell, espera a que aparezca el nuevo prompt antes de continuar.

## 00:36 · La primera ejecución en Bash

```bash
cat myscript.sh
./myscript.sh
```

## 02:58 · Una TTY por pestaña

Ejecuta la primera línea en una pestaña y la segunda en otra.

```bash
tty
tty
```

## 03:43 · Shell de inicio y shell actual

```bash
echo $SHELL
echo $0
```

## 03:52 · El mismo padre para dos procesos

Ejecuta las tres líneas desde el mismo shell interactivo.

```bash
echo $$
bash -c 'echo $PPID'
sh -c 'echo $PPID'
```

## 04:16 · Bash en macOS

```bash
command -v bash
/bin/bash --version | head -2
```

## 04:26 · Bash en Linux

```bash
cat /etc/os-release | head -1
/bin/bash --version | head -1
```

## 04:33 · Arreglos asociativos en Bash 4 o posterior

```bash
declare -A entorno
entorno[region]="latam"
echo "${entorno[region]}"
```

## 05:11 · Mayúsculas en macOS

```bash
echo "shebang blog post medium" > file.txt
CAT FILE.TXT
ECHO $SHELL
```

## 05:20 · Mayúsculas en Linux

Usa la copia temporal. En Linux es normal que fallen `CAT` y `ECHO`.

```bash
echo "shebang blog post medium" > file.txt
CAT FILE.TXT
ECHO $SHELL
```

## 05:40 · Entrar en Bash y regresar

El `exit` es para salir del Bash que acabas de abrir.

```bash
echo $SHELL
/bin/bash
echo $0
exit
echo $0
```

## 06:27 · Versión, permisos y ejecución en Bash

```bash
bash --version | head -1
ls -l myscript.sh
./myscript.sh
```

## 06:41 · Comparar echo en sh y Bash

```bash
/bin/sh -c 'echo -n "hello"'; echo
/bin/bash -c 'echo -n "hello"'; echo
```

## 06:58 · Elegir el salto de línea

```bash
printf '%s' 'hello'; echo
printf '%s\n' 'hello'
```

## 07:06 · El mismo archivo desde dos shells

Ejecuta las líneas una por una. El último `exit` te devuelve al shell inicial.

```bash
cat echo.sh
/bin/sh
./echo.sh; echo
exit
/bin/bash
./echo.sh; echo
exit
```

## 08:28 · Seguir una ejecución en Linux

```bash
strace -e execve bash -c ./myscript.sh
```

## 08:37 · El comando que se explica por partes

Opcional. La prueba anterior basta para seguir el video. Esta variante requiere permisos de administrador y puede registrar argumentos sensibles. Úsala solo en un shell de laboratorio sin datos privados. Para detenerla, revisa `jobs`, usa `fg` si es el único trabajo y pulsa Ctrl+C.

```bash
sudo strace -Tfp $$ 2>&1 | grep -E 'execve' &
```

## 09:58 · Añadir el shebang en Linux

GNU sed modifica la copia de `myscript.sh`. Empieza con el archivo sin shebang y ejecuta el bloque una vez.

```bash
cat myscript.sh
sed -i '1i#!/bin/bash' myscript.sh
cat myscript.sh
strace -e execve bash -c ./myscript.sh
```

## 11:02 · Dos versiones en macOS

La segunda ruta corresponde a la instalación de Homebrew de la demostración.

```bash
/bin/bash --version | head -1
/opt/homebrew/bin/bash --version | head -1
```

## 11:27 · Tiempo Unix en Bash 5

```bash
echo $EPOCHSECONDS
echo $EPOCHREALTIME
```

## 11:37 · Las mismas variables en Bash 3.2

En macOS, si `/bin/bash` es Bash 3.2, consulta sus variables.

```bash
/bin/bash -c 'printf "%s\n" "$BASH_VERSION" "$EPOCHSECONDS" "$EPOCHREALTIME"'
```

## 11:45 · Comparar con Bash 5

Usa la ruta de Bash 5 que verificaste en tu equipo.

```bash
/opt/homebrew/bin/bash -c 'printf "%s\n" "$BASH_VERSION" "$EPOCHSECONDS" "$EPOCHREALTIME"'
```

## 12:04 · La espera en Linux

```bash
./tiempo.sh
```

## 12:09 · La espera en macOS

```bash
head -2 tiempo.sh
./tiempo.sh
```

## 12:44 · Localizar Bash en macOS

```bash
which -a bash
/opt/homebrew/bin/bash --version | head -1
```

## 12:54 · Elegir una ruta fija

Requiere `/opt/homebrew/bin/bash`. Se vuelve a crear `mac.sh` en la copia temporal.

```bash
sed '1s|/bin/bash|/opt/homebrew/bin/bash|' tiempo.sh > mac.sh
chmod +x mac.sh; head -1 mac.sh
./mac.sh
```

## 13:36 · Configurar zsh en macOS

Paso opcional. Para editar el perfil, abre otra pestaña con zsh. Puedes probarlo sin editar tu perfil con `PATH="/opt/homebrew/bin:$PATH" ./portable.sh`. Si quieres conservar el cambio, comprueba antes que esa ruta existe y guarda una copia de tu perfil. En `vi`, usa `i` para insertar la línea de [zshrc.example](zshrc.example) en un renglón propio. Pulsa Esc, escribe `:wq` y pulsa Enter. Ejecuta `source` solo si confías en el contenido de ese archivo.

```bash
vi ~/.zshrc
```

Dentro de `vi` agrega esta línea una sola vez.

```bash
export PATH="/opt/homebrew/bin:$PATH"
```

De vuelta en zsh, ejecuta lo siguiente.

```bash
source ~/.zshrc
command -v bash
```

## 13:47 · Crear la variante con env

Vuelve a la pestaña de Bash con la copia temporal.

```bash
head -1 tiempo.sh
sed '1s|/bin/bash|/usr/bin/env bash|' tiempo.sh > portable.sh
chmod +x portable.sh; head -1 portable.sh
```

## 13:53 · Ejecutar en los dos equipos

Repite este bloque una vez en macOS y otra en Linux.

```bash
command -v bash
./portable.sh
```

Si sigues en el shell donde preparaste el taller, vuelve a la carpeta del episodio con `cd "$episodio"`. Los archivos originales siguen intactos.

## Comprobar los ejemplos

Desde la raíz del repositorio, ejecuta `bash comprobar.sh`. En Linux con `strace` también se comprueban las dos respuestas de `execve`. Con Docker puedes correr las pruebas de Linux desde macOS. La primera ejecución descarga una imagen de Debian e instala `strace` dentro del contenedor temporal. El repositorio queda montado en modo de solo lectura.

```bash
docker run --rm -v "$PWD:/repo:ro" -w /repo debian:bookworm-slim \
  bash -c 'apt-get update -qq && apt-get install -y -qq strace && bash comprobar.sh'
```

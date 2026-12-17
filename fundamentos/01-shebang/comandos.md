# Comandos de Fundamentos 01 · Shebang

[Volver a la guía y preparar la copia temporal](README.md#el-mismo-archivo-antes-y-después)

Los minutos corresponden al inicio de la escritura en la edición T2. Ejecuta cada línea en la plataforma indicada. Los cambios de shell son interactivos. Espera a ver el nuevo prompt antes de escribir el siguiente comando. Las pruebas usan la carpeta temporal de la guía. Los errores de `CAT` y `ECHO` en Linux son parte del ejemplo.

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

En pantalla usamos un contenedor desechable. El primer comando sobrescribe `/tmp/file.txt` si existe. En tu equipo utiliza la variante con rutas relativas de la guía.

```bash
echo "shebang blog post medium" > /tmp/file.txt
CAT /tmp/FILE.TXT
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

Al terminar, escribe `exit` una vez para volver al shell inicial.

```bash
cat echo.sh
/bin/sh
./echo.sh; echo
exit
/bin/bash
./echo.sh; echo
```

## 08:28 · Seguir una ejecución en Linux

```bash
strace -e execve bash -c ./myscript.sh
```

## 08:37 · El comando que se explica por partes

Variante opcional de las diapositivas. La prueba anterior es suficiente para reproducir el resultado. Esta variante requiere permisos de administrador, sigue el shell actual y sus hijos y puede registrar argumentos sensibles. Úsala solo en un shell propio de laboratorio sin datos privados. `2>&1` une standard error con standard output. `&` deja el trabajo en segundo plano. Al terminar, identifica el trabajo con `jobs`, tráelo al frente con `fg` si es el único y detén la traza con Ctrl+C.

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

```bash
echo $BASH_VERSION
echo "$EPOCHSECONDS"
echo "$EPOCHREALTIME"
```

## 11:45 · Comparar con Bash 5

```bash
echo $BASH_VERSION
echo "$EPOCHSECONDS"
echo "$EPOCHREALTIME"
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

Paso opcional. Puedes probarlo sin editar tu perfil con `PATH="/opt/homebrew/bin:$PATH" ./portable.sh`. Si quieres conservar el cambio, comprueba antes que esa ruta existe y guarda una copia de tu perfil. En `vi`, usa `i` para insertar la línea de [zshrc.example](zshrc.example) en un renglón propio. Pulsa Esc, escribe `:wq` y pulsa Enter. Ejecuta `source` solo si confías en el contenido de ese archivo.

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

Se vuelve a crear `portable.sh` en la copia temporal.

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

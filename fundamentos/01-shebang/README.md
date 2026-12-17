# Fundamentos 01 · ¿Por qué funciona un script sin shebang?

Le quité la primera línea a un script, lo ejecuté desde Bash y apareció el mismo mensaje de siempre. ¿Entonces para qué escribir `#!/bin/bash`? En Linux, `strace` nos deja ver un error que Bash resolvió antes de que llegara a la terminal.

[Comandos del video por minuto](comandos.md) · [Artículo original en inglés](https://medium.com/@jcroyoaun/a-deeper-view-into-the-shebang-for-linux-scripting-4a26395df49d)

## El mismo archivo antes y después

| En el video | Archivo del repositorio | Qué cambia |
| --- | --- | --- |
| 00:00 | [sin-shebang/myscript.sh](sin-shebang/myscript.sh) | El primer renglón empieza con `if`. |
| 07:06 | [echo.sh](echo.sh) | Otro script sin shebang. Prueba `echo -n`. |
| 09:57 | [con-shebang/myscript.sh](con-shebang/myscript.sh) | Se añade `#!/bin/bash`. El resto del archivo es idéntico. |
| 11:51 | [tiempo.sh](tiempo.sh) | Usa el Bash instalado en `/bin`. |
| 12:33 | [mac.sh](mac.sh) | Usa una ruta específica de Homebrew. |
| 13:23 | [portable.sh](portable.sh) | `env` busca `bash` en `PATH`. |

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
cat myscript.sh
./myscript.sh
```

Desde Bash deberías ver `I'm running!!`. El archivo contiene esta prueba.

```bash
if [[ 5 -lt 6 ]]; then
  echo "I'm running!!"
fi
```

## 02:06 · ¿Qué comparten los comandos de una pestaña?

Ejecuta `tty` en dos pestañas. En una terminal interactiva normal verás un dispositivo distinto en cada una. Vuelve a la primera pestaña y ejecuta estas tres líneas por separado.

```bash
echo $$
bash -c 'echo $PPID'
sh -c 'echo $PPID'
```

El primer número es el PID del shell actual. Los otros dos procesos imprimen el PID de su padre. En esta prueba coinciden los tres. El valor de `$SHELL` puede seguir apuntando al shell de inicio aunque abras otro. Prueba `echo "$0"` antes y después de entrar en `/bin/bash`. Usa `exit` para volver al shell anterior.

## 04:09 · El mismo comando en tu laptop y en CI

```bash
command -v bash
/bin/bash --version | head -1
```

Compara los resultados en tu equipo y en el entorno donde corre el pipeline. Un ejemplo concreto son los arreglos asociativos de Bash 4 en adelante. En Bash 3.2 falla `declare -A`.

```bash
declare -A entorno
entorno[region]="latam"
echo "${entorno[region]}"
```

También importa el sistema de archivos. En la carpeta temporal, separa la búsqueda del comando de la búsqueda del archivo.

```bash
echo "shebang blog post medium" > file.txt
cat file.txt
cat FILE.TXT
CAT file.txt
```

Si falla la tercera línea, revisa cómo se resuelven los nombres de archivo. Si falla la cuarta, el shell no encontró un comando llamado `CAT`. El resultado depende del equipo y del volumen.

## 06:02 · Ejecutar un archivo y elegir un intérprete

```bash
ls -l myscript.sh
./myscript.sh
bash myscript.sh
```

La primera ejecución le pide al sistema que ejecute el archivo. En nuestro ejemplo de Linux, el kernel devuelve `ENOEXEC` y Bash intenta interpretar el texto. Otros programas que lancen el mismo archivo pueden devolver el error directamente. Con `bash myscript.sh` ya elegiste Bash para leerlo.

Prueba ahora con `echo.sh`, sin cambiar su contenido. En mi Mac, `sh` imprimió `-n hello` y Bash imprimió `hello`. En tu equipo las dos salidas pueden coincidir.

```bash
/bin/sh -c './echo.sh; echo'
/bin/bash -c './echo.sh; echo'
printf '%s' 'hello'; echo
printf '%s\n' 'hello'
```

El último `echo` en las dos primeras pruebas ayuda a ver dónde termina cada salida. Con `printf` puedes elegir expresamente si agregas el salto de línea.

## 08:02 · El error que la terminal no mostró

Esta prueba requiere Linux con Bash y `strace`. Si trabajas en macOS, prepara la misma carpeta temporal en Linux o usa la opción con Docker al final.

```bash
strace -e execve bash -c ./myscript.sh
```

Busca la línea de `./myscript.sh`, después de la que inicia Bash. Verás algo parecido a esto.

```text
execve("./myscript.sh", ...) = -1 ENOEXEC (Exec format error)
I'm running!!
```

Ahora añade la primera línea. El bloque parte de la copia original en cada ejecución. El comando `sed -i` de este ejemplo usa la sintaxis de GNU sed en Linux.

```bash
cp "$episodio/sin-shebang/myscript.sh" ./myscript.sh
chmod +x myscript.sh
cat myscript.sh
sed -i '1i#!/bin/bash' myscript.sh
cat myscript.sh
cmp myscript.sh "$episodio/con-shebang/myscript.sh"
strace -e execve bash -c ./myscript.sh
```

Si `cmp` termina en silencio, tu versión coincide con la que guardamos. Ahora `execve("./myscript.sh", ...)` muestra `= 0`. El kernel reconoció la primera línea y cargó el intérprete. El mensaje de tu script sigue siendo el mismo.

## 11:51 · Tres segundos que parecen cero

```bash
head -2 tiempo.sh
./tiempo.sh
/bin/bash -c 'echo "$BASH_VERSION"; echo "$EPOCHSECONDS"; echo "$EPOCHREALTIME"'
```

En el Bash 3.2 de mi Mac las dos variables de tiempo estaban vacías. Para inspeccionar la operación, carga el archivo en un proceso aparte y muestra sus variables al terminar.

```bash
/bin/bash -c 'source ./tiempo.sh; declare -p start_time end_time elapsed_time'
```

```text
declare -- start_time=""
declare -- end_time=""
declare -- elapsed_time="0"
```

La espera de tres segundos sí ocurrió. La expansión de `$EPOCHSECONDS` dio una cadena vacía en las dos asignaciones. La resta aritmética trató las dos variables vacías como cero. Con Bash 5 normalmente verás tres segundos.

## 12:33 · ¿Qué Bash encuentra env?

```bash
which -a bash
head -1 mac.sh
head -1 portable.sh
command -v bash
./portable.sh
```

Si tienes Bash instalado en `/opt/homebrew/bin/bash`, prueba estos comandos en macOS. El cambio de `PATH` solo afecta a la última ejecución.

```bash
/opt/homebrew/bin/bash --version | head -1
./mac.sh
PATH="/opt/homebrew/bin:$PATH" ./portable.sh
```

`#!/usr/bin/env bash` elige el primer ejecutable llamado `bash` de los directorios de `PATH`. Puede seguir siendo una versión vieja. Si tu script requiere Bash 5, comprueba la versión en el entorno donde se va a ejecutar. En [la lista de comandos](comandos.md) puedes ver la edición con `vi` del video y cómo volver al directorio del episodio.

## Comprobar los ejemplos

Desde la raíz del repositorio, ejecuta `bash comprobar.sh`. En Linux con `strace` también se comprueban las dos respuestas de `execve`. Con Docker puedes correr las pruebas de Linux desde macOS. La primera ejecución descarga una imagen de Debian e instala `strace` dentro del contenedor temporal. El repositorio queda montado en modo de solo lectura.

```bash
docker run --rm -v "$PWD:/repo:ro" -w /repo debian:bookworm-slim \
  bash -c 'apt-get update -qq && apt-get install -y -qq strace && bash comprobar.sh'
```

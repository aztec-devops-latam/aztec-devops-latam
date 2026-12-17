# Fundamentos 01 · ¿Por qué funciona un script sin shebang?

Cuando aprendemos Bash, una de las primeras cosas que nos enseñan es a escribir `#!/bin/bash` al inicio de nuestros scripts.

Pero ¿qué pasa si eliminamos esa línea y ejecutamos el script? Para nuestra sorpresa, en algunos casos sigue funcionando.

Entonces, ¿para qué sirve realmente el shebang?

En esta sección exploraremos cómo el sistema operativo ejecuta un script, qué papel juega Bash en este proceso y cómo podemos utilizar `strace` en Linux para observar lo que ocurre detrás de escena.

[Comandos del video por minuto](comandos.md) · [Artículo original en inglés](https://medium.com/@jcroyoaun/a-deeper-view-into-the-shebang-for-linux-scripting-4a26395df49d)

## El mismo archivo antes y después

En [la primera versión de myscript.sh](sin-shebang/myscript.sh), el archivo empieza directamente con una condición.

```bash
if [[ 5 -lt 6 ]]; then
  echo "I'm running!!"
fi
```

En [la segunda versión](con-shebang/myscript.sh) añadimos una sola línea al principio.

```bash
#!/bin/bash
```

Esa línea se llama **shebang**. Cuando ejecutas el archivo directamente con `./myscript.sh`, le indica al sistema operativo qué intérprete debe cargar para leerlo. En este caso, la ruta es `/bin/bash`.

Si pruebas ambas versiones desde Bash con permiso de ejecución, las dos imprimen `I'm running!!`. La diferencia está en quién elige el intérprete.

## ¿Por qué funciona sin shebang?

En Linux, Bash intenta ejecutar el archivo mediante la llamada al sistema `execve`. Sin el shebang, el kernel no reconoce el formato de este archivo de texto. Con `strace` podemos ver la respuesta del kernel y, justo después, la salida del script.

```text
execve("./myscript.sh", ...) = -1 ENOEXEC (Exec format error)
I'm running!!
```

Bash recibe el error `ENOEXEC` y toma la iniciativa de interpretar el archivo como un script. Con el shebang, el kernel encuentra el intérprete indicado y la traza muestra `= 0`. El mensaje final coincide porque en ambos casos Bash entiende la condición `[[ 5 -lt 6 ]]`.

Esto importa en un pipeline. Si una herramienta intenta ejecutar el archivo directamente y no tiene el mismo comportamiento que Bash, la ejecución puede terminar en `ENOEXEC`.

## ¿Qué cambia si escribo bash myscript.sh?

Con `bash myscript.sh` tú eliges el intérprete. Bash abre el archivo para leerlo y trata la primera línea que empieza con `#` como un comentario. Basta con que pueda leer el archivo. Para ejecutarlo con `./myscript.sh` también necesitas permiso de ejecución.

Si escribes `sh myscript.sh`, eliges `sh` incluso si el shebang indica Bash. La condición `[[ ... ]]` puede fallar en ese shell. Otro ejemplo es [echo.sh](echo.sh), donde el comportamiento de `echo -n` puede variar según el intérprete. Para controlar el salto de línea de forma portable, usa `printf`.

## ¿Por qué tres segundos pueden parecer cero?

`tiempo.sh` guarda el valor de `EPOCHSECONDS` antes y después de una pausa de tres segundos. Bash 5 proporciona esa variable. En el Bash 3.2 del Mac de la demostración, ambas lecturas dieron cadenas vacías. Al restarlas, Bash interpretó cada una como cero. La pausa sí ocurrió.

Los tres ejemplos hacen la misma medición. Lo que cambia es cómo encuentran Bash.

| Ejemplo | Shebang | Qué debes comprobar |
| --- | --- | --- |
| [tiempo.sh](tiempo.sh) | `#!/bin/bash` | La versión instalada en esa ruta puede variar entre macOS y Linux. |
| [mac.sh](mac.sh) | `#!/opt/homebrew/bin/bash` | Esa ruta debe existir en el equipo de destino. |
| [portable.sh](portable.sh) | `#!/usr/bin/env bash` | El primer Bash que encuentre en `PATH` debe tener la versión que necesitas. |

## Cómo elegir el shebang

Usa una ruta fija si controlas dónde está instalado Bash. Si la ubicación cambia entre equipos, `#!/usr/bin/env bash` permite buscarlo en `PATH`. En ambos casos, comprueba la versión en el entorno donde se ejecutará el script, incluido el de integración continua.

En macOS, [zshrc.example](zshrc.example) muestra cómo dar prioridad a los programas de Homebrew si están instalados en `/opt/homebrew/bin`.

La próxima vez que un script funcione en tu terminal y falle en otro equipo, revisa cómo se invoca, qué intérprete lo lee y qué versión tiene. Puedes reproducir las pruebas con los [comandos del video por minuto](comandos.md).

#!/opt/homebrew/bin/bash
start_time=$EPOCHSECONDS
# Simulamos una tarea
sleep 3
end_time=$EPOCHSECONDS
elapsed_time=$((end_time - start_time))
echo "La tarea tardó $elapsed_time segundos en completarse."

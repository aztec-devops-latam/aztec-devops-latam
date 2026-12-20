#!/usr/bin/env bash
# Solo referencia. El PUT crea un bucket real en us-east-1.
set -euo pipefail
if [[ ${1:-} != --crear || $# != 2 ]]; then
  echo "Solo referencia. No se enviaron solicitudes a AWS."
  exit 0
fi
bucket=$2
[[ $bucket =~ ^[a-z0-9][a-z0-9-]{1,61}[a-z0-9]$ ]] || exit 2
: "${AWS_ACCESS_KEY_ID:?}" "${AWS_SECRET_ACCESS_KEY:?}"
# Envía las credenciales por stdin para evitar exponerlas en la lista de procesos.
{
  printf 'user = "%s:%s"\n' "$AWS_ACCESS_KEY_ID" "$AWS_SECRET_ACCESS_KEY"
  if [[ -n ${AWS_SESSION_TOKEN:-} ]]; then
    printf 'header = "x-amz-security-token: %s"\n' "$AWS_SESSION_TOKEN"
  fi
} | curl --config - --fail --show-error --request PUT \
    --aws-sigv4 "aws:amz:us-east-1:s3" \
    "https://${bucket}.s3.us-east-1.amazonaws.com/"

#!/bin/bash
# Reproduce toda la revision de la pieza (I).  Uso:  bash ejecutar_todo.sh   (desde cualquier lado)
# No modifica ningun archivo de los autores; escribe solo en ./salidas/
set -u
export PYTHONDONTWRITEBYTECODE=1
HERE="$(cd "$(dirname "$0")" && pwd)"; D="$(cd "$HERE/../.." && pwd)"; O="$HERE/salidas"; mkdir -p "$O"
cd "$HERE"
echo "== 1. formas exactas del revisor (Laurent) =="; python3 laurent_exacto.py "$D/subespacio_16x10.json" "$O/formas_revisor.json"
echo "== 2. formas de los autores y comparacion exacta =="; python3 volcar_autores.py "$D" "$D/subespacio_16x10.json" "$O/formas_autores.json"
python3 comparar.py "$O/formas_revisor.json" "$O/formas_autores.json"
echo "== 3. pruebas cruzadas (formas cerradas, subespacios aleatorios) =="; python3 prueba_cruzada.py "$D"
echo "== 4. cuadratura fisica Gauss-Legendre =="; python3 cuadratura.py "$D/subespacio_16x10.json" "$O/formas_revisor.json"
echo "== 5. supremo numerico =="; python3 supremo.py "$D/subespacio_16x10.json" "$O/formas_revisor.json" "$O/sup.json"
python3 cota_inferior_sup.py "$D/subespacio_16x10.json" "$O/formas_revisor.json" "$O/sup.json"
echo "== 6. certificado SOS independiente (c = 1907/200 y c = 9.531048) =="
python3 sos_certificado.py "$O/formas_revisor.json" 1907/200 "$O/sos_1907_200.json"
python3 sos_certificado.py "$O/formas_revisor.json" 9531048/1000000 "$O/sos_9531048.json"
python3 verifica_sos.py "$D/subespacio_16x10.json" "$O/sos_1907_200.json"
python3 verifica_sos.py "$D/subespacio_16x10.json" "$O/sos_9531048.json"
echo "== 7. pruebas adversarias del certificador de los autores =="; python3 pruebas_adversarias.py "$D"
echo "== 8. certificado de los autores =="
(cd "$D" && for c in 1907/200 2383/250 9531048/1000000 9531047/1000000 953104/100000; do python3 certificado_I.py $c | tail -2; done)

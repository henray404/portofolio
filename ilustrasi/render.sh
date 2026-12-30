#!/bin/zsh
# Render ilustrasi. Pakai: ./render.sh <persen> <sampel> <folder keluaran> <adegan ...>   (adegan: batuk paru pintu_air gudang eeg robot_dua robot_r1 robot_r2 robot_ledak)
cd "${0:A:h}"; p=$1; s=$2; o=$3; shift 3; mkdir -p $o
for a in $@; do
  if [[ $a == robot_* ]]; then x=(~/Documents/KULIAH/2_robotika/film_robot_2026/model/robot.blend -P robot.py -- $o/$a.png $p $s ${a#robot_}); else x=(--factory-startup -P $a.py -- $o/$a.png $p $s); fi
  blender -b $x 2>&1 | grep -E '^(SELESAI|POSE|Traceback|  File|[A-Za-z]*Error)'
done

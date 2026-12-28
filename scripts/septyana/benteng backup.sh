#!/bin/bash
SRC="/srv/benteng-data/"
DEST_BASE="/srv/benteng-backup"
TS=$(date +%Y%m%d-%H%M%S)
mkdir -p "$DEST_BASE"
rsync -a "$SRC" "$DEST_BASE/backup-$TS/"
ls -1dt "$DEST_BASE"/backup-* | tail -n +8 | xargs -r rm -rf

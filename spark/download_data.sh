#!/usr/bin/env bash

set -e

TAXI_TYPE=$1
YEAR=$2
END_MONTH=${3:-2}

URL_PREFIX="https://github.com/DataTalksClub/nyc-tlc-data/releases/download"

for MONTH in $(seq 1 "$END_MONTH"); do

    FMONTH=$(printf "%02d" "$MONTH")

    FILENAME="${TAXI_TYPE}_tripdata_${YEAR}-${FMONTH}.csv.gz"

    LOCAL_PREFIX="data/raw/${TAXI_TYPE}/${YEAR}/${FMONTH}"

    mkdir -p "$LOCAL_PREFIX"

    wget "${URL_PREFIX}/${TAXI_TYPE}/${FILENAME}" \
        -O "${LOCAL_PREFIX}/${FILENAME}"

done
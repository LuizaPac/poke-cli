#!/bin/bash
docker run --rm -it \
  -v $(pwd)/db:/app/db \
  -v $(pwd)/py:/app/py \
  -v $(pwd)/src:/app/src \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/sql:/app/sql \
  pokegame /bin/bash

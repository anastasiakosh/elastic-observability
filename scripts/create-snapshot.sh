#!/bin/bash

curl -u elastic:elasticpassword -X PUT "localhost:9200/_snapshot/backup_repo" \
-H 'Content-Type: application/json' \
-d '{
  "type": "fs",
  "settings": {
    "location": "/usr/share/elasticsearch/backup"
  }
}'

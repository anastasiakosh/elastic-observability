#!/bin/bash

curl -u elastic:elasticpassword -X PUT "localhost:9200/_ilm/policy/logs_policy" \
-H 'Content-Type: application/json' \
-d @../elasticsearch/ilm-policy.json

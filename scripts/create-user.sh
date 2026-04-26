#!/bin/bash

docker exec -it elasticsearch bin/elasticsearch-users useradd dev_user -p password -r superuser

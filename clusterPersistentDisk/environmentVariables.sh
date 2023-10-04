#!/bin/sh
# Before beginning this needs to be set, only then you can run the initial scripts.

export set LEVEL=DEBUG

echo "Please put your docker username next to \= in below command"
export set DOCKER_USER_ID=empower9090

echo "Please change the zone value below"
export set ZONE=us-central1-a

echo "cluster name of k8s engine"
export set CLUSTER_NAME=crack-detection-cluster

echo "Project name of gCloud"
export set PROJECT_ID=concrete-detection-2
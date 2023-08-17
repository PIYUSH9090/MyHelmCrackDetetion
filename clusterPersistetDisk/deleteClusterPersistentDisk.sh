#!/bin/sh
# It is important delete it otherwise you will use the full credits in couple of days.
abort()
{
    echo >&2 '
***************
*** ABORTED deleteClusterPersistentDisk.sh ***
***************
'
    echo "An error occurred in deleteClusterPersistentDisk.sh . Exiting..." >&2
    exit 1
}

trap 'abort' 0

set -ex

unset DOCKER_HOST
unset DOCKER_TLS_VERIFY
unset DOCKER_TLS_PATH
# INFO: https://stackoverflow.com/questions/30604846/docker-error-no-space-left-on-device
echo "INFO: Docker system pruning to save space:"
docker system prune -f

DISK_NAME="concrete-gce-nfs-disk"

# Check if the GKE cluster exists
existing_cluster=$(gcloud container clusters list --project $PROJECT_ID --filter "name=$CLUSTER_NAME" --format "value(name)" --quiet 2>/dev/null)

# Check if the persistent disk exists
existing_disk=$(gcloud compute disks list --project $PROJECT_ID --filter "name=$DISK_NAME" --format "value(name)" --quiet 2>/dev/null)

# Delete the GKE cluster and the persistent disk if they both exist
if [ -n "$existing_cluster" ] && [ -n "$existing_disk" ]; then
  echo "Cluster '$CLUSTER_NAME' and persistent disk '$DISK_NAME' exist. Deleting them..."
  gcloud container clusters delete $CLUSTER_NAME --project=$PROJECT_ID --zone=$ZONE --quiet
  gcloud compute disks delete $DISK_NAME --project=$PROJECT_ID --zone=$ZONE --quiet
  echo "Deleted successfully."
elif [ -z "$existing_cluster" ] && [ -z "$existing_disk" ]; then
  echo "Cluster '$CLUSTER_NAME' and persistent disk '$DISK_NAME' not found. Not exist."
elif [ -z "$existing_cluster" ]; then
  echo "Cluster '$CLUSTER_NAME' not found. Not exist."
else
  echo "Persistent disk '$DISK_NAME' not found. Not exist."
fi

trap : 0

echo >&2 '
************
*** DONE deleteClusterPersistentDisk ***
************'
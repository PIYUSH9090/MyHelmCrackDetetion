#!/bin/bash
# This creates the clusterPersistentDisk in Gcloud. 
# At the end of execution it prints the cluster that is created.
abort()
{
    echo >&2 '
***************
*** ABORTED createClusterPersistentDisk.sh ***
***************
'
    echo "An error occurred in createClusterPersistentDisk.sh . Exiting..." >&2
    exit 1
}

trap 'abort' 0

set -e
# make sure you refer gCloudDockerSetup.md


DISK_NAME="concrete-gce-nfs-disk"

# Check if the GKE cluster exists
existing_cluster=$(gcloud container clusters list --project $PROJECT_ID --filter "name=$CLUSTER_NAME" --format "value(name)" --quiet 2>/dev/null)

# Check if the persistent disk exists
existing_disk=$(gcloud compute disks list --project $PROJECT_ID --filter "name=$DISK_NAME" --format "value(name)" --quiet 2>/dev/null)

# Create the GKE cluster and the persistent disk if they both do not exist
if [ -z "$existing_cluster" ] && [ -z "$existing_disk" ]; then
  echo "Cluster '$CLUSTER_NAME' and persistent disk '$DISK_NAME' do not exist. Creating them..."
  gcloud container clusters create $CLUSTER_NAME --zone=$ZONE --num-nodes=2 --machine-type=e2-micro
  gcloud compute disks create "${DISK_NAME}" --zone=$ZONE --size=10GB
  echo "Created successfully."
elif [ -n "$existing_cluster" ] && [ -n "$existing_disk" ]; then
  echo "Cluster '$CLUSTER_NAME' and persistent disk '$DISK_NAME' already exist. Already exist."
else
  echo "Inconsistent state: Cluster '$CLUSTER_NAME' and persistent disk '$DISK_NAME' do not match. Please check manually."
fi

trap : 0

echo >&2 '
************
*** DONE createClusterPersistentDisk ***
************'
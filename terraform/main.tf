# Configure the Google provider
provider "google" {
  project     = "concrete-detection-5"
  region      = "us-central1"
  credentials = "concrete-detection-5.json"
}

# Create a GKE cluster
resource "google_container_cluster" "crack-detection-cluster" {
  name                 = "crack-detection-cluster"
  location             = "us-central1-a" # Replace with your desired zone
  initial_node_count   = 2
  deletion_protection  = false

  network    = "default"
  subnetwork = "default"

  release_channel {
    channel = "REGULAR"
  }
}

# Fetch cluster data to configure kubectl
data "google_container_cluster" "crack-detection-cluster" {
  name     = google_container_cluster.crack-detection-cluster.name
  location = google_container_cluster.crack-detection-cluster.location
}

# Create a persistent disk for NFS
resource "google_compute_disk" "concrete-gce-nfs-disk" {
  name = "concrete-gce-nfs-disk"
  size = 20            # Size of the disk in gigabytes
  type = "pd-standard" # You can change the disk type as needed
  zone = "us-central1-a"
}

# Configure kubectl
resource "local_file" "kubeconfig" {
  content  = data.google_container_cluster.crack-detection-cluster.master_auth[0].cluster_ca_certificate
  filename = "${path.module}/kubeconfig.yaml"
}

# Output for the cluster name
output "cluster_name" {
  value = google_container_cluster.crack-detection-cluster.name
}

# Output for configuring kubectl
output "kubectl_config" {
  value = <<EOT
  gcloud container clusters get-credentials ${google_container_cluster.crack-detection-cluster.name} \
    --region ${google_container_cluster.crack-detection-cluster.location} \
    --project "concrete-detection-5"
  EOT
}

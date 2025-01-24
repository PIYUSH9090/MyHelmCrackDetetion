provider "google" {
  project = "concrete-detection-5"
  region  = "us-central1"
}

resource "google_container_cluster" "crack-detection-cluster" {
  name     = "crack-detection-cluster"
  location = "us-central1-a"  # Replace with your desired zone
  initial_node_count = 2

  # Use the default VPC and subnet settings
  network            = "default"
  subnetwork         = "default"

  # Enable the GKE Autopilot mode
  release_channel {
    channel = "REGULAR"
  }
}

data "google_container_cluster" "crack-detection-cluster" {
  name     = google_container_cluster.crack-detection-cluster.name
  location = google_container_cluster.crack-detection-cluster.location
}

resource "google_compute_disk" "concrete-gce-nfs-disk" {
  name  = "concrete-gce-nfs-disk"
  size  = 20 # Size of the disk in gigabytes
  type  = "pd-standard" # You can change the disk type as needed
  zone  = "us-central1-a" # Zone where the disk will be created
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
  sensitive = true
}

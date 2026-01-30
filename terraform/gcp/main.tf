provider "google" {
  project = "concrete-detection-8"
  region  = "us-central1"
}

resource "google_container_cluster" "crack_detection" {
  name     = "crack-detection-cluster"
  location = "us-central1-a"

  # IMPORTANT: no default node pool
  remove_default_node_pool = true
  initial_node_count       = 1

  network    = "default"
  subnetwork = "default"

  deletion_protection = var.deletion_protection

  release_channel {
    channel = "REGULAR"
  }
}

# Rest remains same...
variable "deletion_protection" {
  description = "Enable or disable deletion protection for the cluster"
  type        = bool
  default     = false
}

data "google_container_cluster" "crack-detection-cluster" {
  name     = google_container_cluster.crack-detection-cluster.name
  location = google_container_cluster.crack-detection-cluster.location
}

output "cluster_name" {
  value = google_container_cluster.crack-detection-cluster.name
}

output "kubectl_config" {
  value = <<EOT
gcloud container clusters get-credentials ${google_container_cluster.crack-detection-cluster.name} \
  --zone ${google_container_cluster.crack-detection-cluster.location} \
  --project "concrete-detection-8"
EOT
  sensitive = true
}

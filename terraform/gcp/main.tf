provider "google" {
  project = "concrete-detection-8"
  region  = "us-central1"
}

resource "google_container_cluster" "crack-detection-cluster" {
  name     = "crack-detection-cluster"
  location = "us-central1-a"

  initial_node_count = 1

  node_config {
    machine_type = "e2-medium"
    disk_size_gb = 20
  }

  deletion_protection = var.deletion_protection
  network    = "default"
  subnetwork = "default"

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

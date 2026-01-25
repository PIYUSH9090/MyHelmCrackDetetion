provider "google" {
  project = "concrete-detection-8"
  region  = "us-central1"
}

resource "google_container_cluster" "crack-detection-cluster" {
  name     = "crack-detection-cluster"
  location = "us-central1-a"  # Zonal (not regional)
  initial_node_count = 1      # <== CHANGED: 1 node only
  
  # Minimal machine type
  node_config {
    machine_type = "e2-medium"  # 2 vCPU, 4GB RAM (vs default e2-standard-4)
    disk_size_gb = 20           # <== ADD: Reduce from default 100GB
  }
  
  deletion_protection = var.deletion_protection
  network            = "default"
  subnetwork         = "default"
  
  release_channel {
    channel = "REGULAR"
  }
  
  # Enable IP aliasing to save IP quota
  ip_allocation_policy {
    cluster_secondary_range_name  = "pods"
    services_secondary_range_name = "services"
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

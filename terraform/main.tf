terraform {
  backend "s3" {
    endpoint   = "nyc3.digitaloceanspaces.com"
    bucket     = "terraform-crack-detection"
    key        = "DO-cluster/terraform.tfstate"
    region     = "us-east-1"
  }

  required_providers {
    digitalocean = {
      source  = "digitalocean/digitalocean"
      version = "~> 2.34.0"
    }
  }
}

provider "digitalocean" {
  token = var.digitalocean_token
}

variable "digitalocean_token" {
  description = "DigitalOcean API token"
  type        = string
  sensitive   = true
}

variable "cluster_name" {
  description = "Name of the Kubernetes cluster"
  default     = "crack-detection-cluster"
}

variable "region" {
  description = "DigitalOcean region"
  default     = "nyc3"
}

variable "node_count" {
  description = "Number of nodes in the Kubernetes cluster"
  default     = 2
}

variable "node_size" {
  description = "Node size for the Kubernetes cluster"
  default     = "s-1vcpu-2gb"
}

# Create Kubernetes Cluster
resource "digitalocean_kubernetes_cluster" "crack-detection-cluster" {
  name    = var.cluster_name
  region  = var.region
  version = "1.28.3-do.0"

  node_pool {
    name       = "default-pool"
    size       = var.node_size
    node_count = var.node_count
  }
}

# Output for Kubernetes Config
output "kubeconfig" {
  value     = digitalocean_kubernetes_cluster.crack-detection-cluster.kube_config[0].raw_config
  sensitive = true
}

# Outputs for Cluster Details
output "cluster_endpoint" {
  value = digitalocean_kubernetes_cluster.crack-detection-cluster.endpoint
}

output "cluster_id" {
  value = digitalocean_kubernetes_cluster.crack-detection-cluster.id
}

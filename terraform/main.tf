terraform {
  backend "s3" {
    endpoint   = "nyc3.digitaloceanspaces.com"
    bucket     = "terraform-crack-detection" # Replace with your Space name
    key        = "terraform.tfstate" # Path to the state file in the Space
    region     = "us-east-1"         # Use `us-east-1` for compatibility with DigitalOcean Spaces
    access_key = var.spaces_access_key
    secret_key = var.spaces_secret_key
  }

  required_providers {
    digitalocean = {
      source  = "digitalocean/digitalocean"
      version = "~> 1.22"
    }
  }
}

variable "spaces_access_key" {
  description = "DigitalOcean Spaces access key"
  type        = string
  default     = "DO003A2HABRYHVABKLRA"
}

variable "spaces_secret_key" {
  description = "DigitalOcean Spaces secret key"
  type        = string
  default     = "/IXYI0K9Yj1DMmA4cQKmjWcGuGRbnMyq16e8txC2gNQ"
}

provider "digitalocean" {
  token = var.digitalocean_token
}

variable "digitalocean_token" {
  description = "DigitalOcean API token"
  type        = string
  default     = "dop_v1_553665395661aad8241898d07115a933aa543c46dae7319613dae28cd36d4e98"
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
  name   = var.cluster_name
  region = var.region
  version = "1.31.1-do.5" # Specify the Kubernetes version

  node_pool {
    name       = "default-pool"
    size       = var.node_size
    node_count = var.node_count
  }
}

# Output for Kubernetes Config
output "kubeconfig" {
  value = digitalocean_kubernetes_cluster.crack-detection-cluster.kube_config[0].raw_config
  sensitive = true
}

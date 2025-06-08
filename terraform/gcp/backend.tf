terraform {
  backend "gcs" {
    # The bucket name will be passed via -backend-config during terraform init
    prefix = "gke-cluster/terraform/state"
  }
}

provider "google" {
  credentials = file("./concrete-detection-4.json") # Replace with your Google Cloud credentials file
  project     = "concrete-detection-4"                      # Replace with your GCP project ID
  region      = "us-central1"                          # Replace with your desired region
}


resource "google_service_account" "my_service_account" {
  account_id   = "helm"
  display_name = "helm"
}

resource "google_project_iam_member" "kubernetes_service_agent" {
  project = "concrete-detection-4"  # Replace with your project ID.
  role    = "roles/kubernetes.serviceAgent"
  member  = "serviceAccount:${google_service_account.my_service_account.email}"
}

resource "google_project_iam_member" "compute_service_agent" {
  project = "concrete-detection-4"  # Replace with your project ID.
  role    = "roles/compute.serviceAgent"
  member  = "serviceAccount:${google_service_account.my_service_account.email}"
}

resource "google_project_iam_member" "container_service_agent" {
  project = "concrete-detection-4"  # Replace with your project ID.
  role    = "roles/container.serviceAgent"
  member  = "serviceAccount:${google_service_account.my_service_account.email}"
}

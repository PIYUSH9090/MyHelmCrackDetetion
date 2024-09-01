variable "project_id" {
  description = "concrete-detection-5"
  type        = string
}

variable "region" {
  description = "The GCP region to deploy resources"
  type        = string
  default     = "us-central1"
}

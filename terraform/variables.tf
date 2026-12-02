
variable "project_id" {
  description = "Google Cloud Project ID"
  type        = string
}

variable "location" {
  description = "Location of cloud resources"
  type        = string
  default     = "US"
}

variable "bq_dataset_name" {
  description = "BigQuery Dataset Name"
  type        = string
  default     = "ny_taxi"
}

variable "gcs_storage_class" {
  description = "Storage Class"
  type        = string
  default     = "STANDARD"
}
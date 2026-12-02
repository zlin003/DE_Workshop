terraform {
  required_providers {
    google = {
      source = "hashicorp/google"
    }
  }
}

provider "google" {
  project = var.project_id
}

resource "google_storage_bucket" "data_lake" {
  name          = "${var.project_id}-data-lake"
  location      = var.location
  storage_class = var.gcs_storage_class

  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = false
}

resource "google_bigquery_dataset" "data_warehouse" {
  dataset_id = var.bq_dataset_name
  location   = var.location

  delete_contents_on_destroy = false
}
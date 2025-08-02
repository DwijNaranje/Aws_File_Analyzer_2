variable "region" {
  default = "ap-south-1"
}

variable "bucket_name" {
  default = "dwij-file-analyzer-ap"
}

variable "db_username" {
  default = "admin"
}

variable "db_password" {
  description = "RDS password"
  sensitive   = true
}

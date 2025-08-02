output "bucket_name" {
  value = aws_s3_bucket.upload_bucket.bucket
}

output "rds_endpoint" {
  value = aws_db_instance.rds_instance.endpoint
}

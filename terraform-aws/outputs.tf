output "vpc_id" {
  value = aws_vpc.main.id
}

output "eks_cluster_endpoint" {
  value = aws_eks_cluster.main.endpoint
}

output "rds_postgres_endpoint" {
  value = aws_db_instance.postgres.endpoint
}

output "rds_mysql_endpoint" {
  value = aws_db_instance.mysql.endpoint
}

output "backup_s3_bucket" {
  value = aws_s3_bucket.backups.bucket
}

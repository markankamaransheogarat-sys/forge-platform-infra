variable "aws_region" {
  type        = string
  default     = "eu-central-1"
  description = "Target AWS region"
}

variable "project_name" {
  type        = string
  default     = "forge-platform"
  description = "Resource naming prefix"
}

variable "environment" {
  type        = string
  default     = "prod"
  description = "Deployment environment"
}

variable "cluster_name" {
  type        = string
  default     = "forge-eks-prod"
  description = "EKS cluster name"
}

variable "vpc_cidr" {
  type        = string
  default     = "10.20.0.0/16"
  description = "VPC CIDR block"
}

variable "db_instance_class" {
  type        = string
  default     = "db.t4g.small"
  description = "RDS instance size"
}

variable "account_suffix" {
  type        = string
  default     = "0001"
  description = "Unique S3 bucket suffix"
}

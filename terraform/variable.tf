variable "db_password" {
  description = "Redshift master password. Supply via TF_VAR_db_password or an untracked tfvars file."
  type        = string
  sensitive   = true
}

variable "s3_bucket" {
  description = "Bucket name for S3"
  type        = string
  default     = ""
}

variable "aws_region" {
  description = "Region for AWS"
  type        = string
  default     = ""
}

variable "redshift_ingress_cidr_blocks" {
  description = "Optional trusted IPv4 CIDR blocks allowed to connect to Redshift on TCP 5439. Empty by default."
  type        = list(string)
  default     = []
}

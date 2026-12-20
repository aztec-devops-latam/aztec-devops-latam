terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

variable "bucket" {
  type = string
}

resource "aws_s3_bucket" "demo" {
  bucket = var.bucket
}

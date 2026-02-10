# Root Terragrunt configuration for pdf-form-builder

locals {
  project_name = "pdf_form_builder"
  aws_region   = "eu-west-2"
  aws_account  = "981625497676"
}

remote_state {
  backend = "s3"

  config = {
    bucket         = "${local.project_name}-terraform-state-${local.aws_account}"
    key            = "${path_relative_to_include()}/terraform.tfstate"
    region         = local.aws_region
    encrypt        = true
    dynamodb_table = "${local.project_name}-terraform-locks"
  }

  generate = {
    path      = "backend.tf"
    if_exists = "overwrite_terragrunt"
  }
}

generate "provider" {
  path      = "provider.tf"
  if_exists = "overwrite_terragrunt"

  contents = <<-EOF
    terraform {
      required_version = ">= 1.0.0"

      required_providers {
        aws = {
          source  = "hashicorp/aws"
          version = ">= 5.0"
        }
      }
    }

    provider "aws" {
      region = "${local.aws_region}"

      default_tags {
        tags = {
          Project     = "${local.project_name}"
          Environment = local.environment
          ManagedBy   = "Terraform"
        }
      }
    }
  EOF
}

merge {
  locals {
    merged = {
      project_name = local.project_name
      aws_region   = local.aws_region
      aws_account  = local.aws_account
    }
  }
}

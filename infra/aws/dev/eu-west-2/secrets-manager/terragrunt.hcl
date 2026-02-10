# AWS Secrets Manager for API authentication tokens

locals {
  root_config = read_terragrunt_config(find_in_parent_folders("root.hcl"))
  environment = "dev"
  project_name = local.root_config.locals.project_name
  common_tags = {
    Environment = local.environment
    Project     = local.project_name
    ManagedBy   = "Terraform"
  }
}

terraform {
  source = "tfr://registry.terraform.io/terraform-aws-modules/secrets-manager/aws?version=0.5.0"
}

inputs = {
  name                    = "${local.project_name}-api-auth-secret"
  description             = "Bearer tokens for pdf-form-builder API"
  recovery_window_in_days = 7

  secret_string = jsonencode({
    bearer_token = [
      # TODO: Add your bearer tokens here
    ]
  })

  tags = local.common_tags
}

include {
  path = find_in_parent_folders("terragrunt.hcl")
}

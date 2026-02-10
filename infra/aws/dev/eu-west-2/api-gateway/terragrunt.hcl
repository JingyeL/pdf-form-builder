# API Gateway infrastructure for pdf-form-builder

locals {
  root_config = read_terragrunt_config(find_in_parent_folders("root.hcl"))
  environment = "dev"
  project_name = local.root_config.locals.project_name
  region = "eu-west-2"
  common_tags = {
    Environment = local.environment
    Project     = local.project_name
    ManagedBy   = "Terraform"
  }
}

terraform {
  source = "tfr://registry.terraform.io/terraform-aws-modules/apigateway-v2/aws?version=2.2.2"
}

inputs = {
  name          = "${local.project_name}-api"
  description   = "API Gateway for pdf-form-builder"
  protocol_type = "HTTP"

  create_api_domain_name = false
  create_default_stage = true

  integrations = {
    "POST /{proxy+}" = {
      lambda_arn             = dependency.lambda.outputs.lambda_function_arn
      payload_format_version = "2.0"
      timeout_milliseconds   = 29000
    }

    "GET /{proxy+}" = {
      lambda_arn             = dependency.lambda.outputs.lambda_function_arn
      payload_format_version = "2.0"
      timeout_milliseconds   = 29000
    }
  }

  tags = local.common_tags
}

dependency "lambda" {
  config_path = "../lambda"

  mock_outputs = {
    lambda_function_arn = "arn:aws:lambda:${local.region}:123456789012:function:pdf_form_builder-api"
  }
}

include {
  path = find_in_parent_folders("terragrunt.hcl")
}

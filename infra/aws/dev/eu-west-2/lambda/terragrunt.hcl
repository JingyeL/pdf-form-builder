# Lambda function infrastructure for pdf-form-builder

locals {
  root_config = read_terragrunt_config(find_in_parent_folders("root.hcl"))
  environment = "dev"
  project_name = local.root_config.locals.project_name
  aws_account = local.root_config.locals.aws_account
  region = "eu-west-2"
  common_tags = {
    Environment = local.environment
    Project     = local.project_name
    ManagedBy   = "Terraform"
  }
}

terraform {
  source = "tfr://registry.terraform.io/terraform-aws-modules/lambda/aws?version=6.0.0"
}

inputs = {
  function_name = "${local.project_name}-api"
  description   = "FastAPI Lambda function for pdf-form-builder"

  handler       = "pdf_form_builder.api.lambda_handler.handler"
  runtime       = "python3.12"
  timeout       = 30
  memory_size   = 512

  # Source code from ECR
  image_uri     = "${local.aws_account}.dkr.ecr.${local.region}.amazonaws.com/pdf_form_builder:latest"
  package_type  = "Image"

  # IAM role and policies
  create_role = true
  role_name   = "${local.project_name}-lambda-role"

  attach_policies = [
    "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
  ]

  environment_variables = {
    ENVIRONMENT = local.environment
    AWS_REGION  = local.region
    LOG_LEVEL   = "INFO"
  }

  tags = local.common_tags
}

include {
  path = find_in_parent_folders("terragrunt.hcl")
}

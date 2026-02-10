# ECR repository for container images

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
  source = "tfr://registry.terraform.io/terraform-aws-modules/ecr/aws?version=1.6.0"
}

inputs = {
  repository_name = local.project_name
  repository_type = "private"

  # Lifecycle policies
  repository_image_scan_on_push = true
  repository_image_tag_mutability = "MUTABLE"

  # Retention policy
  repository_lifecycle_policy = jsonencode({
    rules = [
      {
        rulePriority = 1
        description  = "Keep last 10 images"
        selection = {
          tagStatus       = "any"
          countType       = "imageCountMoreThan"
          countNumber     = 10
        }
        action = {
          type = "expire"
        }
      }
    ]
  })

  tags = local.common_tags
}

include {
  path = find_in_parent_folders("terragrunt.hcl")
}

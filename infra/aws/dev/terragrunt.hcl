# Development environment Terragrunt configuration

locals {
  env_config = read_terragrunt_config(find_in_parent_folders("env.hcl"))
  environment = local.env_config.locals.environment
}

include {
  path = find_in_parent_folders("root.hcl")
}

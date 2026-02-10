# Regional Terragrunt configuration (production)

locals {
  region_config = read_terragrunt_config(find_in_parent_folders("region.hcl"))
  region        = local.region_config.locals.region
}

include {
  path = find_in_parent_folders("terragrunt.hcl")
}

# Infrastructure as Code (IaC)

This directory contains Terraform/Terragrunt configurations for deploying pdf-form-builder on AWS.

## Architecture

```
┌─────────────────┐
│  API Gateway    │
│  (HTTP API)     │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│   Lambda        │
│   Function      │
│   (FastAPI)     │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│ AWS Secrets Mgr │
│ (Auth Tokens)   │
└─────────────────┘
```

## Directory Structure

```
aws/
├── root.hcl                  # Root Terragrunt configuration
├── dev/                      # Development environment
│   ├── env.hcl
│   ├── terragrunt.hcl
│   └── eu-west-2/
│       ├── region.hcl
│       ├── terragrunt.hcl
│       ├── api-gateway/      # API Gateway configuration
│       ├── lambda/           # Lambda function configuration
│       ├── ecr/              # ECR repository
│       └── secrets-manager/  # Secrets Manager
└── prod/                     # Production environment
    └── eu-west-2/
        ├── api-gateway/
        ├── lambda/
        ├── ecr/
        └── secrets-manager/
```

## Prerequisites

1. **AWS Account** with appropriate permissions
2. **AWS CLI** configured: `aws configure`
3. **Terraform** >= 1.0.0
4. **Terragrunt** >= 0.50.0

### Install Terragrunt
```bash
# macOS
brew install terragrunt

# Linux
wget https://github.com/gruntwork-io/terragrunt/releases/download/v0.50.0/terragrunt_linux_amd64
chmod +x terragrunt_linux_amd64
sudo mv terragrunt_linux_amd64 /usr/local/bin/terragrunt
```

## Configuration

### Environment Variables

Create a `eu-west-2/secrets.yaml` file for sensitive data:

```yaml
# Don't commit this file!
# Use SOPS to encrypt: sops -e --pgp <gpg_key_id> secrets.yaml > secrets.yaml.enc
```

### AWS Credentials

Use AWS SSO for authentication:

```bash
aws sso login --profile pdf_form_builder
export AWS_PROFILE=pdf_form_builder
```

Or use environment variables:
```bash
export AWS_ACCESS_KEY_ID=your-key
export AWS_SECRET_ACCESS_KEY=your-secret
export AWS_REGION=eu-west-2
```

## Deployment

### Development Environment

1. **Plan the deployment:**
   ```bash
   cd aws/dev/eu-west-2
   terragrunt plan-all
   ```

2. **Review the changes and apply:**
   ```bash
   terragrunt apply-all
   ```

3. **Verify deployment:**
   ```bash
   # Get API Gateway endpoint
   aws apigatewayv2 apis --query 'Items[?Name==`pdf_form_builder-api`].ApiEndpoint' --output text

   # Test the endpoint
   curl -X GET https://<api-id>.execute-api.eu-west-2.amazonaws.com/health
   ```

### Production Environment

Follow the same process in `aws/prod/eu-west-2/`

⚠️ **Important**: Always review plans before applying in production.

## Common Tasks

### Add a new AWS resource

1. Add configuration to `aws/global-module-config.yaml`
2. Create `service-name/terragrunt.hcl` in the appropriate environment/region
3. Reference `terraform-aws-modules` modules when possible
4. Run `terragrunt plan` and review before applying

### Update environment variables

Edit `aws/{env}/{region}/terragrunt.hcl` and update the `environment_variables` section in the Lambda configuration.

### Manage secrets

Using SOPS + KMS:

```bash
# Encrypt secrets
sops -e --kms "arn:aws:kms:eu-west-2:981625497676:key/..." secrets.yaml

# Decrypt secrets
sops -d secrets.yaml.enc > secrets.yaml
```

## Troubleshooting

### "Access Denied" errors
- Check AWS credentials: `aws sts get-caller-identity`
- Verify IAM permissions for S3 (terraform state) and your services

### Terraform state conflicts
```bash
# View state
terragrunt state list

# Remove resource from state (careful!)
terragrunt state rm 'resource.name'
```

### Lambda function not updating
```bash
# Force Lambda redeployment
terragrunt taint aws_lambda_function.this
terragrunt apply
```

## Cost Optimization

- **Lambda**: Free tier includes 1M requests/month
- **API Gateway**: $0.35 per million requests
- **Secrets Manager**: $0.40 per secret per month
- **ECR**: $0.10 per GB stored

See AWS pricing for details.

## References

- [Terragrunt Docs](https://terragrunt.gruntwork.io/)
- [Terraform AWS Modules](https://github.com/terraform-aws-modules)
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/)
- [API Gateway Documentation](https://docs.aws.amazon.com/apigateway/)

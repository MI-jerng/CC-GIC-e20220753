# Cloud Lab 10 Submission — Infrastructure as Code

- **Student name: CHI Sav Moeng**
- **Student ID: e20220753**
- **Learner Lab user name:voclabs/user5619308=CHI_SAV_MOENG**
- **Where I ran Terraform**: Terraform v1.17.3
on linux_amd64
- **Date completed: 27-12-2026**

---

## Part 10.1 — AWS CloudFormation

### Stack created

![Stack resources](images/01-cf-resources.png)

![Stack outputs](images/02-cf-outputs.png)

![First instance in the browser](images/03-cf-browser.png)

### Stack updated

![Resources after the update](images/04-cf-updated-resources.png)

![Outputs after the update](images/05-cf-updated-outputs.png)

![Second instance in the browser](images/06-cf-second-browser.png)

Templates: [original](cloudformation/CloudFormation_Lab_Template.yaml) · [updated](cloudformation/CloudFormation_Lab_Updated_Template.yaml)

---

## Part 10.2 — Terraform

### S3 bucket, object and policy

![terraform apply: bucket](images/07-tf-s3-apply.png)

![terraform apply: index.html](images/08-tf-object-apply.png)
![terraform apply: index.html](images/08-tf-object-apply-1.png)

![index.html in the bucket](images/09-tf-s3-ls.png)

![Bucket policy](images/10-tf-bucket-policy.png)

### Lambda function and function URL

![terraform apply: Lambda](images/11-tf-lambda-apply.png)

![function_url output](images/12-tf-function-url.png)

![Function URL in the browser](images/13-tf-function-url-browser.png)

### EC2 instance

![Security group port 3000](images/14-tf-security-group.png)

![public_ip output](images/15-tf-public-ip.png)

![React app](images/16-tf-react-app.png)

My Terraform code: [main.tf](terraform/main.tf) · [lambda.py](terraform/lambda.py) · [index.html](terraform/index.html)

---

## Questions

1. In the CloudFormation **Changeset preview** of the update, which resources were added, and was the first instance changed or replaced? How can you tell?
   - Resources added: `SecondSecurityGroup` and `SecondInstance`.
   - The first instance was changed, not replaced. Its logical ID remained `Instance`, and the Resources page shows the same physical instance ID, `i-0bc05e49295fae835`, with status `UPDATE_COMPLETE`. A replacement would create a new physical instance ID and remove or replace the old one.
2. To remove everything in Part 10.1 you deleted one stack. What is the advantage compared with deleting each resource in the console?
   - Deleting the stack removes all of the stack's resources as one managed group and in the required dependency order. It also reduces the risk of leaving behind resources such as the security groups or instances, and avoids manually tracking and deleting each resource.
3. Why did you run `terraform init` again before creating the Lambda function?
   - `terraform init` initializes the changed Terraform configuration and downloads/installs required provider plugins, including the AWS provider and the `archive` provider used to package `lambda.py`. It also initializes the working directory and backend before Terraform can plan or create the new resources.
4. What is stored in `terraform.tfstate`, and why must it **not** be committed to Git?
   - `terraform.tfstate` stores Terraform's mapping between configuration resources and real AWS resources, including resource IDs and attributes, outputs, and dependency metadata. It must not be committed because it can contain sensitive values, become stale or conflict with another user's state, and can cause incorrect plans or accidental changes.
5. The `aws_s3_bucket_acl` block has a `depends_on`. What would go wrong without it?
   - Terraform might try to set the bucket ACL before the bucket ownership controls or public-access block settings had been created. AWS could then reject or ignore the ACL or return an ownership/access-block conflict. `depends_on` makes the required configuration steps complete first.
6. Compare CloudFormation and Terraform: name one thing they have in common and one difference you noticed in this lab.
   - Common: Both use declarative infrastructure configuration and manage resources through a deployment lifecycle to create, update, and delete AWS infrastructure.
   - Difference: CloudFormation is an AWS-native service that uses a YAML/JSON template and stack, while Terraform uses HCL plus provider plugins and a local state file. In this lab, CloudFormation used `create-stack`/`update-stack` and stack resources, whereas Terraform used `terraform plan`/`apply` and `terraform.tfstate`.

## Clean up

- [x] Stack `cf-lab-stack` deleted.
- [x] `terraform destroy` finished with *Destroy complete*.

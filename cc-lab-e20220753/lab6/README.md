# Cloud Lab 6 Submission — S3 Events with AWS Lambda

Copy this template to `cc-lab-YOUR_ID/lab6/README.md` in your own repository. Follow [the instructions](lab6-instruction.md). Put your screenshots in `lab6/images/` and your function code in `lab6/lambda_function.py`.

- **Student name: CHI Sav Moeng**
- **Student ID: e20220753**
- **Learner Lab user name:voclabs/user5619308=CHI_SAV_MOENG**
- **Bucket name:my-bucket-033520779820**
- **Date completed:2026-12-13** 

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)
![Uploaded file moved into its type folder](images/01-s3-organized1.png)
![Uploaded file moved into its type folder](images/01-s3-organized2.png)
Which files did you upload, and which folders did the function create?

I uploaded `test.png` and `farmer.jpg`. The function created the `png/` and `jpg/` folders (prefixes) and moved each file into the folder matching its file extension.

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.

   1. The AWS console sends the upload to Amazon S3, and S3 stores the file in the bucket under the uploaded object key.
   2. The S3 object-created PUT event matches the configured S3 event notification and asynchronously invokes AWS Lambda.
   3. Lambda starts the Python runtime, passes the S3 event to `lambda_handler`, and loads the AWS Identity and Access Management (IAM) execution role `LabRole`.
   4. The function reads the bucket name and object key from the event, determines the file extension, copies the object to a key such as `png/test.png`, and deletes the original object.
   5. The function calls S3 to list objects and count the files in each extension folder.
   6. `print()` sends the result, for example `We have 1 png file(s).`, to the Lambda runtime. Lambda automatically forwards standard output to Amazon CloudWatch Logs. IAM authorizes the role, and Amazon S3 and Lambda perform the operations.

2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?

   A PUT trigger is limited to objects created by direct uploads and avoids other S3 object-created operations. It makes this lab's trigger predictable because the Lambda function then receives direct upload events only.
   
   **All object create events** would also invoke Lambda for operations such as `POST`, `COPY`, and completed multipart uploads. The function's own `copy_object` operation could create a destination object and trigger another invocation in the same bucket. That can cause extra or repeated processing and, with this function's copy/delete logic, potentially delete a newly copied object or create a recursive loop. Real deployments should use a destination prefix or bucket outside the trigger, an event filter, and idempotent code.

3. The function uses `LabRole`. Which two permissions does this role need for the function to work?

   - **Amazon S3 permissions:** allow `s3:ListBucket` on the bucket, plus `s3:GetObject` on the source object and `s3:PutObject`/`s3:DeleteObject` for the copy and delete operations.
   - **Amazon CloudWatch Logs permissions:** allow creating and writing log streams, including `logs:CreateLogGroup`, `logs:CreateLogStream`, and `logs:PutLogEvents`, so the Lambda runtime can store the `print()` output.

4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

   AWS Lambda runs the code on AWS-managed compute infrastructure. Lambda starts and shuts down the execution environment for you; you do not start or maintain a server.
   
   You pay for the number of Lambda requests and the execution time measured in GB-seconds (memory allocated multiplied by execution duration), subject to account and Free Tier limits. In this lab's complete solution, AWS S3 storage and requests and CloudWatch Logs storage can also incur charges. AWS does not charge for an idle server because no server is managed by you.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.

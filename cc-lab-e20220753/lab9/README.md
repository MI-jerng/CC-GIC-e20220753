# Cloud Lab 9 Submission — Amazon ECS

- **Student name: CHI Sav Moeng**
- **Student ID: e20220753**
- **Learner Lab user name:voclabs/user5619308=CHI_SAV_MOENG**
- **Build environment used: ec2-54-90-136-96.compute-1.amazonaws.com** EC2 instance
- **Date completed: 27-12-2026**

---

## 1. Image in ECR

![ECR repository with the latest image](images/01-ecr-image.png)

## 2. Target group health

![Two healthy targets](images/02-target-health.png)

## 3. ECS service

![ecs-demo-service with 2 running tasks](images/03-ecs-service.png)

## 4. Load balancer

![ecs-demo-alb details](images/04-load-balancer.png)

## 5–6. Application in two Availability Zones

![Zone us-east-1a](images/05-app-zone-a.png)

![Zone us-east-1b](images/06-app-zone-b.png)

## Application files

- [app/app.py](app/app.py)
- [app/Dockerfile](app/Dockerfile)

---

## Questions

1. Put these in the order they happen and say what each does: `docker push`, `docker build`, `docker login`, `docker tag`.

   The order is:

   1. `docker login` authenticates Docker with the Amazon ECR registry.
   2. `docker build` creates a local container image from the `Dockerfile`.
   3. `docker tag` assigns the ECR repository URI and version/tag to the local image.
   4. `docker push` uploads the tagged image to the ECR repository.

2. What is the difference between the ECR **repository**, the ECS **task definition**, a **task** and the ECS **service**?

   - **ECR repository:** A private Docker registry that stores the container images.
   - **ECS task definition:** A configuration template describing how to run one or more containers, including the image, CPU, memory, networking, ports, IAM roles, and environment variables.
   - **ECS task:** A running instance of a task definition.
   - **ECS service:** ECS configuration that maintains the desired number of running tasks and replaces tasks that stop or become unhealthy.

3. `ecs-task-sg` allows port 5000 only from `alb-sg`. What would happen if you opened `http://<task-public-IP>:5000` directly in your browser? Why is this rule safer than allowing port 5000 from anywhere?

   The connection would normally time out or be refused because the task security group accepts port 5000 only from `alb-sg`, not directly from the browser's public IP. Even if the task has a public IP, it must still pass the security-group rule.

   This rule is safer because it exposes port 5000 only to the load balancer. Internet clients must go through the ALB, while direct access to individual tasks is blocked.

4. Why must the target group use the target type **IP addresses** for Fargate tasks?

   Fargate tasks receive their own elastic network interface and private IP address. The ALB therefore registers and health-checks each task by its IP address rather than an EC2 instance ID.

5. Stop one of the two tasks in the console (optional). What does the service do, and why?

   The ECS service detects that only one task remains instead of the desired two and starts a replacement task. This happens because the service automatically maintains the configured desired task count and self-heals after a task failure or manual stop.

## Clean up

- [x] ECS service and cluster deleted.
- [x] Load balancer and target group deleted.
- [x] Cloud9 environment (or EC2 build instance) deleted.
- [x] ECR repository deleted.
- [x] Security groups `ecs-task-sg` and `alb-sg` deleted.

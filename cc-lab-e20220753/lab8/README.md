# Cloud Lab 8 Submission — Cost Estimation

- **Student name: CHI Sav Moeng**
- **Student ID: e20220753**
- **Date completed: 26-12-2026**
- **Public estimate link:https://calculator.aws/#/estimate?&id=d4d1190f0111474b43094436e69eedff51c10d0d**
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)
![Elastic Load Balancing configuration](images/02-load-balancer-1.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)
![EC2 configuration](images/03-ec2-1.png)
![EC2 configuration](images/03-ec2-2.png)
![EC2 configuration](images/03-ec2-3.png)
![EC2 configuration](images/03-ec2-4.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 32.19 | 386.31 |
| Amazon RDS for MySQL | 285.07 | 3420.84 |
| **Total** | 368.73 | 4424.76 |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

1. Which service costs the most in your estimate? Give one reason from its configuration.
   
   Amazon RDS for MySQL costs the most at $285.07 per month. It uses a `db.m6g.large` instance with a Multi-AZ deployment and 100 GB of General Purpose SSD (`gp2`) storage.

2. Change the RDS deployment from **Multi-AZ** to **Single-AZ** (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?

   The RDS cost decreases because you no longer pay for the standby instance in another Availability Zone. It should be approximately half of the Multi-AZ monthly cost, or about $142.54 per month, before rounding or other AWS region-specific charges. With Single-AZ, you lose the secondary database instance and automatic failover protection, so an Availability Zone failure or primary-instance failure can cause downtime.

3. The EC2 workload uses **Daily spike traffic** (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?

   The second EC2 instance is only needed during the configured peak period of 8 hours 30 minutes per workday. Running only one instance at baseline and the second during peaks avoids paying for the additional instance continuously.

4. Why is it useful to estimate the cost of an architecture **before** deploying it?

   Estimating the cost beforehand helps identify expensive services and components, compare configuration alternatives, and ensure the architecture fits the organization's budget before AWS resources are deployed.


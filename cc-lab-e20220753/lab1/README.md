# Cloud Lab 1 Submission — Amazon EC2


- **Student name: CHI Sav Moeng**
- **Student ID: e20220753**
- **Learner Lab user name:voclabs/user5619308=CHI_SAV_MOENG**
- **Date completed:22/10/2026**

---

## Part 1.1 — An Amazon EC2 Walkthrough

### Security group

![Security group inbound rules](images/01-security-group.png)

### Key pair

![Key pair](images/02-key-pair.png)

### Instance details

![Instance details](images/03-instance-details.png)

### Browser test

![Browser test](images/04-browser-test.png)

### SSH connection

![SSH connection](images/05-ssh-connection.png)

Did you connect with your own SSH client or with EC2 Instance Connect? 
- Conntect with EC2 Instance

---

## Part 1.2 — EC2 Web Solution (Challenge)

### Launch configuration

![Launch configuration](images/06-challenge-launch.png)

### Security group

![Challenge security group](images/07-challenge-security-group.png)

### Running instance

![Challenge instance](images/08-challenge-instance.png)

### Commands on the instance

![Terminal commands](images/09-challenge-terminal.png)

Paste the commands you ran to install the web server and create `index.html`:

```bash
sudo dnf update -y
sudo dnf install -y httpd
sudo systemctl enable --now httpd
echo "Welcome to the EC2 Challenge" | sudo tee /var/www/html/index.html
sudo systemctl status httpd
```

### Browser test

![Welcome to the EC2 Challenge](images/10-challenge-browser.png)

---

## Questions

1. Your security group has an SSH rule and an HTTP rule. What does each one let you do? What would stop working if you deleted the HTTP rule?
- The SSH rule (port 22) allows me to connect remotely to my EC2 instance through a terminal to execute commands and manage the server.
- The HTTP rule (port 80) allows users to access the web server through a browser using HTTP. If I deleted the HTTP rule, external users would no longer be able to access my website through port 80, even if Apache were running correctly.

2. In Part 1.1 you never logged in to install the web server. What installed it, and when did it run?
- The EC2 instance's user data script installed the Apache web server automatically. AWS executed the script when the instance first launched and initialized. The script updated the packages, installed Apache (httpd), started the service, enabled it to start automatically after reboot, and created the index.html page.
3. Why does the web page open with `http://` but not with `https://`?
- The web server was configured to serve the website over HTTP on port 80. HTTPS requires TLS/SSL configuration and a server listening for HTTPS connections, usually on port 443. Since I did not configure HTTPS for this lab, the website works through http:// but not https://.

4. Part 1.2 asked for a 10 GiB root volume. Where in the launch settings did you set it, and how can you check the size on the running instance?
- I set the root volume size to 10 GiB in the EC2 instance launch settings under Configure storage, in the root volume's Size field. To check it after launch, I can select my running EC2 instance in the AWS console and open the Storage tab. The attached root EBS volume should show a size of 10 GiB.

## Problems and how I solved them (optional)

When connecting to my EC2 instance through SSH, I initially received an error because SSH could not find my private key file (.pem). I checked the file location and corrected the key path in my SSH command. After using the correct path, I was able to connect to the instance successfully.

## AI note (optional)

I used an AI tool to help troubleshoot my SSH connection. It suggested checking the location of my .pem file and using its correct path in the SSH command. I verified the suggestion by connecting successfully to my EC2 instance.

## Clean up

- [x] Part 1.1: instance terminated, key pair and security group deleted.
- [x] Part 1.2: instance terminated, security group (and key pair, if any) deleted.
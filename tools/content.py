"""Public, editorial data only. Project IDs are stable deep links."""

SERVICES = {
    "aws-platform": {
        "name": "AWS platform engineering",
        "title": "AWS Cloud Architect & EKS Freelancer",
        "description": "Plan a migration, run Kubernetes on Amazon EKS or move ECS services across AWS accounts. Explore my platform work at TUI and BMW.",
        "intro": "Your teams need to move applications to AWS while keeping existing services running. I plan the migration with the people who will operate the platform and stay involved through cutover and handover.",
        "work": [
            ("Choosing a container platform", "I compare the deployment and access model of each workload with the team’s operational capacity. For EKS, I define namespaces, role-based access, ingress and scaling. For ECS, I map task definitions, service permissions and Fargate resource requirements."),
            ("Moving a service between accounts", "I inventory the service’s dependencies, including network routes, identities, secrets and data stores. I recreate the target infrastructure as code and agree on health checks and rollback criteria before switching traffic."),
            ("Controlling AWS costs", "I review utilisation alongside invoices, then check whether capacity settings and scaling rules reflect actual demand. At TUI I was responsible for both the architecture and the budget. The cost reduction there was specific to that environment.")
        ],
        "question": "Can you take over an existing Kubernetes platform?",
        "answer": "Yes. I start with cluster versions, access, resource limits and restore procedures. I use that review to prioritise upgrades and give the team a plan for ongoing operations.",
        "projects": ["tui", "bmw"]
    },
    "infrastructure-as-code": {
        "name": "Terraform & AWS CDK",
        "title": "Terraform & AWS CDK Freelancer",
        "description": "Reusable Terraform modules, AWS CDK in TypeScript and automated infrastructure tests. See how I worked with BMW and DB Regio.",
        "intro": "When a change works in test and fails in production, I check how the environments are defined, what the pipeline tested and which settings still depend on manual steps.",
        "work": [
            ("Refactoring Terraform", "I map the resources managed in each state file, check remote backends and separate environment inputs from reusable modules. I review the plan with the team for unintended replacements before applying changes."),
            ("Building CDK stacks", "I use TypeScript and Node.js to model AWS resources in the Cloud Development Kit. At BMW I used CDK to build out the platform for containerised services moving to new AWS accounts."),
            ("Testing infrastructure changes", "I add unit checks for the generated configuration and integration tests for the deployed resources. A pipeline can then flag, for example, a missing service permission before the team moves a workload.")
        ],
        "question": "Do we have to replace Terraform to use CDK?",
        "answer": "No. I worked with both at DB Regio. I give each resource a single owner and make dependencies between stacks and modules explicit so two deployments do not compete over the same infrastructure.",
        "projects": ["bmw", "db-regio"]
    },
    "devops": {
        "name": "CI/CD, GitOps & observability",
        "title": "DevOps Freelancer for GitLab CI/CD & GitOps",
        "description": "I automate releases with GitLab CI/CD, Jenkins, Helm and Flux, and help teams investigate incidents with metrics, logs and deployment history.",
        "intro": "When a release fails, the first question is where it failed. I connect build and deployment history with runtime monitoring so developers and operators can trace the same change.",
        "work": [
            ("From a commit to a release", "I separate build, test and deployment stages in GitLab CI/CD or Jenkins. For Kubernetes workloads, I use Helm and Kustomize to describe releases and Flux to reconcile the cluster with Git."),
            ("From an alert to a cause", "I work with the on-call team to identify the signals that justify waking someone up. I use Prometheus and Grafana for metrics, CloudWatch for AWS signals and OpenSearch for log searches."),
            ("Operating a data pipeline", "A healthy container can still deliver stale data. For Kafka workloads, I look at source data, connector errors and consumer lag together. At DB Regio I built a connector that processed Parquet files from S3 for Amazon MSK.")
        ],
        "question": "Can you work with an existing Jenkins installation?",
        "answer": "Yes. At TUI I administered Jenkins alongside GitLab CI/CD. At BMW I extended Jenkins pipelines with automated infrastructure tests. I can start with one problematic release path and retain the existing tooling.",
        "projects": ["tui", "db-regio", "bmw"]
    },
    "amazon-bedrock": {
        "name": "AI agents with Amazon Bedrock",
        "title": "Amazon Bedrock Freelancer for AI Agents",
        "description": "Python and LLM integration for GitLab pipeline failures, code review and deployment configuration analysis. See the DB Regio project.",
        "intro": "I build Python agents that investigate failed builds and put proposed fixes where engineers already review code. At DB Regio, the output was a GitLab merge request linked from an automated notification.",
        "work": [
            ("Diagnosing a failed build", "I identify the failed job and the relevant log lines, then use a large language model through Amazon Bedrock to interpret the failure in the context of the code. A useful proposal points the reviewer to the failing step and the change to test."),
            ("Comparing deployment settings", "I compare configuration across development, test and production. I separate intentional differences, such as capacity, from discrepancies worth investigating. I also build agents for automated code analysis."),
            ("Reviewing the proposed change", "I scope repository access, agree which inputs may reach the model and keep approval with the team. For a pilot, I recommend replaying known failures and checking the proposed changes against the original tests.")
        ],
        "question": "Does the agent deploy its own fixes?",
        "answer": "The DB Regio agent opened a merge request with a suggested fix and notified the team. For a new integration I recommend keeping the existing review and deployment gates in place.",
        "projects": ["db-regio"]
    },
}

PROJECTS = {
    "db-regio": ("Deutsche Bahn · DB Regio", "04/2024 – 10/2026", "DevOps Engineer & Integration Developer",
        "The production platform needed data connectors and a way to investigate failed GitLab pipelines. I worked on both the Java services and their delivery infrastructure.",
        "I developed a Python agent using Amazon Bedrock, added infrastructure tests to GitLab CI/CD and built a Python and Spark connector for Parquet files in S3. I also implemented AI-assisted analysis of deployment configuration differences across environments.",
        "Failed pipelines could generate merge requests with suggested fixes and notify the team with a link. The connector transferred data to Apache Kafka on Amazon MSK.",
        "amazon-bedrock"),
    "bmw": ("BMW", "11/2022 – 04/2024", "Platform Engineer",
        "Containerised services needed to move to new AWS accounts while the team continued to operate the existing platform.",
        "I built infrastructure with AWS CDK, TypeScript and Node.js, provisioned ElastiCache for Redis and extended Jenkins with infrastructure unit and integration tests.",
        "I migrated Docker services running on ECS to their target accounts and extended monitoring and alerting with Grafana, OpenTelemetry, OpenSearch and Thanos.",
        "infrastructure-as-code"),
    "tui": ("TUI", "01/2017 – 10/2022", "Cloud Architect, DevOps Engineer & Developer",
        "TUI needed a central AWS platform for business-critical applications. I held overall technical and financial responsibility for the AWS and EKS infrastructure.",
        "I built the platform, migrated the existing environment and operated Kubernetes clusters. I used Terraform for infrastructure and Helm, Flux and Kustomize for application delivery. I reviewed resource use and operating costs together.",
        "I standardised deployments for development teams and reduced AWS costs by approximately 25% through resource and cost optimisation.",
        "aws-platform"),
    "hdi": ("HDI", "06/2016 – 12/2016", "Product Owner & Lead Architect",
        "Introducing a new automation environment required agreement on priorities across engineering, operations, business teams and management.",
        "I led the project and technical design for Automic Automation (UC4), coordinated requirements and introduced Kanban with Jira.",
        "I oversaw the rollout of the automation environment and established a shared way to prioritise technical work.",
        "skills#operations"),
    "volkswagen": ("Volkswagen Financial Services", "11/2014 – 01/2016", "Software Developer",
        "The operations team needed visibility into business-critical Automic processes to identify system and process failures.",
        "I developed monitoring software in Java and JavaScript and automated tasks with Bash on Linux. I investigated failures in the monitored workflows.",
        "The team gained a monitoring tool for UC4 processes. I used technical analysis to identify and resolve process issues.",
        "devops"),
}

# Each row represents one assessment in V11. Keep combined ratings together.
SKILLS = {
    "cloud": ("Cloud & containers", "tui", {
        3: ["Amazon Web Services (AWS)", "Kubernetes / Amazon Elastic Kubernetes Service (EKS)", "Docker", "Amazon Elastic Container Service (ECS)", "AWS Fargate", "Amazon Elastic Compute Cloud (EC2)", "Auto Scaling Groups (ASG)", "ECS task definitions", "ECS services", "Linux"],
        2: ["Amazon Elastic Container Registry (ECR)", "AWS Batch", "AWS Lambda"]}),
    "network": ("AWS networking", "bmw", {
        3: ["Virtual Private Cloud (VPC)", "Application Load Balancer (ALB)", "Network Load Balancer (NLB)", "Security groups", "Network access control lists (NACL)", "Public / private subnets"],
        2: ["Route 53", "NAT gateway", "Internet gateway", "VPC peering", "Transit Gateway (TGW)", "VPC endpoints", "AWS PrivateLink", "API Gateway", "CloudFront"]}),
    "security": ("Security & IAM", "tui", {
        3: ["Identity and Access Management (IAM)", "OpenID Connect (OIDC)", "Key Management Service (KMS)", "AWS Secrets Manager", "AWS Systems Manager (SSM)", "SSM Parameter Store", "AWS Certificate Manager (ACM)", "AWS Security Token Service (STS) / AssumeRole", "Least privilege", "Security by design", "Vulnerability management", "System hardening"],
        2: ["CloudTrail", "AWS Config", "AWS Web Application Firewall (WAF)", "GuardDuty", "Security Hub"]}),
    "storage": ("Storage & integration", "db-regio", {
        3: ["Elastic Block Store (EBS)", "Elastic File System (EFS)", "Simple Queue Service (SQS)", "Simple Notification Service (SNS)", "AWS Backup"],
        2: ["Amazon Simple Storage Service (S3)"], 1: ["AWS Database Migration Service (DMS)"]}),
    "streaming": ("Databases & streaming", "db-regio", {
        3: ["Amazon Relational Database Service (RDS)", "Amazon Aurora", "PostgreSQL", "Apache Kafka / Amazon Managed Streaming for Apache Kafka (MSK)"],
        2: ["ElastiCache (Redis)", "DynamoDB", "Glue Schema Registry", "Apache Spark"]}),
    "monitoring": ("Monitoring & observability", "bmw", {
        3: ["Grafana", "CloudWatch"], 2: ["Prometheus", "OpenSearch"], 1: ["OpenTelemetry", "Thanos"]}),
    "iac": ("Infrastructure as Code (IaC)", "bmw", {
        3: ["Terraform", "Terraform modules / remote state / backends", "AWS Cloud Development Kit (CDK)", "Helm", "Flux / GitOps", "AWS Command Line Interface (CLI)", "AWS Software Development Kit (SDK) / Boto3"],
        2: ["AWS CloudFormation", "Argo CD"], 1: ["Ansible"]}),
    "software": ("Software engineering", "volkswagen", {
        3: ["TypeScript"], 2: ["Node.js", "Java / Spring Boot", "Python", "Bash / Shell"]}),
    "delivery": ("CI/CD & deployment", "tui", {
        3: ["GitLab CI/CD", "Git", "Continuous integration and continuous delivery (CI/CD)", "Docker Compose", "Dockerfile", "Multi-stage builds", "Blue-green deployments", "Canary deployments", "Rolling updates"],
        2: ["GitLab Runner", "Jenkins", "Test automation"]}),
    "ai": ("AI / LLM engineering", "db-regio", {
        3: ["Codex / Claude / Kiro", "AI-assisted development & troubleshooting"],
        2: ["Amazon Bedrock", "AI agents", "Large language model (LLM) integration", "AI prompt / context engineering"]}),
    "operations": ("Operations & methods", "hdi", {
        3: ["Scrum / Kanban", "Troubleshooting", "Incident & change management / ITIL", "Root cause analysis (RCA)", "Backup & recovery", "Developer enablement"],
        2: ["Project management"]}),
    "migration": ("Migration & enablement", "tui", {
        3: ["Cloud migration", "Cutover management", "Operational handover", "Technical documentation", "Knowledge transfer"]}),
}

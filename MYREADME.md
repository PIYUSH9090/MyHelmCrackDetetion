# 🚀 Crack Detection App Infrastructure Deployment on GCP

This project provides a complete setup for provisioning infrastructure on **Google Cloud Platform (GCP)** using **Terraform** and **GitHub Actions**. It includes steps to create a service account, enable required APIs, and deploy a Kubernetes cluster for the Crack Detection application.

---

## 🛠️ Prerequisites

Before running the GitHub Action pipelines, the following steps **must be done manually**:

---

## 1️⃣ Create GCP Project Manually

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Click on **Project Selector (top bar)** → **New Project**.
3. Name your project, e.g., `concrete-detection`, and click **Create**.
4. Note down the **Project ID** (you will need it in the GitHub repo secrets).

---

## 2️⃣ Create Service Account Manually

1. Navigate to **IAM & Admin → Service Accounts**.
2. Click **Create Service Account**.
   - **Name:** `empowerinnovate-sa`
   - **ID:** `empowerinnovate-sa`
3. Click **Create and Continue**.
4. Grant the following roles:
   - `Project IAM Admin`
   - `Service Account Admin`
   - `Service Account Key Admin`
5. Click **Done**.

---

## 3️⃣ Enable Required APIs

Go to **APIs & Services → Library** and enable the following:

- **IAM API**
- **Compute Engine API**
- **Kubernetes Engine API**
- **Cloud Resource Manager API**
- **Service Usage API**

---

## 4️⃣ Create & Download Service Account Key

1. In **IAM & Admin → Service Accounts**, select your `empowerinnovate-sa` account.
2. Go to the **Keys** tab → **Add Key → Create New Key** → Select `JSON` → Click **Create**.
3. Save the downloaded `JSON` key securely.

---

## 5️⃣ Add Secrets to GitHub

Go to your GitHub repo → **Settings → Secrets and variables → Actions** → **New repository secret**:

| Secret Name                  | Value (Example)                                                  |
|-----------------------------|------------------------------------------------------------------|
| `GCP_PROJECT_ID`            | `concrete-detection-6-461512`                                   |
| `GCP_SERVICE_ACCOUNT_KEY`   | Paste the content of the JSON key file                          |

> 🔐 Note: Make sure to **base64 encode** the `GCP_SERVICE_ACCOUNT_KEY` or use GitHub Actions secrets manager securely.

---

## 6️⃣ GitHub Actions: Create Service Account for Kubernetes Cluster

Once the secrets are added and manual setup is complete, push to `main` or trigger the GitHub Action to:

✅ Create an **application-specific service account**  
✅ Assign required IAM roles  
✅ Prepare for GKE provisioning via Terraform

---

## 7️⃣ Terraform: Provision Kubernetes Cluster

Terraform code (already present in the repo) is executed via a GitHub Action pipeline to:

- Provision a **GKE Cluster**
- Configure node pools and network settings
- Prepare the environment for application deployment

---

## 🔁 Deployment Flow Summary

```mermaid
graph LR
A[Manually Create GCP Project] --> B[Create Service Account]
B --> C[Enable Required APIs]
C --> D[Download & Add JSON Key to GitHub Secrets]
D --> E[Trigger GitHub Actions]
E --> F[Create App-Specific SA + IAM Roles]
F --> G[Terraform Provisions GKE Cluster]

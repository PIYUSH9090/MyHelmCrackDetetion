# 🚀 Crack Detection App Infrastructure Deployment on GCP

This project provides a complete setup for provisioning infrastructure on **Google Cloud Platform (GCP)** using **Terraform** and **GitHub Actions**. It includes steps to create a service account, enable required APIs, and deploy a Kubernetes cluster for the Crack Detection application.

---

## 🛠️ Prerequisites

Before running the GitHub Action pipelines, **complete the following steps manually**:

---

## 1️⃣ Create GCP Project

📷 **Screenshot:** After project creation, show project selector dropdown highlighting the new project.

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Click on **Project Selector (top bar)** → **New Project**.
3. Name your project (e.g., `concrete-detection`) and click **Create**.
4. **Note down the Project ID** for use in GitHub Secrets.

✅ **Expected Output:**  
New project appears in project list:  
![Project Screenshot](screenshots/gcp-project-created.png)

---

## 2️⃣ Create Service Account

📷 **Screenshot:** Show the service account list after creation.

1. Navigate to **IAM & Admin → Service Accounts**.
2. Click **Create Service Account**.
   - **Name:** `empowerinnovate-sa`
   - **ID:** `empowerinnovate-sa`
3. Click **Create and Continue**.
4. Assign roles:
   - `Project IAM Admin`
   - `Service Account Admin`
   - `Service Account Key Admin`
5. Click **Done**.

✅ **Expected Output:**  
Service account created and visible:  
![Service Account Screenshot](screenshots/gcp-service-account-created.png)

---

## 3️⃣ Enable Required APIs

📷 **Screenshot:** Show enabled APIs in the API dashboard.

Navigate to **APIs & Services → Library** and enable the following APIs:

- Compute Engine API
- Kubernetes Engine API
- Cloud Resource Manager API
- Service Usage API

✅ **Expected Output:**  
All APIs should show “Enabled” status:  
![APIs Enabled Screenshot](screenshots/gcp-apis-enabled.png)

---

## 4️⃣ Create & Download Service Account Key

📷 **Screenshot:** Show download dialog and final JSON key file saved locally.

1. Go to **IAM & Admin → Service Accounts** → Select `empowerinnovate-sa`.
2. Go to the **Keys** tab → **Add Key → Create New Key** → Select **JSON**.
3. Click **Create** and save the JSON file.

✅ **Expected Output:**  
JSON file downloaded:  
![Download Key Screenshot](screenshots/gcp-download-sa-key.png)

---

## 5️⃣ Add Secrets to GitHub

📷 **Screenshot:** Show GitHub secrets UI with masked value input.

Go to your GitHub repo → **Settings → Secrets and variables → Actions** → **New repository secret**:

| Secret Name                | Value (Example)                          |
|---------------------------|------------------------------------------|
| `GCP_PROJECT_ID`          | `concrete-detection-6-461512`            |
| `GCP_SERVICE_ACCOUNT_KEY` | Paste content of the JSON key securely   |

🔐 **Note:** No need to base64 encode. GitHub will mask this automatically.

✅ **Expected Output:**  
Secrets added successfully:  
![GitHub Secrets Screenshot](screenshots/github-secrets-added.png)

---

## 6️⃣ Run GitHub Action: Create App-Specific Service Account

📷 **Screenshot:** Show GitHub Action being triggered and running.

This GitHub Action pipeline will:

- Create **App-specific Service Account**
- Assign necessary IAM roles

✅ **How to Trigger:**  
Push any changes to the `main` branch or use the **"Run Workflow"** button on GitHub.

✅ **Expected Output:**  
Pipeline starts and completes successfully:  
![GitHub Action Run Screenshot](screenshots/github-action-create-sa.png)

✅ **Verify in GCP:**  
App-specific service account will be visible under **IAM & Admin → Service Accounts**:  
![GCP SA Created Screenshot](screenshots/gcp-app-service-account.png)

---

## 7️⃣ Terraform: Provision GKE Cluster

📷 **Screenshot:** Show Terraform provisioning logs from GitHub Actions and GKE dashboard.

The GitHub Action will now run Terraform code to:

- Provision a **GKE Cluster**
- Configure node pools
- Set up basic networking

✅ **Expected Output:**  
Pipeline logs showing successful GKE creation:  
![Terraform Logs Screenshot](screenshots/github-action-terraform.png)

✅ **Verify in GCP:**  
GKE Cluster appears in GCP Console → **Kubernetes Engine → Clusters**:  
![GKE Cluster Screenshot](screenshots/gke-cluster-created.png)

---

## 📦 Deployment Flow Summary

```mermaid
graph LR
A[Create GCP Project] --> B[Create Service Account]
B --> C[Enable APIs]
C --> D[Download & Add Key to GitHub]
D --> E[Run GitHub Action]
E --> F[Create App-Specific SA]
F --> G[Terraform Provisions GKE]

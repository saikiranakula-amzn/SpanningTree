# Amazon SageMaker HyperPod Resiliency Features

## Core Resiliency Features

### Shared across Slurm & EKS

| Feature | Description |
|---|---|
| **Health Monitoring Agent/System** | Continuously monitors cluster node health, detects hardware failures (GPU, networking, storage) |
| **Basic Health Checks** | Lightweight checks on node startup and periodically — verify GPU presence, driver status, EFA connectivity |
| **Deep Health Checks (Burn-in Tests)** | Invasive GPU/network stress tests (NCCL, DCGM diagnostics) at node startup to catch subtle hardware defects before workloads land |
| **Automatic Node Recovery** | Detects faulty nodes and automatically replaces them with healthy ones without manual intervention |
| **Manual Node Quarantine/Replace/Reboot** | Admins can manually isolate, replace, or reboot problematic nodes |

### Slurm-specific

| Feature | Description |
|---|---|
| **Slurm Controller Node Resiliency** | HA for the Slurm controller — survives controller node failures |
| **Auto-Resume (Job Checkpoint Resume)** | Automatically re-queues and resumes training jobs from the last checkpoint after node replacement (clusters >16 nodes) |
| **GRES-aware Auto-Resume** | Extended auto-resume for nodes with Generic Resources (GPUs); re-queues jobs even when Slurm normally forbids node reallocation |
| **Hung Job Detection** | Detects training jobs that stop making progress (hang) and takes corrective action |

### EKS-specific

| Feature | Description |
|---|---|
| **Kubernetes Resource Monitoring Agent** | Monitors K8s-level resources and node conditions |
| **Resilience-related Kubernetes Labels** | HyperPod auto-applies labels (health status, deep-health-check result) to nodes for scheduling decisions |
| **PyTorchJob Auto-Resume** | Kubeflow PyTorchJob auto-resume after node replacement |
| **Suggested Resilience Configurations** | Prescriptive guidance for PodDisruptionBudgets, tolerations, and node affinity |

## Feature Release Timeline

| Date | Feature |
|---|---|
| **Nov 29, 2023** | HyperPod launch with Slurm — health checks, auto-resume, node replacement |
| **Feb 15, 2024** | `UpdateClusterSoftware` API for security patching |
| **Mar 27, 2024** | Increased auto-resume timeout to 60 min; improved node replacement (no Slurm controller restart) |
| **Jun 20, 2024** | Additional EBS storage per instance group |
| **Aug 20, 2024** | GRES-aware auto-resume; improved DCGM/nvidia-smi health checks |
| **Sep 10, 2024** | EKS orchestration support (with EKS resiliency features); CloudFormation & Terraform support |
| **Oct 31, 2024** | Cluster scale-down at instance/group level; P5e, G6, Trn2 support |
| **Nov 15, 2024** | Trn1/Trn1n support; improved Slurm log rotation |
| **Nov 24, 2024** | Multi-AZ cluster support |
| **Dec 13, 2024** | CloudWatch Slurm metrics (CPU/GPU/memory/node counts) |
| **Dec 21, 2024** | C6gn, C6i, M6i, R6i, Trn1, Trn1n instance types; enhanced Slurm error logging |
| **Jan 09, 2025** | IPv6 support |
| **Feb 06, 2025** | Multi-AZ per-instance-group subnet/security group configuration |
| **Feb 20, 2025** | Delete instance groups from clusters |
| **Mar 16, 2025** | Granular IAM condition keys (InstanceTypes, VpcSubnets, VpcSecurityGroupIds) |
| **Apr 03, 2025** | Quickstart CloudFormation templates; I3en, M7i, R7i instance support |
| **May 01, 2025** | Usage-based cost reporting for EKS clusters |
| **Aug 04, 2025** | Public AMIs and custom AMI support |
| **Apr 16, 2026** | Flexible instance groups (priority-based multi-instance-type provisioning) |
| **Nov 11, 2026** | Dynamic ENI attachment for increased pods per node |
| **Nov 16, 2026** | Cluster operations tracking (`ListClusterOperations`, `DescribeClusterOperation` APIs) |
| **Nov 20, 2026** | `MoveClusterNodes` API — move nodes between instance groups/clusters without termination |

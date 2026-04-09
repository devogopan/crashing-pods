# Debug Runbook: crashing-hello

## Overview
This runbook helps diagnose and fix common issues in the `crashing-hello` Kubernetes application.

---

## Problem 1: Pod in CrashLoopBackOff (Wrong ENV Variable)

### Symptoms
- Pod status: `CrashLoopBackOff`
- Application not accessible

### Steps to Diagnose
1. Check pod status:
   kubectl get pods -l app=crashing-hello

2. View logs:
   kubectl logs <pod-name>

### Expected Error
Missing or wrong GREETING env var

### Resolution
1. Update environment variable:
   kubectl set env deployment/crashing-hello GREETING=hello

2. Verify:
   kubectl get pods
   kubectl logs <new-pod-name>

---

## Problem 2: Curl Not Responding

### Symptoms
- Pod is running
- Curl to service fails
- May be pod is error as well

### Steps to Diagnose
1. Check service:
   kubectl get svc crashing-hello

2. Check endpoints:
   kubectl get endpoints crashing-hello

3. Check pod status:
   kubectl get pods -l app=crashing-hello

4. View logs:
   kubectl logs <pod-name>


### Issue
- May be endpoints empty → label mismatch
- May be pod is crashing

### Resolution
1. Verify labels:
   kubectl get pods --show-labels

2. Fix deployment labels if needed:
   Ensure:
   app=crashing-hello

3. Reapply deployment:
   kubectl apply -f deployment.yaml

4. if the pod is crashing follow steps for problem 1 given above.


---

## Problem 3: Pod Running but Wrong Response

### Symptoms
- `/hello` returns `not found`

### Steps to Diagnose
1. Exec into pod:
   kubectl exec -it <pod-name> -- sh

2. Test locally:
   wget -qO- http://localhost:3000/hello

### Issue
- Application logic issue

### Resolution
1. Fix application code (ensure `/hello` route exists)
2. Rebuild image
3. Update deployment:
   kubectl set image deployment/crashing-hello hello=<new-image>

---

## Problem 4: ImagePullBackOff

### Symptoms
- Pod stuck in `ImagePullBackOff`

### Steps to Diagnose
1. Describe pod:
   kubectl describe pod <pod-name>

### Common Causes
- Incorrect image name
- Private registry without credentials

### Resolution
1. Fix image:
   kubectl set image deployment/crashing-hello hello=node:18-alpine

2. (If private repo) add secret:
   kubectl create secret docker-registry ...

---

## Problem 5: Readiness Probe Failure

### Symptoms
- Pod running but no traffic
- Service not routing requests

### Steps to Diagnose
1. Describe pod:
   kubectl describe pod <pod-name>

2. Look for:
   Readiness probe failed

### Resolution
1. Fix probe config:
   readinessProbe:
     httpGet:
       path: /hello
       port: 3000

2. Apply changes:
   kubectl apply -f deployment.yaml

3. Verify:
   kubectl get pods
   kubectl describe pod <pod-name>

---

## Verification Steps

After fixing any issue:

1. Port-forward service:
   kubectl port-forward svc/crashing-hello 8080:80

2. Test endpoint:
   curl http://localhost:8080/hello

Expected output:
helloworld

---
Deployment Strategy: Real-time PII Defense

Where to deploy : API Gateway Plugin

Why API Gateway?
* All data passes through the gateway before reaching backend services.
* Easy to manage in one place instead of updating every service.
* Centralized and fast, so less work later.

How it works
* Wrap the PII detection script as a small plugin/service.
* Gateway sends all incoming/outgoing data to the plugin.
* Plugin scans and redacts PII, then passes safe data forward.

Steps
1. Put the script inside the gateway as a plugin.
2. Update gateway config so traffic goes through it.
3. Test with some requests to confirm redaction.
4. Add logging for PII detections.

Pros
* Simple and centralized.
* Low latency and fast.
* No need to edit backend code.

Cons
* Won’t protect data that bypasses the gateway.

Summary:
Best to run this as an API Gateway plugin so it’s centralized, easy to maintain, and protects all services at once.

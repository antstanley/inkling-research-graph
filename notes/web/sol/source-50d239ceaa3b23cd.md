---
type: document
title: "Autoscaling — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/scaling-performance/autoscaling/autoscaling.html
description: Findings from the retrieved public document.
source_sha256: 9229dfe6b1faaef213f9ed953bc2f203c8dc27ff9a32779a3771adb189364bd2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- AIBrix’s PodAutoscaler uses the selected scaling strategy to calculate a desired replica count from the observed metric value and its configured target. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/autoscaling/autoscaling.html)
- The GPU optimizer uses offline benchmark profiles and a service-level objective to compute a replica count, which it exposes as an external metric for a KPA PodAutoscaler. [Primary source](https://aibrix.readthedocs.io/latest/features/scaling-performance/autoscaling/autoscaling.html)

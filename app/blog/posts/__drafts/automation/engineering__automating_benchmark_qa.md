---
title: "Automating Benchmark QA"
thread: engineering
keywords: [data analysis, dashboard]
author: "Federico Caria"
date: "2025-10-02"
tags: [python, flask, pandas, usability, baymard institute]
summary: "Turned a time consuming manual QA process into a smart automated workflow for e-commerce UX datasets. Built iteratively from Colab scripts to a full Flask application."
image:
---

Baymard Institute evaluates e-commerce UX across hundreds of sites, generating datasets with thousands of datapoints. The QA process was a bottleneck — researchers drowning in Excel files, no version control, peer reviewers catching typos instead of real issues, and no way to see the actual UI while correcting evaluation data. Nobody asked for a tool. I saw the workflow, opened a notebook, and started building.

## Three Iterations, Each One Useful

**Colab scripts** — automated consistency checks and flagging in plain Python. No infrastructure, no dependencies. Colleagues got value on day one, but they needed me to run every job. 
**Streamlit prototype** — wrapped the scripts in an interactive UI so researchers could run checks themselves. Proved the interaction model worked: dashboard, filtering, guideline detail view. But Streamlit's routing and pagination hit limits fast.
**Flask application** — the production version. Proper pagination, role-based permissions, export pipelines, and a modular validation system where new checks plug in without touching the rest.

<div class="post-image">
<img src="/static/assets/images/projects/qa_tool/colab_prototype.webp" alt="Colab notebook — first iteration, automated consistency checks" />
<p class="post-image-caption">Colab notebook — first iteration, automated consistency checks only. Useful to optimize pandas queries.</p>
</div>

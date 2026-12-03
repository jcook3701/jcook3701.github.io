---
layout: single
title: Software engineering portfolio
author_profile: true
---

A portfolio of my personal software and engineering projects, from embedded systems and robotics to developer tooling and infrastructure automation.

## Selected projects

<div class="grid__wrapper">
{% assign projects = site.projects | sort: "order" %}
{% for post in projects %}
  {% include archive-single.html type="grid" %}
{% endfor %}
</div>

## Connect

[GitHub](https://github.com/jcook3701) · [LinkedIn](https://www.linkedin.com/in/jared-cook-b3585a114/) · [Buy me a coffee](https://www.buymeacoffee.com/jcook3701)

---
layout: academic
title: Research
permalink: /research/
description: Research in intelligent sensing, electronic skins, soft and surgical robotics, robot learning and biohybrid systems by Dr Abu Bakar Dawood.
author_profile: false
context_navigation: research
---

# Research

My research focuses on intelligent robotic systems that can sense, interpret and interact with the physical world. I work across soft robotics, tactile and force sensing, electronic skins and medical robotics, with an interest in integrating physical sensing with machine learning and adaptive control.

Select a research topic from the left panel or the cards below. Each topic has its own page, with related research and interactive demonstrations as they are developed. The demonstrations illustrate sensing principles and are not experimentally calibrated unless stated otherwise.

<div class="abd-research-overview">
{% for group in site.data.research_navigation %}
{% unless forloop.first %}
<h2>{{ group.title | escape }}</h2>
<div class="abd-quicklinks">
{% for topic in group.links %}
<a id="{{ topic.anchor | escape }}" href="{{ topic.url | relative_url | escape }}">{% if topic.anchor == 'non-contact-palpation' %}<span id="non-contact-sensing" aria-hidden="true"></span>{% endif %}
<strong>{{ topic.title | escape }}</strong>
<span>{{ topic.summary | escape }}</span>
{% if topic.interactive %}<span class="abd-research-available">Interactive demonstrations available</span>{% endif %}
</a>
{% endfor %}
</div>
{% endunless %}
{% endfor %}
</div>

For a complete bibliography, see my [Publications]({{ '/publications/' | relative_url }}) page. For research enquiries, see [Collaborations]({{ '/collaborations/' | relative_url }}).

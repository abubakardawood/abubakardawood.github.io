---
layout: academic
title: Research
permalink: /research/
excerpt: Research — Dr Abu Bakar Dawood, UWE Bristol and Bristol Robotics Laboratory.
author_profile: false
context_navigation:
- title: Electronic skins
  links:
  - title: Capacitive sensing
    url: '#capacitive-sensing'
  - title: Optical tomography
    url: '#optical-tomography'
  - title: Multimodal sensing
    url: '#multimodal-sensing'
- title: Medical robotics
  links:
  - title: Robotic palpation
    url: '#robotic-palpation'
  - title: Non-contact sensing
    url: '#non-contact-sensing'
  - title: Tissue phantoms
    url: '#tissue-phantoms'
- title: Other directions
  links:
  - title: Soft robotics
    url: '#soft-robotics'
  - title: Robot learning
    url: '#robot-learning'
  - title: Biohybrid systems
    url: '#biohybrid-systems'
---

# Research

My research explores physical intelligence in robotic systems, with a focus on soft sensing, medical robotics and the combination of physical sensing with learning and adaptive control. The interactive models below introduce the principles behind selected research directions; they are educational illustrations, not reproductions of measured results.

<section class="abd-research-section" id="capacitive-sensing">
  <h2>Capacitive sensing</h2>
  <p>Soft capacitive sensors translate changes in electrode geometry into electrical signals. They can provide information about contact and deformation in compliant robotic systems.</p>
  <div class="abd-research-grid">
    <div class="abd-demo" data-demo="capacitive">
      <h3>Interactive parallel-plate model</h3>
      <svg viewBox="0 0 320 185" role="img" aria-label="Two electrodes separated by a compressible dielectric">
        <rect data-dielectric x="45" y="50" width="230" height="85" fill="#fce9ea" stroke="#c8a5a5"/>
        <g stroke="#B80510" stroke-dasharray="4 4" opacity=".6">
          <line data-field x1="80" x2="80" y1="50" y2="135"/><line data-field x1="120" x2="120" y1="50" y2="135"/><line data-field x1="160" x2="160" y1="50" y2="135"/><line data-field x1="200" x2="200" y1="50" y2="135"/><line data-field x1="240" x2="240" y1="50" y2="135"/>
        </g>
        <rect data-top x="45" y="40" width="230" height="10" rx="2" fill="#343b44"/>
        <rect x="45" y="135" width="230" height="10" rx="2" fill="#343b44"/>
        <text x="160" y="23" text-anchor="middle" font-size="12" fill="#B80510">Compression ↓</text>
        <text x="160" y="166" text-anchor="middle" font-size="12" fill="#444">Soft dielectric</text>
      </svg>
      <label for="cap-compression">Compression <output data-value="compression">20%</output></label>
      <input id="cap-compression" name="compression" data-unit="%" type="range" min="0" max="60" value="20">
      <div class="abd-demo-result" data-result aria-live="polite">C / C₀ = 1.25</div>
      <p class="abd-demo-note">C = εA/d. Assumes constant area and permittivity; real soft sensors can change both.</p>
    </div>
    <div class="abd-paper-panel">
      <h3>Associated research</h3>
      {% include academic-paper.html id="sceep" %}
    </div>
  </div>
</section>

<section class="abd-research-section" id="optical-tomography">
  <h2>Optical tomography-inspired sensing</h2>
  <p>Deformation of a transparent soft sensing layer changes transmitted light. Multiple optical channels provide spatial information that can be interpreted using data-driven methods.</p>
  <div class="abd-research-grid">
    <div class="abd-demo" data-demo="optical">
      <h3>Explore multiple optical channels</h3>
      <svg viewBox="0 0 320 180" role="img" aria-label="Illustrative light paths across a deformable sensing layer">
        <rect x="20" y="20" width="280" height="130" rx="18" fill="#e7eff2" stroke="#9aaeb8"/>
        <g stroke="#E30613" stroke-width="3">
          <line data-ray x1="40" y1="25" x2="40" y2="145"/><line data-ray x1="88" y1="25" x2="88" y2="145"/><line data-ray x1="136" y1="25" x2="136" y2="145"/><line data-ray x1="184" y1="25" x2="184" y2="145"/><line data-ray x1="232" y1="25" x2="232" y2="145"/><line data-ray x1="280" y1="25" x2="280" y2="145"/>
        </g>
        <g fill="#B80510"><circle cx="40" cy="25" r="5"/><circle cx="88" cy="25" r="5"/><circle cx="136" cy="25" r="5"/><circle cx="184" cy="25" r="5"/><circle cx="232" cy="25" r="5"/><circle cx="280" cy="25" r="5"/></g>
        <ellipse data-touch cx="160" cy="84" rx="18" ry="23" fill="#7e8f98" opacity=".7"/>
        <text x="160" y="168" font-size="12" text-anchor="middle" fill="#444">Illustrative transmission channels</text>
      </svg>
      <label for="opt-position">Contact position <output data-value="position">50%</output></label>
      <input id="opt-position" type="range" name="position" data-unit="%" min="0" max="100" value="50">
      <label for="opt-pressure">Relative deformation <output data-value="pressure">45%</output></label>
      <input id="opt-pressure" type="range" name="pressure" data-unit="%" min="0" max="100" value="45">
      <div class="abd-demo-result" data-result aria-live="polite">Relative channel signals</div>
      <p class="abd-demo-note">A hypothetical attenuation model illustrates spatial sensitivity; this is not the published optical geometry or an actual tomographic reconstruction.</p>
    </div>
    <div class="abd-paper-panel">
      <h3>Associated research</h3>
      {% include academic-paper.html id="optical-ai" %}
      {% include academic-paper.html id="optical-pressure" %}
    </div>
  </div>
</section>

<section class="abd-research-section" id="multimodal-sensing">
  <h2>Multimodal tactile sensing</h2>
  <p>Contact force, deformation, location and stretch may influence a sensor simultaneously. Combining sensing channels and learning-based interpretation can help distinguish these stimuli.</p>
  <p><a href="{{ '/publications/' | relative_url }}">Explore related research publications.</a></p>
</section>

<section class="abd-research-section" id="robotic-palpation">
  <h2>Robotic palpation and stiffness sensing</h2>
  <p>Robotic palpation aims to estimate mechanical properties from the interaction between a probe and tissue. Interpreting force together with deformation can support stiffness assessment in minimally invasive surgery.</p>
  <div class="abd-research-grid">
    <div class="abd-demo" data-demo="palpation">
      <h3>Illustrative force–compression model</h3>
      <svg viewBox="0 0 320 200" role="img" aria-label="Rigid probe compressing a soft tissue phantom">
        <path data-tissue d="M15 83 Q85 83 130 97 H190 Q235 83 305 83 V180 H15 Z" fill="#e7b4af" stroke="#b97e78"/>
        <rect data-probe x="130" y="10" width="60" height="87" rx="3" fill="#6e7985" stroke="#404953"/>
        <text x="160" y="165" text-anchor="middle" font-size="13" fill="#633c38">Tissue phantom</text>
      </svg>
      <label for="pal-modulus">Elastic modulus <output data-value="modulus">40 kPa</output></label>
      <input id="pal-modulus" type="range" name="modulus" data-unit=" kPa" min="5" max="160" step="5" value="40">
      <label for="pal-indent">Compression displacement <output data-value="indent">2 mm</output></label>
      <input id="pal-indent" type="range" name="indent" data-unit=" mm" min="0" max="4" step="0.1" value="2">
      <div class="abd-demo-result" data-result aria-live="polite">Force = 0.40 N</div>
      <p class="abd-demo-note">F = EAδ/L, assuming uniform uniaxial compression, area 100 mm² and initial height 20 mm. This is not a local indentation model or experimental calibration.</p>
    </div>
    <div class="abd-paper-panel">
      <h3>Associated research</h3>
      {% include academic-paper.html id="abraded-fibre" %}
      {% include academic-paper.html id="fbg" %}
    </div>
  </div>
</section>

<section class="abd-research-section" id="non-contact-sensing">
  <h2>Non-contact stiffness sensing</h2>
  <p>My research investigates approaches for characterising soft tissues without direct mechanical contact, including air-jet-induced deformation and camera-based measurements.</p>
</section>

<section class="abd-research-section" id="tissue-phantoms">
  <h2>Tissue-mimicking phantoms</h2>
  <p>Mechanically characterised soft materials provide repeatable experimental environments for validating sensing methods and robotic interactions. My work explores stiffness-guided material design and hyperelastic characterisation.</p>
</section>

<section class="abd-research-section" id="soft-robotics">
  <h2>Soft robotics and variable stiffness</h2>
  <p>I am interested in how compliant structures, sensing and adjustable mechanical properties can support safer and more adaptable physical interactions.</p>
</section>

<section class="abd-research-section" id="robot-learning">
  <h2>Robot learning and adaptive control</h2>
  <p>My interests include learning-based interpretation of sensor signals, adaptive control and data-driven methods for physical robotic interaction.</p>
</section>

<section class="abd-research-section" id="biohybrid-systems">
  <h2>Intelligent biohybrid systems</h2>
  <p class="abd-meta">Emerging research direction</p>
  <p>I am exploring how multimodal sensing, learning and closed-loop control can be applied to biological systems and future biohybrid robotic platforms.</p>
</section>

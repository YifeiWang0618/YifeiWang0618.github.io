---
layout: about
title: About
permalink: /
subtitle: Computer Science and Technology
nav_order: 1

profile:
  align: right
  image: sophie/profile.jpg
  image_circular: true
  social_icons: true

selected_papers: false
social: false

announcements:
  enabled: false

latest_posts:
  enabled: false
---

<div class="home-about">
  <p class="home-greeting">Hi, I’m Yifei Wang (王艺霏). You can also call me Sophie.</p>

  <p>
    I’m an undergraduate in the Xu Teli Honors Program at
    <a class="affiliation-link" href="https://www.bit.edu.cn/">
      <img
        class="affiliation-icon affiliation-icon--seal"
        src="{{ '/assets/img/sophie/bit-seal.svg' | relative_url }}"
        alt=""
        aria-hidden="true"
      >Beijing Institute of Technology</a
    >. I study <strong>LLM &amp; agent safety</strong> and <strong>agent memory</strong>, with a focus on how agents can stay reliable over long interactions.
  </p>

  <details class="beliefs">
  <summary class="beliefs-summary">
    <span class="beliefs-heading">
      <span class="beliefs-title">A few things I’ve come to believe</span>
      <span class="beliefs-note">— a growing list</span>
    </span>
    <span class="beliefs-chevron" aria-hidden="true"></span>
  </summary>

  <ul class="beliefs-content">
    <li>Knowledge compounds. Taste compounds. So does the ability to get things done.</li>
    <li>Writing is part of thinking.</li>
    <li>Curiosity and genuine interest are still the best teachers I know.</li>
    <li>Understanding why something fails is often more useful than making it work once.</li>
</ul>

</details>

  <p>
    I’m always happy to discuss research ideas and opportunities to collaborate.
  </p>

  <p class="intro-links">
    <a href="mailto:3441606266@qq.com"><i class="fa-regular fa-envelope" aria-hidden="true"></i> Connect with me!</a>
    <a href="{{ '/assets/pdf/wang-yifei-cv-en.pdf' | relative_url }}">English CV</a>
    <a href="{{ '/assets/pdf/wang-yifei-cv.pdf' | relative_url }}">中文简历</a>
  </p>

  <h2 id="research">Research & Experience</h2>

  <div class="home-timeline">
    <div class="timeline-entry">
      <div class="timeline-aside">
        <time>July 2026 — Oct 2026</time>
        <a href="{{ '/projects/taps/assets/cover.png' | relative_url }}" aria-label="View the full TAPS comparison diagram">
          <img src="{{ '/projects/taps/assets/cover.png' | relative_url }}" alt="Abstention training, selective answering, and TAPS compared">
        </a>
      </div>
      <div>
        <h3>TAPS | Strong yet Controllable LLM Abstention</h3>
        <p class="paper-authors">Junwei Zhang, <strong>Yifei Wang</strong>, Wanli Yang, Hexiang Tan, Rui Tang, Xin Chen, Jingang Wang, Du Su, Fei Sun</p>
        <p>TAPS trains a model to answer accurately, then uses a confidence threshold to decide when to abstain.</p>
        <p class="timeline-meta">
          ICLR 2027 under review |
          <a href="https://arxiv.org/abs/2610.16318">arXiv</a> |
          <a href="{{ '/projects/taps/' | relative_url }}">Project</a>
        </p>
      </div>
    </div>

    <div class="timeline-entry">
      <time>Apr 2026 — Jun 2026</time>
      <div>
        <h3>
          Product Solutions Intern |
          <a class="affiliation-link affiliation-link--bytedance" href="https://docs.volcengine.com/docs/82379/?lang=zh">
            <svg class="affiliation-icon affiliation-icon--bytedance" viewBox="0 0 24 24" aria-hidden="true">
              <path d="M14.944 18.587l-1.704-.445V10.01l1.824-.462c1-.254 1.84-.461 1.88-.453.032 0 .056 2.235.056 4.972v4.973l-.176-.008c-.104 0-.952-.207-1.88-.446z" fill="#00c8d2"/>
              <path d="M7 16.542c0-2.736.024-4.98.064-4.98.032-.008.872.2 1.88.454l1.816.461-.016 4.05-.024 4.049-1.632.422c-.896.23-1.736.445-1.856.469L7 21.523v-4.98z" fill="#3c8cff"/>
              <path d="M19.24 12.477c0-9.03.008-9.515.144-9.475.072.024.784.207 1.576.406.792.207 1.576.405 1.744.445l.296.08-.016 8.56-.024 8.568-1.624.414c-.888.23-1.728.437-1.856.47l-.24.055v-9.523z" fill="#78e6dc"/>
              <path d="M1 12.509c0-4.678.024-8.505.064-8.505.032 0 .872.207 1.872.454l1.824.461v7.582c0 4.16-.016 7.574-.032 7.574-.024 0-.872.215-1.88.47L1 21.013v-8.505z" fill="#325ab4"/>
            </svg>
            ByteDance Volcano Ark
          </a>
        </h3>
        <p class="timeline-meta">AI Products & MaaS Solutions | Beijing</p>
        <p>Connected foundation-model capabilities with enterprise scenarios and practical product delivery paths.</p>
      </div>
    </div>

    <div class="timeline-entry">
      <div class="timeline-aside">
        <time>Dec 2025 — May 2026</time>
        <a href="{{ '/assets/img/sophie/threader-method.png' | relative_url }}" aria-label="View the full Threader architecture diagram">
          <img src="{{ '/assets/img/sophie/threader-method.png' | relative_url }}" alt="Threader segments conversations by topic and retrieves relevant turns" loading="lazy">
        </a>
      </div>
      <div>
        <h3>Threader | Long-term Memory for Conversational Agents</h3>
        <p class="paper-authors">Donghua Cai, Yongheng Deng, <strong>Yifei Wang</strong>, Zijun Shen, Ju Ren</p>
        <p>Threader preserves the original conversation and retrieves relevant turns by topic instead of rewriting them into summaries.</p>
        <p class="timeline-meta">
          ICLR 2027 under review |
          <a href="https://arxiv.org/abs/2609.33226">arXiv</a>
        </p>
      </div>
    </div>

    <div class="timeline-entry">
      <time>Sep 2025 — May 2026</time>
      <div>
        <h3>SAIL | Brain–Model Semantic Alignment</h3>
        <p>Studied interpretable multimodal representations by aligning sparse model features with fMRI signals from the human visual cortex.</p>
        <p class="timeline-meta">ICLR 2027 under review</p>
      </div>
    </div>

  </div>

  <h2>Selected Highlights</h2>

  <ul class="plain-highlights">
    <li><strong>Best Software &amp; Gold Medal</strong> at the <a href="https://2025.igem.wiki/bit-china/">2025 iGEM Competition</a>.</li>
    <li><strong>Beijing First Prize</strong> in the China Undergraduate Mathematical Contest in Modeling.</li>
  </ul>

  <h2 id="latest-posts">Latest Posts</h2>

{% assign sophie_posts = site.posts | where: "sophie_post", true %}

{% if sophie_posts.size > 0 %}

  <div class="latest-placeholder" aria-label="Latest blog posts">
    {% for post in sophie_posts limit: 3 %}
    <div>
      <time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%b %Y" }}</time>
      <a class="latest-post-link" href="{{ post.url | relative_url }}">
        {% if post.illustration %}
          <img class="latest-post-icon" src="{{ post.illustration | relative_url }}" alt="" aria-hidden="true">
        {% endif %}
        <span>{{ post.title }}</span>
      </a>
      <small>Read post</small>
    </div>
    {% endfor %}
  </div>
  {% else %}
  <div class="latest-placeholder" aria-label="Latest posts coming soon">
    <div>
      <time>Jul 2026</time>
      <span>Designing Memory for Long-Horizon AI Agents</span>
      <small>Coming soon</small>
    </div>
    <div>
      <time>Jun 2026</time>
      <span>From Video Streams to Structured, Actionable Instructions</span>
      <small>Coming soon</small>
    </div>
    <div>
      <time>May 2026</time>
      <span>Sparse Features as a Bridge Between Models and Brains</span>
      <small>Coming soon</small>
    </div>
  </div>
  {% endif %}
</div>

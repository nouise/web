<template>
  <section class="featured-section">
    <div class="container">
      <header class="section-header reveal">
        <span class="section-num">02</span>
        <h2 class="section-title">精选论文</h2>
        <p class="section-desc">近期发表的学术论文与研究成果</p>
      </header>

      <div class="papers-list">
        <article
          v-for="(paper, index) in papers"
          :key="paper.id"
          class="paper-card reveal"
          :class="`reveal-delay-${(index % 3) + 1}`"
        >
          <div class="paper-visual">
            <img :src="paper.thumbnail" :alt="paper.title" loading="lazy" />
            <div class="paper-overlay">
              <router-link :to="`/papers`" class="view-btn">
                <span>查看详情</span>
              </router-link>
            </div>
          </div>
          <div class="paper-info">
            <div class="paper-meta">
              <span class="tag tag-accent">{{ paper.venue }}</span>
              <span class="paper-year">{{ paper.year }}</span>
            </div>
            <h3 class="paper-title">{{ paper.title }}</h3>
            <p class="paper-authors">{{ paper.authors.join(', ') }}</p>
            <p class="paper-abstract">{{ truncateAbstract(paper.abstract) }}</p>
            <div class="paper-tags">
              <span v-for="tag in paper.tags.slice(0, 3)" :key="tag" class="tag">
                {{ tag }}
              </span>
            </div>
          </div>
        </article>
      </div>

      <div class="section-footer reveal">
        <router-link to="/papers" class="btn btn-secondary">
          查看全部论文
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M5 12h14M12 5l7 7-7 7"/>
          </svg>
        </router-link>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { papersAPI } from '../api'

const papers = ref([])

const truncateAbstract = (text, maxLength = 150) => {
  if (!text || text.length <= maxLength) return text
  return text.slice(0, maxLength).trim() + '...'
}

onMounted(async () => {
  try {
    const data = await papersAPI.getAll()
    papers.value = data.slice(0, 3)

    // Setup intersection observer for reveals
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible')
        }
      })
    }, { threshold: 0.1 })

    document.querySelectorAll('.reveal').forEach(el => observer.observe(el))
  } catch (error) {
    console.error('Failed to load papers:', error)
  }
})
</script>

<style scoped>
.featured-section {
  padding: var(--space-5xl) 0;
  background: var(--paper-warm);
}

.section-header {
  text-align: center;
  margin-bottom: var(--space-3xl);
}

.section-num {
  display: block;
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--cinnabar);
  letter-spacing: 0.1em;
  margin-bottom: var(--space-sm);
}

.section-title {
  margin-bottom: var(--space-md);
}

.section-desc {
  color: var(--ink-500);
  font-size: 1.125rem;
  max-width: 500px;
  margin: 0 auto;
}

/* Papers List */
.papers-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: var(--space-xl);
  margin-bottom: var(--space-3xl);
}

.paper-card {
  background: white;
  border-radius: 4px;
  overflow: hidden;
  border: 1px solid var(--ink-200);
  transition: all var(--transition-base);
}

.paper-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
}

/* Paper Visual */
.paper-visual {
  position: relative;
  aspect-ratio: 16 / 10;
  overflow: hidden;
  background: var(--ink-100);
}

.paper-visual img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform var(--transition-slow);
}

.paper-card:hover .paper-visual img {
  transform: scale(1.05);
}

.paper-overlay {
  position: absolute;
  inset: 0;
  background: rgba(26, 26, 26, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity var(--transition-base);
}

.paper-card:hover .paper-overlay {
  opacity: 1;
}

.view-btn {
  padding: var(--space-md) var(--space-xl);
  background: white;
  color: var(--ink-900);
  font-size: 0.875rem;
  font-weight: 500;
  text-decoration: none;
  border-radius: 2px;
  transform: translateY(20px);
  transition: all var(--transition-base);
}

.paper-card:hover .view-btn {
  transform: translateY(0);
}

.view-btn:hover {
  background: var(--cinnabar);
  color: white;
}

/* Paper Info */
.paper-info {
  padding: var(--space-xl);
}

.paper-meta {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  margin-bottom: var(--space-md);
}

.paper-year {
  font-size: 0.875rem;
  color: var(--ink-400);
}

.paper-title {
  font-size: 1.25rem;
  line-height: 1.4;
  margin-bottom: var(--space-sm);
  color: var(--ink-900);
}

.paper-authors {
  font-size: 0.875rem;
  color: var(--ink-500);
  margin-bottom: var(--space-md);
}

.paper-abstract {
  font-size: 0.9375rem;
  color: var(--ink-600);
  line-height: 1.7;
  margin-bottom: var(--space-md);
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.paper-tags {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-xs);
}

/* Section Footer */
.section-footer {
  text-align: center;
}

/* Responsive */
@media (max-width: 768px) {
  .papers-list {
    grid-template-columns: 1fr;
  }
}
</style>

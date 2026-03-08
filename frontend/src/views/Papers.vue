<template>
  <div class="papers-page">
    <!-- Page Header -->
    <section class="page-header">
      <div class="container">
        <div class="header-content reveal">
          <span class="page-label">Research</span>
          <h1 class="page-title">研究论文</h1>
          <p class="page-description">
            探索我在机器学习、深度学习领域的研究成果
          </p>
          <div class="section-divider"></div>
        </div>
      </div>
    </section>

    <!-- Papers List -->
    <section class="papers-content">
      <div class="container">
        <div v-if="papers.length === 0" class="empty-state">
          <el-empty description="暂无论文数据" />
        </div>
        <div v-else class="papers-list">
          <article
            v-for="(paper, index) in papers"
            :key="paper.id"
            class="paper-card reveal"
            :class="`reveal-delay-${(index % 3) + 1}`"
          >
            <div class="paper-visual">
              <img :src="paper.thumbnail" :alt="paper.title" />
              <div class="paper-year">{{ paper.year }}</div>
            </div>
            <div class="paper-info">
              <div class="paper-tags" v-if="paper.tags?.length">
                <span v-for="tag in paper.tags.slice(0, 3)" :key="tag" class="tag tag-accent">
                  {{ tag }}
                </span>
              </div>
              <h2 class="paper-title">{{ paper.title }}</h2>
              <p class="paper-authors" v-if="paper.authors?.length">{{ paper.authors.join(', ') }}</p>
              <p class="paper-venue">
                <el-icon><Reading /></el-icon>
                {{ paper.venue }}
              </p>
              <p class="paper-abstract">{{ paper.abstract }}</p>
              <div class="paper-links">
                <a v-if="paper.paper_url" :href="paper.paper_url" target="_blank" class="paper-link">
                  <el-icon><Document /></el-icon> 论文
                </a>
                <a v-if="paper.code_url" :href="paper.code_url" target="_blank" class="paper-link">
                  <el-icon><Link /></el-icon> 代码
                </a>
                <a v-if="paper.arxiv_url" :href="paper.arxiv_url" target="_blank" class="paper-link">
                  <el-icon><Collection /></el-icon> arXiv
                </a>
                <a v-if="paper.project_url" :href="paper.project_url" target="_blank" class="paper-link">
                  <el-icon><Link /></el-icon> 项目页
                </a>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { Reading, Document, Link, Collection } from '@element-plus/icons-vue'
import { papersAPI } from '../api'

const papers = ref([])

onMounted(async () => {
  try {
    const data = await papersAPI.getAll()
    papers.value = Array.isArray(data) ? data : (data.data || [])

    // Setup intersection observer for reveal animations
    nextTick(() => {
      const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible')
          }
        })
      }, { threshold: 0.1 })

      document.querySelectorAll('.reveal').forEach(el => observer.observe(el))
    })
  } catch (error) {
    console.error('Failed to load papers:', error)
  }
})
</script>

<style scoped>
.papers-page {
  min-height: 100vh;
}

.page-header {
  padding: var(--space-5xl) 0 var(--space-3xl);
  background: linear-gradient(180deg, var(--ink-50) 0%, var(--paper) 100%);
  text-align: center;
}

.header-content {
  max-width: 600px;
  margin: 0 auto;
}

.page-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: var(--cinnabar);
  margin-bottom: var(--space-sm);
}

.page-title {
  font-family: var(--font-display);
  font-size: clamp(2rem, 4vw, 3rem);
  color: var(--ink-900);
  margin-bottom: var(--space-md);
}

.page-description {
  font-size: 1.125rem;
  color: var(--ink-600);
  margin-bottom: var(--space-lg);
}

.papers-content {
  padding: var(--space-3xl) 0 var(--space-5xl);
}

.papers-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-2xl);
}

.paper-card {
  display: grid;
  grid-template-columns: 320px 1fr;
  gap: var(--space-xl);
  background: white;
  border-radius: 4px;
  border: 1px solid var(--ink-200);
  overflow: hidden;
  transition: all var(--transition-base);
}

.paper-card:hover {
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.08);
  border-color: var(--ink-300);
}

.paper-visual {
  position: relative;
  background: var(--ink-100);
  width: 320px;
  min-height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.paper-visual img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  max-height: 280px;
}

.paper-year {
  position: absolute;
  top: var(--space-md);
  left: var(--space-md);
  background: var(--ink-900);
  color: white;
  font-size: 0.75rem;
  font-weight: 600;
  padding: var(--space-xs) var(--space-sm);
  border-radius: 2px;
}

.paper-info {
  padding: var(--space-xl);
  display: flex;
  flex-direction: column;
}

.paper-tags {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-xs);
  margin-bottom: var(--space-md);
}

.paper-title {
  font-family: var(--font-display);
  font-size: 1.375rem;
  color: var(--ink-900);
  margin-bottom: var(--space-sm);
  line-height: 1.4;
}

.paper-authors {
  font-size: 0.9375rem;
  color: var(--ink-600);
  margin-bottom: var(--space-sm);
}

.paper-venue {
  display: inline-flex;
  align-items: center;
  gap: var(--space-xs);
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--cinnabar);
  margin-bottom: var(--space-md);
}

.paper-abstract {
  font-size: 0.9375rem;
  color: var(--ink-600);
  line-height: 1.7;
  margin-bottom: var(--space-lg);
  flex: 1;
}

.paper-links {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-sm);
}

.paper-link {
  display: inline-flex;
  align-items: center;
  gap: var(--space-xs);
  padding: var(--space-sm) var(--space-md);
  font-size: 0.875rem;
  color: var(--ink-700);
  background: var(--ink-100);
  border-radius: 2px;
  transition: all var(--transition-fast);
}

.paper-link:hover {
  background: var(--ink-900);
  color: white;
}

@media (max-width: 768px) {
  .paper-card {
    grid-template-columns: 1fr;
  }

  .paper-visual {
    height: 200px;
  }
}
</style>

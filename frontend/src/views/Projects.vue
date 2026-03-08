<template>
  <div class="projects-page">
    <!-- Page Header -->
    <section class="page-header">
      <div class="container">
        <div class="header-content reveal">
          <span class="page-label">Portfolio</span>
          <h1 class="page-title">项目展示</h1>
          <p class="page-description">
            开源工具、研究原型与工程实践
          </p>
          <div class="section-divider"></div>
        </div>
      </div>
    </section>

    <!-- Projects Grid -->
    <section class="projects-content">
      <div class="container">
        <div v-if="projects.length === 0" class="empty-state">
          <el-empty description="暂无项目数据" />
        </div>
        <div v-else class="projects-grid">
          <article
            v-for="(project, index) in projects"
            :key="project.id"
            class="project-card reveal"
            :class="`reveal-delay-${(index % 3) + 1}`"
          >
            <div class="project-image">
              <img :src="project.thumbnail" :alt="project.title" />
              <div class="project-status" :class="project.status">
                {{ statusLabels[project.status] || project.status }}
              </div>
            </div>
            <div class="project-body">
              <h2 class="project-title">{{ project.title }}</h2>
              <p class="project-description">{{ project.description }}</p>

              <div class="project-features" v-if="project.features?.length">
                <h4>核心特性</h4>
                <ul>
                  <li v-for="feature in project.features.slice(0, 3)" :key="feature">
                    {{ feature }}
                  </li>
                </ul>
              </div>

              <div class="project-tech" v-if="project.tech_stack?.length">
                <span v-for="tech in project.tech_stack" :key="tech" class="tech-badge">
                  {{ tech }}
                </span>
              </div>

              <div class="project-actions">
                <a
                  v-if="project.demo_url"
                  :href="project.demo_url"
                  target="_blank"
                  class="btn btn-primary"
                >
                  <el-icon><View /></el-icon>
                  查看演示
                </a>
                <a
                  v-if="project.github_url"
                  :href="project.github_url"
                  target="_blank"
                  class="btn btn-secondary"
                >
                  <el-icon><Link /></el-icon>
                  GitHub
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
import { View, Link } from '@element-plus/icons-vue'
import { projectsAPI } from '../api'

const projects = ref([])

const statusLabels = {
  active: '进行中',
  completed: '已完成',
  archived: '已归档',
}

onMounted(async () => {
  try {
    const data = await projectsAPI.getAll()
    projects.value = Array.isArray(data) ? data : (data.data || [])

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
    console.error('Failed to load projects:', error)
  }
})
</script>

<style scoped>
.projects-page {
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

.projects-content {
  padding: var(--space-3xl) 0 var(--space-5xl);
}

.projects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(380px, 1fr));
  gap: var(--space-xl);
}

.project-card {
  background: white;
  border-radius: 4px;
  border: 1px solid var(--ink-200);
  overflow: hidden;
  transition: all var(--transition-base);
  display: flex;
  flex-direction: column;
}

.project-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  border-color: var(--ink-300);
}

.project-image {
  position: relative;
  aspect-ratio: 16 / 10;
  overflow: hidden;
}

.project-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform var(--transition-slow);
}

.project-card:hover .project-image img {
  transform: scale(1.05);
}

.project-status {
  position: absolute;
  top: var(--space-md);
  right: var(--space-md);
  font-size: 0.75rem;
  font-weight: 600;
  padding: var(--space-xs) var(--space-sm);
  border-radius: 2px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.project-status.completed {
  background: #10b981;
  color: white;
}

.project-status.ongoing {
  background: var(--cinnabar);
  color: white;
}

.project-status.archived {
  background: var(--ink-600);
  color: white;
}

.project-body {
  padding: var(--space-xl);
  flex: 1;
  display: flex;
  flex-direction: column;
}

.project-title {
  font-family: var(--font-display);
  font-size: 1.375rem;
  color: var(--ink-900);
  margin-bottom: var(--space-sm);
}

.project-description {
  font-size: 0.9375rem;
  color: var(--ink-600);
  line-height: 1.6;
  margin-bottom: var(--space-lg);
}

.project-features {
  margin-bottom: var(--space-lg);
}

.project-features h4 {
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ink-500);
  margin-bottom: var(--space-sm);
}

.project-features ul {
  list-style: none;
}

.project-features li {
  font-size: 0.875rem;
  color: var(--ink-600);
  padding-left: var(--space-md);
  position: relative;
  margin-bottom: var(--space-xs);
}

.project-features li::before {
  content: '—';
  position: absolute;
  left: 0;
  color: var(--cinnabar);
}

.project-tech {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-xs);
  margin-bottom: var(--space-lg);
  margin-top: auto;
}

.tech-badge {
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--ink-600);
  background: var(--ink-100);
  padding: var(--space-xs) var(--space-sm);
  border-radius: 2px;
}

.project-actions {
  display: flex;
  gap: var(--space-sm);
}

@media (max-width: 640px) {
  .projects-grid {
    grid-template-columns: 1fr;
  }
}
</style>

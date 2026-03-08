<template>
  <section class="featured-projects">
    <div class="container">
      <div class="section-header reveal">
        <span class="section-label">精选项目</span>
        <h2 class="section-title">Selected Projects</h2>
        <div class="section-divider"></div>
      </div>

      <div class="projects-grid">
        <div
          v-for="(project, index) in projects"
          :key="project.id"
          class="project-card reveal"
          :class="`reveal-delay-${index + 1}`"
        >
          <div class="project-image">
            <img :src="project.thumbnail" :alt="project.title" />
            <div class="project-overlay">
              <div class="project-actions">
                <a v-if="project.demo_url" :href="project.demo_url" target="_blank" class="project-link">
                  <el-icon><View /></el-icon>
                  查看演示
                </a>
                <a v-if="project.github_url" :href="project.github_url" target="_blank" class="project-link">
                  <el-icon><Link /></el-icon>
                  源代码
                </a>
              </div>
            </div>
          </div>
          <div class="project-content">
            <h3 class="project-title">{{ project.title }}</h3>
            <p class="project-description">{{ project.description }}</p>
            <div class="project-tech">
              <span v-for="tech in project.tech_stack" :key="tech" class="tech-tag">
                {{ tech }}
              </span>
            </div>
          </div>
        </div>
      </div>

      <div class="section-footer reveal">
        <router-link to="/projects" class="btn btn-secondary">
          查看全部项目
          <el-icon><ArrowRight /></el-icon>
        </router-link>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { View, Link, ArrowRight } from '@element-plus/icons-vue'
import { projectsAPI } from '../api'

const projects = ref([])

onMounted(async () => {
  try {
    const data = await projectsAPI.getAll()
    projects.value = data.slice(0, 3)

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
.featured-projects {
  padding: var(--space-5xl) 0;
  background-color: var(--paper-warm);
}

.section-header {
  text-align: center;
  margin-bottom: var(--space-4xl);
}

.section-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--cinnabar);
  margin-bottom: var(--space-sm);
}

.section-title {
  font-family: var(--font-display);
  font-size: clamp(1.75rem, 3vw, 2.5rem);
  color: var(--ink-900);
  margin-bottom: var(--space-md);
}

.section-divider {
  width: 60px;
  height: 2px;
  background: linear-gradient(90deg, var(--cinnabar), transparent);
  margin: 0 auto;
}

.projects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
  gap: var(--space-xl);
  margin-bottom: var(--space-3xl);
}

.project-card {
  background: white;
  border-radius: 4px;
  overflow: hidden;
  border: 1px solid var(--ink-200);
  transition: all var(--transition-base);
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

.project-overlay {
  position: absolute;
  inset: 0;
  background: rgba(26, 26, 26, 0.85);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity var(--transition-base);
}

.project-card:hover .project-overlay {
  opacity: 1;
}

.project-actions {
  display: flex;
  gap: var(--space-md);
}

.project-link {
  display: inline-flex;
  align-items: center;
  gap: var(--space-xs);
  padding: var(--space-sm) var(--space-md);
  font-size: 0.875rem;
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 2px;
  transition: all var(--transition-fast);
}

.project-link:hover {
  background: white;
  color: var(--ink-900);
  border-color: white;
}

.project-content {
  padding: var(--space-xl);
}

.project-title {
  font-family: var(--font-display);
  font-size: 1.25rem;
  color: var(--ink-900);
  margin-bottom: var(--space-sm);
}

.project-description {
  font-size: 0.9375rem;
  color: var(--ink-600);
  line-height: 1.6;
  margin-bottom: var(--space-md);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.project-tech {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-xs);
}

.tech-tag {
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--ink-500);
  background: var(--ink-100);
  padding: var(--space-xs) var(--space-sm);
  border-radius: 2px;
}

.section-footer {
  text-align: center;
}
</style>

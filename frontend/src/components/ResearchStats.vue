<template>
  <section class="research-stats">
    <div class="container">
      <div class="stats-grid">
        <div v-for="(stat, index) in stats" :key="index" class="stat-item reveal" :class="`reveal-delay-${index + 1}`">
          <div class="stat-number">{{ stat.value }}</div>
          <div class="stat-label">{{ stat.label }}</div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { papersAPI, projectsAPI, blogsAPI, messagesAPI } from '../api'

const stats = ref([
  { value: '-', label: '发表论文' },
  { value: '-', label: '研究项目' },
  { value: '-', label: '技术博客' },
  { value: '-', label: '留言互动' },
])

onMounted(async () => {
  try {
    // 并行加载所有统计数据
    const [papers, projects, blogs, messages] = await Promise.all([
      papersAPI.getAll().catch(() => []),
      projectsAPI.getAll().catch(() => []),
      blogsAPI.getAll().catch(() => []),
      messagesAPI.getPublic().catch(() => ({ items: [] }))
    ])

    stats.value = [
      { value: papers.length.toString(), label: '发表论文' },
      { value: projects.length.toString(), label: '研究项目' },
      { value: blogs.length.toString(), label: '技术博客' },
      { value: (messages.items?.length || messages.length || 0).toString(), label: '留言互动' },
    ]
  } catch (error) {
    console.error('Failed to load stats:', error)
  }
})
</script>

<style scoped>
.research-stats {
  padding: var(--space-4xl) 0;
  background-color: var(--ink-900);
  color: white;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-xl);
  text-align: center;
}

.stat-item {
  position: relative;
}

.stat-item:not(:last-child)::after {
  content: '';
  position: absolute;
  right: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 1px;
  height: 40px;
  background: rgba(255, 255, 255, 0.1);
}

.stat-number {
  font-family: var(--font-display);
  font-size: clamp(2.5rem, 5vw, 3.5rem);
  font-weight: 600;
  color: var(--cinnabar);
  margin-bottom: var(--space-sm);
}

.stat-label {
  font-size: 0.9375rem;
  color: var(--ink-400);
  letter-spacing: 0.05em;
}

@media (max-width: 768px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: var(--space-2xl) var(--space-lg);
  }

  .stat-item:not(:last-child)::after {
    display: none;
  }

  .stat-item:nth-child(odd)::after {
    display: block;
  }
}
</style>

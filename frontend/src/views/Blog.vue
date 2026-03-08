<template>
  <div class="blog-page">
    <!-- Page Header -->
    <section class="page-header">
      <div class="container">
        <div class="header-content reveal">
          <span class="page-label">Writings</span>
          <h1 class="page-title">技术博客</h1>
          <p class="page-description">
            分享机器学习研究、工程实践与技术思考
          </p>
          <div class="section-divider"></div>
        </div>
      </div>
    </section>

    <!-- Blog List -->
    <section class="blog-content">
      <div class="container">
        <div v-if="blogs.length === 0" class="empty-state">
          <el-empty description="暂无博客文章" />
        </div>
        <div v-else class="blog-list">
          <article
            v-for="(blog, index) in blogs"
            :key="blog.id"
            class="blog-card reveal"
            :class="`reveal-delay-${(index % 3) + 1}`"
            @click="viewBlog(blog.id)"
          >
            <div class="blog-meta">
              <span class="blog-date">{{ formatDate(blog.created_at) }}</span>
              <span v-if="blog.category" class="blog-category">{{ blog.category }}</span>
              <span class="blog-views">
                <el-icon><View /></el-icon>
                {{ blog.views || 0 }}
              </span>
            </div>
            <h2 class="blog-title">{{ blog.title }}</h2>
            <p class="blog-summary">{{ blog.excerpt || blog.content?.slice(0, 200) + '...' }}</p>
            <div class="blog-tags">
              <span v-for="tag in blog.tags || []" :key="tag" class="tag">{{ tag }}</span>
            </div>
            <div class="blog-footer">
              <span class="read-time">{{ blog.read_time || 5 }} 分钟阅读</span>
              <span class="read-more">
                阅读全文
                <el-icon><ArrowRight /></el-icon>
              </span>
            </div>
          </article>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { View, ArrowRight } from '@element-plus/icons-vue'
import { blogsAPI } from '../api'

const router = useRouter()
const blogs = ref([])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

const viewBlog = (id) => {
  router.push(`/blog/${id}`)
}

onMounted(async () => {
  try {
    const data = await blogsAPI.getAll()
    blogs.value = Array.isArray(data) ? data.filter((b) => b.status === 'published') : []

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
    console.error('Failed to load blogs:', error)
  }
})
</script>

<style scoped>
.blog-page {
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

.blog-content {
  padding: var(--space-3xl) 0 var(--space-5xl);
}

.blog-list {
  max-width: 800px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.blog-card {
  background: white;
  border-radius: 4px;
  border: 1px solid var(--ink-200);
  padding: var(--space-xl);
  cursor: pointer;
  transition: all var(--transition-base);
}

.blog-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.08);
  border-color: var(--ink-300);
}

.blog-meta {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  margin-bottom: var(--space-md);
  font-size: 0.875rem;
}

.blog-date {
  color: var(--ink-500);
}

.blog-category {
  font-weight: 500;
  color: var(--cinnabar);
  background: rgba(196, 92, 72, 0.1);
  padding: var(--space-xs) var(--space-sm);
  border-radius: 2px;
}

.blog-views {
  display: inline-flex;
  align-items: center;
  gap: var(--space-xs);
  color: var(--ink-400);
  margin-left: auto;
}

.blog-title {
  font-family: var(--font-display);
  font-size: 1.5rem;
  color: var(--ink-900);
  margin-bottom: var(--space-sm);
  line-height: 1.4;
  transition: color var(--transition-fast);
}

.blog-card:hover .blog-title {
  color: var(--cinnabar);
}

.blog-summary {
  font-size: 0.9375rem;
  color: var(--ink-600);
  line-height: 1.7;
  margin-bottom: var(--space-md);
}

.blog-tags {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-xs);
  margin-bottom: var(--space-md);
}

.blog-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: var(--space-md);
  border-top: 1px solid var(--ink-100);
}

.read-time {
  font-size: 0.875rem;
  color: var(--ink-400);
}

.read-more {
  display: inline-flex;
  align-items: center;
  gap: var(--space-xs);
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--cinnabar);
  transition: gap var(--transition-fast);
}

.blog-card:hover .read-more {
  gap: var(--space-sm);
}
</style>

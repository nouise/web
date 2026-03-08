<template>
  <div class="home">
    <ZenHero />
    <ResearchStats />
    <FeaturedPapers />
    <FeaturedProjects />

    <!-- Latest Blog Posts Section -->
    <section class="latest-blogs">
      <div class="container">
        <div class="section-header reveal">
          <span class="section-label">最新文章</span>
          <h2 class="section-title">From the Blog</h2>
          <div class="section-divider"></div>
        </div>

        <div v-if="latestBlogs.length === 0" class="empty-blogs">
          <p>暂无博客文章</p>
        </div>
        <div v-else class="blogs-list">
          <article
            v-for="(blog, index) in latestBlogs"
            :key="blog.id"
            class="blog-item reveal"
            :class="`reveal-delay-${index + 1}`"
          >
            <div class="blog-meta">
              <span class="blog-date">{{ formatDate(blog.created_at) }}</span>
              <span v-if="blog.category" class="blog-category">{{ blog.category }}</span>
            </div>
            <h3 class="blog-title">
              <router-link :to="`/blog/${blog.id}`">{{ blog.title }}</router-link>
            </h3>
            <p class="blog-excerpt">{{ blog.excerpt || blog.content?.slice(0, 150) + '...' }}</p>
            <div class="blog-footer">
              <span class="read-time">{{ blog.read_time || 5 }} 分钟阅读</span>
              <router-link :to="`/blog/${blog.id}`" class="read-more">
                阅读全文
                <el-icon><ArrowRight /></el-icon>
              </router-link>
            </div>
          </article>
        </div>

        <div class="section-footer reveal">
          <router-link to="/blog" class="btn btn-secondary">
            查看全部文章
            <el-icon><ArrowRight /></el-icon>
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ArrowRight } from '@element-plus/icons-vue'
import ZenHero from '../components/ZenHero.vue'
import ResearchStats from '../components/ResearchStats.vue'
import FeaturedPapers from '../components/FeaturedPapers.vue'
import FeaturedProjects from '../components/FeaturedProjects.vue'
import { blogsAPI } from '../api'

const latestBlogs = ref([])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

onMounted(async () => {
  try {
    const data = await blogsAPI.getAll()
    console.log('Blogs data:', data)
    latestBlogs.value = data.filter(b => b.status === 'published').slice(0, 3)
    console.log('Latest blogs:', latestBlogs.value)
  } catch (error) {
    console.error('Failed to load blogs:', error)
  }
})
</script>

<style scoped>
.latest-blogs {
  padding: var(--space-5xl) 0;
  background-color: var(--paper);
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

.blogs-list {
  max-width: 800px;
  margin: 0 auto var(--space-3xl);
}

.blog-item {
  padding: var(--space-xl) 0;
  border-bottom: 1px solid var(--ink-200);
}

.blog-item:first-child {
  padding-top: 0;
}

.blog-meta {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  margin-bottom: var(--space-sm);
}

.blog-date {
  font-size: 0.875rem;
  color: var(--ink-500);
}

.blog-category {
  font-size: 0.75rem;
  font-weight: 500;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--cinnabar);
  background: rgba(196, 92, 72, 0.1);
  padding: var(--space-xs) var(--space-sm);
  border-radius: 2px;
}

.blog-title {
  font-family: var(--font-display);
  font-size: 1.5rem;
  margin-bottom: var(--space-sm);
}

.blog-title a {
  color: var(--ink-900);
  transition: color var(--transition-fast);
}

.blog-title a:hover {
  color: var(--cinnabar);
}

.blog-excerpt {
  font-size: 0.9375rem;
  color: var(--ink-600);
  line-height: 1.7;
  margin-bottom: var(--space-md);
}

.blog-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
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

.read-more:hover {
  gap: var(--space-sm);
  color: var(--cinnabar-dark);
}

.section-footer {
  text-align: center;
}

.empty-blogs {
  text-align: center;
  padding: var(--space-3xl) 0;
  color: var(--ink-500);
  font-size: 1rem;
}
</style>

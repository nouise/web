<template>
  <div class="blog-detail" v-if="blog">
    <div class="blog-header">
      <h1>{{ blog.title }}</h1>
      <div class="blog-meta">
        <span class="date">{{ formatDate(blog.created_at) }}</span>
        <span class="views">{{ blog.views || 0 }} 阅读</span>
      </div>
      <div class="tags" v-if="blog.tags?.length">
        <el-tag v-for="tag in blog.tags" :key="tag" size="small">{{ tag }}</el-tag>
      </div>
    </div>
    <div class="blog-content" v-html="blog.content"></div>
    <div class="blog-footer">
      <el-button @click="$router.push('/blog')">返回列表</el-button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { blogsAPI } from '../api'

const route = useRoute()
const blog = ref(null)

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN', { year: 'numeric', month: 'long', day: 'numeric' })
}

onMounted(async () => {
  try {
    const data = await blogsAPI.getById(route.params.id)
    blog.value = data
  } catch (error) {
    console.error('Failed to load blog:', error)
  }
})
</script>

<style scoped>
.blog-detail {
  max-width: 800px;
  margin: 0 auto;
  background: white;
  border-radius: 12px;
  padding: 40px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.blog-header {
  margin-bottom: 40px;
  padding-bottom: 24px;
  border-bottom: 1px solid #eee;
}

.blog-header h1 {
  font-size: 32px;
  margin-bottom: 16px;
  color: #2c3e50;
}

.blog-meta {
  display: flex;
  gap: 16px;
  margin-bottom: 16px;
  color: #999;
  font-size: 14px;
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.blog-content {
  line-height: 1.8;
  color: #333;
  font-size: 16px;
}

.blog-content :deep(h2) {
  font-size: 24px;
  margin: 32px 0 16px;
  color: #2c3e50;
}

.blog-content :deep(h3) {
  font-size: 20px;
  margin: 24px 0 12px;
  color: #2c3e50;
}

.blog-content :deep(p) {
  margin-bottom: 16px;
}

.blog-content :deep(code) {
  background: #f5f5f5;
  padding: 2px 6px;
  border-radius: 4px;
  font-family: 'Courier New', monospace;
}

.blog-content :deep(pre) {
  background: #f5f5f5;
  padding: 16px;
  border-radius: 8px;
  overflow-x: auto;
  margin: 16px 0;
}

.blog-footer {
  margin-top: 40px;
  padding-top: 24px;
  border-top: 1px solid #eee;
}
</style>

<template>
  <div class="messages-page">
    <!-- Page Header -->
    <section class="page-header">
      <div class="container">
        <div class="header-content reveal">
          <span class="page-label">Connect</span>
          <h1 class="page-title">留言板</h1>
          <p class="page-description">
            欢迎交流讨论，分享你的想法和问题
          </p>
          <div class="section-divider"></div>
        </div>
      </div>
    </section>

    <!-- Message Form -->
    <section class="form-section">
      <div class="container">
        <div class="form-card reveal">
          <h2 class="form-title">留下你的足迹</h2>
          <form @submit.prevent="submitMessage" class="message-form">
            <div class="form-row">
              <div class="form-group">
                <label for="name">姓名</label>
                <input
                  id="name"
                  v-model="form.name"
                  type="text"
                  placeholder="如何称呼你"
                  required
                />
              </div>
              <div class="form-group">
                <label for="email">邮箱</label>
                <input
                  id="email"
                  v-model="form.email"
                  type="email"
                  placeholder="your@email.com"
                  required
                />
              </div>
            </div>
            <div class="form-group">
              <label for="content">留言内容</label>
              <textarea
                id="content"
                v-model="form.content"
                rows="4"
                placeholder="写下你想说的话..."
                required
              ></textarea>
            </div>
            <button type="submit" class="btn btn-primary">
              <el-icon><ChatDotRound /></el-icon>
              提交留言
            </button>
          </form>
        </div>
      </div>
    </section>

    <!-- Messages List -->
    <section class="messages-section">
      <div class="container">
        <h2 class="section-title reveal">
          <span>留言墙</span>
          <span class="message-count">{{ messages.length }} 条留言</span>
        </h2>

        <div class="messages-grid">
          <article
            v-for="(message, index) in messages"
            :key="message.id"
            class="message-card reveal"
            :class="`reveal-delay-${(index % 3) + 1}`"
          >
            <div class="message-header">
              <div class="author">
                <div class="avatar">{{ message.name.charAt(0) }}</div>
                <div class="author-info">
                  <span class="author-name">{{ message.name }}</span>
                  <span class="message-date">{{ formatDate(message.created_at) }}</span>
                </div>
              </div>
            </div>
            <p class="message-content">{{ message.content }}</p>
            <div v-if="message.reply" class="message-reply">
              <div class="reply-header">
                <el-icon><ChatLineRound /></el-icon>
                <span>回复</span>
              </div>
              <p>{{ message.reply }}</p>
            </div>
          </article>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { ElMessage } from 'element-plus'
import { ChatDotRound, ChatLineRound } from '@element-plus/icons-vue'
import { messagesAPI } from '../api'

const form = ref({
  name: '',
  email: '',
  content: '',
})

const messages = ref([])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

const submitMessage = async () => {
  if (!form.value.name || !form.value.email || !form.value.content) {
    ElMessage.warning('请填写完整信息')
    return
  }

  try {
    console.log('Submitting message:', form.value)
    const result = await messagesAPI.create(form.value)
    console.log('Message created:', result)
    ElMessage.success('留言提交成功')
    form.value = { name: '', email: '', content: '' }
    loadMessages()
  } catch (error) {
    console.error('Submit error:', error)
    console.error('Error response:', error.response?.data)
    ElMessage.error('留言提交失败: ' + (error.response?.data?.detail || error.message))
  }
}

const loadMessages = async () => {
  try {
    const data = await messagesAPI.getPublic()
    messages.value = Array.isArray(data) ? data : (data.items || [])
    console.log('Loaded messages:', messages.value)

    // 数据加载完成后再设置 reveal 动画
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
    console.error('Failed to load messages:', error)
    messages.value = []
  }
}

onMounted(() => {
  loadMessages()
})
</script>

<style scoped>
.messages-page {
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

.form-section {
  padding: var(--space-3xl) 0;
}

.form-card {
  max-width: 700px;
  margin: 0 auto;
  background: white;
  border-radius: 4px;
  border: 1px solid var(--ink-200);
  padding: var(--space-2xl);
}

.form-title {
  font-family: var(--font-display);
  font-size: 1.375rem;
  color: var(--ink-900);
  margin-bottom: var(--space-xl);
  text-align: center;
}

.message-form {
  display: flex;
  flex-direction: column;
  gap: var(--space-lg);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-lg);
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

.form-group label {
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--ink-700);
}

.form-group input,
.form-group textarea {
  padding: var(--space-sm) var(--space-md);
  font-family: var(--font-body);
  font-size: 0.9375rem;
  color: var(--ink-800);
  background: var(--paper);
  border: 1px solid var(--ink-200);
  border-radius: 2px;
  transition: all var(--transition-fast);
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--cinnabar);
  box-shadow: 0 0 0 3px rgba(196, 92, 72, 0.1);
}

.form-group input::placeholder,
.form-group textarea::placeholder {
  color: var(--ink-400);
}

.form-group textarea {
  resize: vertical;
  min-height: 120px;
}

.messages-section {
  padding: var(--space-3xl) 0 var(--space-5xl);
}

.messages-section .section-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-family: var(--font-display);
  font-size: 1.5rem;
  color: var(--ink-900);
  margin-bottom: var(--space-xl);
}

.message-count {
  font-family: var(--font-body);
  font-size: 0.875rem;
  font-weight: 400;
  color: var(--ink-400);
}

.messages-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: var(--space-lg);
}

.message-card {
  background: white;
  border-radius: 4px;
  border: 1px solid var(--ink-200);
  padding: var(--space-lg);
  transition: all var(--transition-base);
}

.message-card:hover {
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.06);
  border-color: var(--ink-300);
}

.message-header {
  margin-bottom: var(--space-md);
}

.author {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
}

.avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--ink-900);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1rem;
  font-weight: 500;
}

.author-info {
  display: flex;
  flex-direction: column;
}

.author-name {
  font-weight: 500;
  color: var(--ink-900);
}

.message-date {
  font-size: 0.875rem;
  color: var(--ink-400);
}

.message-content {
  font-size: 0.9375rem;
  color: var(--ink-600);
  line-height: 1.7;
  margin-bottom: var(--space-md);
}

.message-reply {
  background: var(--ink-50);
  border-left: 3px solid var(--cinnabar);
  padding: var(--space-md);
  border-radius: 0 4px 4px 0;
}

.reply-header {
  display: flex;
  align-items: center;
  gap: var(--space-xs);
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--cinnabar);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: var(--space-xs);
}

.message-reply p {
  font-size: 0.875rem;
  color: var(--ink-600);
  margin: 0;
}

@media (max-width: 640px) {
  .form-row {
    grid-template-columns: 1fr;
  }

  .messages-grid {
    grid-template-columns: 1fr;
  }
}
</style>

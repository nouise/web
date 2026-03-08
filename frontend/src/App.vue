<template>
  <div id="app" class="zen-app">
    <ZenNav />
    <main class="main-content">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
    <ZenFooter />
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import ZenNav from './components/ZenNav.vue'
import ZenFooter from './components/ZenFooter.vue'

// Scroll reveal animation
onMounted(() => {
  const observerOptions = {
    root: null,
    rootMargin: '0px',
    threshold: 0.1,
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible')
        observer.unobserve(entry.target)
      }
    })
  }, observerOptions)

  document.querySelectorAll('.reveal').forEach((el) => {
    observer.observe(el)
  })
})
</script>

<style>
/* Import design system */
@import './styles/design-system.css';

/* Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap');

.zen-app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.main-content {
  flex: 1;
}

/* Page transition animations */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 300ms ease, transform 300ms ease;
}

.fade-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.fade-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

/* Element Plus overrides */
.el-button {
  font-family: var(--font-body);
  border-radius: 2px !important;
}

.el-button--primary {
  background-color: var(--cinnabar) !important;
  border-color: var(--cinnabar) !important;
}

.el-button--primary:hover {
  background-color: var(--cinnabar-dark) !important;
  border-color: var(--cinnabar-dark) !important;
}

.el-tag {
  border-radius: 2px !important;
  font-weight: 500;
}

/* Remove default Element Plus styles that conflict */
.el-header {
  --el-header-padding: 0;
  --el-header-height: auto;
}

.el-main {
  --el-main-padding: 0;
}

.el-footer {
  --el-footer-padding: 0;
  --el-footer-height: auto;
}
</style>

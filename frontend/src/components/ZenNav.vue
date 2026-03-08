<template>
  <nav class="zen-nav" :class="{ 'is-scrolled': isScrolled }">
    <div class="nav-container">
      <router-link to="/" class="nav-logo">
        <span class="logo-mark">刘</span>
        <span class="logo-text">Yiping Liu</span>
      </router-link>

      <div class="nav-links" :class="{ 'is-open': isMenuOpen }">
        <router-link
          v-for="item in navItems"
          :key="item.path"
          :to="item.path"
          class="nav-link"
          :class="{ 'is-active': $route.path === item.path }"
        >
          <span class="nav-link-num">{{ item.num }}</span>
          <span class="nav-link-text">{{ item.label }}</span>
        </router-link>
        <router-link
          v-if="isAdmin"
          to="/admin"
          class="nav-link"
          :class="{ 'is-active': $route.path === '/admin' }"
        >
          <span class="nav-link-num">05</span>
          <span class="nav-link-text">管理</span>
        </router-link>
      </div>

      <button class="nav-toggle" @click="isMenuOpen = !isMenuOpen" aria-label="Toggle menu">
        <span class="toggle-line"></span>
        <span class="toggle-line"></span>
        <span class="toggle-line"></span>
      </button>
    </div>
  </nav>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const isAdmin = computed(() => authStore.isAuthenticated)
const isScrolled = ref(false)
const isMenuOpen = ref(false)

const navItems = [
  { path: '/', label: '首页', num: '01' },
  { path: '/papers', label: '论文', num: '02' },
  { path: '/projects', label: '项目', num: '03' },
  { path: '/blog', label: '博客', num: '04' },
  { path: '/messages', label: '留言', num: '05' },
]

const handleScroll = () => {
  isScrolled.value = window.scrollY > 50
}

onMounted(() => {
  window.addEventListener('scroll', handleScroll, { passive: true })
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>

<style scoped>
.zen-nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  padding: var(--space-lg) 0;
  transition: all var(--transition-base);
  background: transparent;
}

.zen-nav.is-scrolled {
  padding: var(--space-md) 0;
  background: rgba(253, 252, 250, 0.95);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid var(--ink-200);
}

.nav-container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 var(--space-xl);
}

/* Logo */
.nav-logo {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  text-decoration: none;
  color: var(--ink-900);
}

.logo-mark {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  background: var(--ink-900);
  color: white;
  font-family: var(--font-display);
  font-size: 1.25rem;
  font-weight: 600;
  border-radius: 2px;
}

.logo-text {
  font-family: var(--font-display);
  font-size: 1.125rem;
  font-weight: 600;
  letter-spacing: -0.01em;
}

/* Nav Links */
.nav-links {
  display: flex;
  align-items: center;
  gap: var(--space-xl);
}

.nav-link {
  display: flex;
  align-items: center;
  gap: var(--space-xs);
  padding: var(--space-sm) 0;
  text-decoration: none;
  color: var(--ink-600);
  font-size: 0.875rem;
  font-weight: 500;
  position: relative;
  transition: color var(--transition-fast);
}

.nav-link::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 0;
  height: 2px;
  background: var(--cinnabar);
  transition: width var(--transition-base);
}

.nav-link:hover,
.nav-link.is-active {
  color: var(--ink-900);
}

.nav-link:hover::after,
.nav-link.is-active::after {
  width: 100%;
}

.nav-link-num {
  font-size: 0.75rem;
  color: var(--cinnabar);
  font-weight: 600;
}

/* Mobile Toggle */
.nav-toggle {
  display: none;
  flex-direction: column;
  gap: 5px;
  padding: var(--space-sm);
  background: none;
  border: none;
  cursor: pointer;
}

.toggle-line {
  width: 24px;
  height: 2px;
  background: var(--ink-800);
  transition: all var(--transition-base);
}

/* Responsive */
@media (max-width: 768px) {
  .nav-links {
    position: fixed;
    top: 0;
    right: -100%;
    width: 80%;
    max-width: 300px;
    height: 100vh;
    flex-direction: column;
    align-items: flex-start;
    padding: 80px var(--space-xl);
    background: var(--paper);
    border-left: 1px solid var(--ink-200);
    transition: right var(--transition-base);
    gap: var(--space-lg);
  }

  .nav-links.is-open {
    right: 0;
  }

  .nav-link {
    font-size: 1.125rem;
  }

  .nav-toggle {
    display: flex;
  }
}
</style>

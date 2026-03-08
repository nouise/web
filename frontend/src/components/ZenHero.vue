<template>
  <section class="zen-hero ink-texture">
    <div class="hero-content">
      <div class="hero-eyebrow reveal">PhD Candidate & Researcher</div>
      <h1 class="hero-title reveal reveal-delay-1">
        <span class="title-line">刘易坪</span>
        <span class="title-line title-en">Yiping Liu</span>
      </h1>
      <div class="section-divider reveal reveal-delay-2"></div>
      <p class="hero-subtitle reveal reveal-delay-2">
        数据集蒸馏 · Data-Centric AI
      </p>
      <div class="hero-quotes reveal reveal-delay-3">
        <transition name="fade" mode="out-in">
          <p :key="currentQuote" class="quote-text">{{ quotes[currentQuote] }}</p>
        </transition>
      </div>
      <div class="hero-actions reveal reveal-delay-4">
        <router-link to="/papers" class="btn btn-primary">
          查看研究
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M5 12h14M12 5l7 7-7 7"/>
          </svg>
        </router-link>
        <router-link to="/projects" class="btn btn-secondary">
          浏览项目
        </router-link>
      </div>
    </div>
    <div class="hero-scroll-indicator">
      <span class="scroll-text">Scroll</span>
      <div class="scroll-line"></div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

const quotes = [
  '"Make it work, make it right, make it fast."',
  '"Don\'t repeat yourself."',
  '"If it hurts, do it more frequently, and bring the pain forward."',
  '"First do it right, then do it fast."'
]

const currentQuote = ref(0)
let quoteInterval = null

onMounted(() => {
  // Trigger reveal animations
  const reveals = document.querySelectorAll('.reveal')
  reveals.forEach(el => {
    setTimeout(() => el.classList.add('visible'), 100)
  })

  // Start quote rotation
  quoteInterval = setInterval(() => {
    currentQuote.value = (currentQuote.value + 1) % quotes.length
  }, 5000)
})

onUnmounted(() => {
  if (quoteInterval) {
    clearInterval(quoteInterval)
  }
})
</script>

<style scoped>
.zen-hero {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: var(--space-5xl) var(--space-xl);
  position: relative;
  overflow: hidden;
}

.hero-content {
  max-width: 800px;
  text-align: center;
  position: relative;
  z-index: 1;
}

.hero-eyebrow {
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--cinnabar);
  margin-bottom: var(--space-lg);
}

.hero-title {
  margin-bottom: var(--space-xl);
}

.title-line {
  display: block;
  font-family: var(--font-display);
  font-size: clamp(3rem, 8vw, 5rem);
  font-weight: 700;
  letter-spacing: 0.05em;
  line-height: 1.2;
}

.title-en {
  font-size: clamp(1.5rem, 4vw, 2.5rem);
  font-weight: 400;
  letter-spacing: 0.1em;
  color: var(--ink-500);
  margin-top: var(--space-sm);
}

.section-divider {
  margin: var(--space-xl) auto;
}

.hero-subtitle {
  font-family: var(--font-display);
  font-size: 1.25rem;
  color: var(--ink-700);
  margin-bottom: var(--space-md);
}

.hero-quotes {
  min-height: 60px;
  margin-bottom: var(--space-xl);
}

.quote-text {
  font-size: 1.125rem;
  color: var(--ink-600);
  max-width: 600px;
  margin: 0 auto;
  line-height: 1.8;
  font-style: italic;
}

/* Quote transition animation */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.5s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.hero-actions {
  display: flex;
  gap: var(--space-md);
  justify-content: center;
  flex-wrap: wrap;
}

/* Scroll Indicator */
.hero-scroll-indicator {
  position: absolute;
  bottom: var(--space-2xl);
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-sm);
}

.scroll-text {
  font-size: 0.75rem;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--ink-400);
}

.scroll-line {
  width: 1px;
  height: 60px;
  background: linear-gradient(to bottom, var(--cinnabar), transparent);
  animation: scrollPulse 2s ease-in-out infinite;
}

@keyframes scrollPulse {
  0%, 100% { opacity: 1; transform: scaleY(1); }
  50% { opacity: 0.5; transform: scaleY(0.7); }
}

/* Responsive */
@media (max-width: 768px) {
  .zen-hero {
    padding: var(--space-3xl) var(--space-lg);
  }

  .hero-actions {
    flex-direction: column;
    align-items: center;
  }

  .btn {
    width: 200px;
  }
}
</style>

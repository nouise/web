<template>
  <footer class="zen-footer">
    <div class="container">
      <div class="footer-content">
        <div class="footer-brand">
          <h3 class="footer-name">刘易坪</h3>
          <p class="footer-tagline">探索机器学习的边界</p>
        </div>

        <div class="footer-links">
          <div class="footer-section">
            <h4>导航</h4>
            <ul>
              <li><router-link to="/">首页</router-link></li>
              <li><router-link to="/papers">论文</router-link></li>
              <li><router-link to="/projects">项目</router-link></li>
              <li><router-link to="/blog">博客</router-link></li>
            </ul>
          </div>

          <div class="footer-section">
            <h4>联系</h4>
            <ul>
              <li><a href="mailto:yiping.liu@example.com">邮箱</a></li>
              <li><a href="https://github.com" target="_blank">GitHub</a></li>
              <li><a href="https://scholar.google.com" target="_blank">Google Scholar</a></li>
            </ul>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <div class="footer-line"></div>
        <p class="copyright">
          &copy; {{ new Date().getFullYear() }} Yiping Liu. All rights reserved.
        </p>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.zen-footer {
  padding: var(--space-4xl) 0 var(--space-xl);
  background-color: var(--ink-900);
  color: var(--ink-400);
}

.footer-content {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: var(--space-3xl);
}

.footer-brand {
  max-width: 300px;
}

.footer-name {
  font-family: var(--font-display);
  font-size: 1.75rem;
  color: white;
  margin-bottom: var(--space-sm);
}

.footer-tagline {
  font-size: 0.9375rem;
  color: var(--ink-500);
}

.footer-links {
  display: flex;
  gap: var(--space-4xl);
}

.footer-section h4 {
  font-size: 0.875rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ink-300);
  margin-bottom: var(--space-md);
}

.footer-section ul {
  list-style: none;
}

.footer-section li {
  margin-bottom: var(--space-sm);
}

.footer-section a {
  color: var(--ink-500);
  font-size: 0.9375rem;
  transition: color var(--transition-fast);
}

.footer-section a:hover {
  color: var(--cinnabar-light);
}

.footer-bottom {
  text-align: center;
}

.footer-line {
  width: 100%;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
  margin-bottom: var(--space-xl);
}

.copyright {
  font-size: 0.875rem;
  color: var(--ink-600);
}

@media (max-width: 768px) {
  .footer-content {
    flex-direction: column;
    gap: var(--space-2xl);
  }

  .footer-links {
    gap: var(--space-2xl);
  }
}
</style>

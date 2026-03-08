<template>
  <div class="admin-page">
    <div class="admin-header">
      <h1>管理后台</h1>
      <div class="admin-actions">
        <span class="welcome-text">欢迎, {{ authStore.username || '管理员' }}</span>
        <el-button type="danger" size="small" @click="handleLogout">
          <el-icon><SwitchButton /></el-icon>
          退出登录
        </el-button>
      </div>
    </div>

    <el-tabs v-model="activeTab" type="border-card" class="admin-tabs">
      <!-- 论文管理 -->
      <el-tab-pane label="论文管理" name="papers">
        <div class="tab-header">
          <el-button type="primary" @click="showPaperDialog()">
            <el-icon><Plus /></el-icon>
            添加论文
          </el-button>
        </div>
        <el-table
          :data="papers"
          v-loading="loading.papers"
          style="width: 100%"
          stripe
        >
          <el-table-column prop="id" label="ID" width="60" />
          <el-table-column prop="title" label="标题" min-width="200" show-overflow-tooltip />
          <el-table-column prop="venue" label="会议/期刊" width="150" />
          <el-table-column prop="year" label="年份" width="80" />
          <el-table-column label="作者" min-width="150" show-overflow-tooltip>
            <template #default="scope">
              {{ scope.row.authors?.join(', ') || '-' }}
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="scope">
              <el-button size="small" @click="editPaper(scope.row)">
                <el-icon><Edit /></el-icon>
              </el-button>
              <el-button size="small" type="danger" @click="deletePaper(scope.row.id)">
                <el-icon><Delete /></el-icon>
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <!-- 项目管理 -->
      <el-tab-pane label="项目管理" name="projects">
        <div class="tab-header">
          <el-button type="primary" @click="showProjectDialog()">
            <el-icon><Plus /></el-icon>
            添加项目
          </el-button>
        </div>
        <el-table
          :data="projects"
          v-loading="loading.projects"
          style="width: 100%"
          stripe
        >
          <el-table-column prop="id" label="ID" width="60" />
          <el-table-column prop="title" label="标题" min-width="200" show-overflow-tooltip />
          <el-table-column prop="category" label="分类" width="120" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="scope">
              <el-tag :type="scope.row.status === 'active' ? 'success' : 'info'">
                {{ scope.row.status === 'active' ? '活跃' : '归档' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="scope">
              <el-button size="small" @click="editProject(scope.row)">
                <el-icon><Edit /></el-icon>
              </el-button>
              <el-button size="small" type="danger" @click="deleteProject(scope.row.id)">
                <el-icon><Delete /></el-icon>
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <!-- 博客管理 -->
      <el-tab-pane label="博客管理" name="blogs">
        <div class="tab-header">
          <el-button type="primary" @click="showBlogDialog()">
            <el-icon><Plus /></el-icon>
            添加博客
          </el-button>
        </div>
        <el-table
          :data="blogs"
          v-loading="loading.blogs"
          style="width: 100%"
          stripe
        >
          <el-table-column prop="id" label="ID" width="60" />
          <el-table-column prop="title" label="标题" min-width="200" show-overflow-tooltip />
          <el-table-column prop="category" label="分类" width="120" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="scope">
              <el-tag :type="scope.row.status === 'published' ? 'success' : 'warning'">
                {{ scope.row.status === 'published' ? '已发布' : '草稿' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="views" label="阅读量" width="100" />
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="scope">
              <el-button size="small" @click="editBlog(scope.row)">
                <el-icon><Edit /></el-icon>
              </el-button>
              <el-button size="small" type="danger" @click="deleteBlog(scope.row.id)">
                <el-icon><Delete /></el-icon>
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <!-- 留言管理 -->
      <el-tab-pane label="留言管理" name="messages">
        <div class="tab-header">
          <el-statistic title="总留言" :value="messageStats.total" />
          <el-statistic title="待回复" :value="messageStats.pending" />
          <el-statistic title="已回复" :value="messageStats.replied" />
        </div>
        <el-table
          :data="messages"
          v-loading="loading.messages"
          style="width: 100%"
          stripe
        >
          <el-table-column prop="id" label="ID" width="60" />
          <el-table-column prop="name" label="姓名" width="100" />
          <el-table-column prop="email" label="邮箱" width="180" show-overflow-tooltip />
          <el-table-column prop="content" label="内容" min-width="200" show-overflow-tooltip />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="scope">
              <el-tag :type="scope.row.status === 'replied' ? 'success' : 'warning'">
                {{ scope.row.status === 'replied' ? '已回复' : '待回复' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="scope">
              <el-button size="small" @click="replyMessage(scope.row)" :disabled="scope.row.status === 'replied'">
                回复
              </el-button>
              <el-button size="small" type="danger" @click="deleteMessage(scope.row.id)">
                <el-icon><Delete /></el-icon>
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
    </el-tabs>

    <!-- 论文编辑对话框 -->
    <el-dialog
      v-model="dialogs.paper.visible"
      :title="dialogs.paper.isEdit ? '编辑论文' : '添加论文'"
      width="700px"
    >
      <el-form :model="dialogs.paper.form" label-width="100px">
        <el-form-item label="标题" required>
          <el-input v-model="dialogs.paper.form.title" placeholder="论文标题" />
        </el-form-item>
        <el-form-item label="作者">
          <el-select
            v-model="dialogs.paper.form.authors"
            multiple
            filterable
            allow-create
            placeholder="输入作者，按回车添加"
            style="width: 100%"
          />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="会议/期刊">
              <el-input v-model="dialogs.paper.form.venue" placeholder="会议或期刊名称" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="年份">
              <el-input-number v-model="dialogs.paper.form.year" :min="2000" :max="2100" style="width: 100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="摘要">
          <el-input v-model="dialogs.paper.form.abstract" type="textarea" :rows="3" placeholder="论文摘要" />
        </el-form-item>
        <el-form-item label="缩略图">
          <el-input v-model="dialogs.paper.form.thumbnail" placeholder="图片URL" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="项目链接">
              <el-input v-model="dialogs.paper.form.project_url" placeholder="项目页面URL" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="论文链接">
              <el-input v-model="dialogs.paper.form.paper_url" placeholder="论文PDF链接" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="代码链接">
              <el-input v-model="dialogs.paper.form.code_url" placeholder="GitHub链接" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="ArXiv">
              <el-input v-model="dialogs.paper.form.arxiv_url" placeholder="ArXiv链接" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="标签">
          <el-select
            v-model="dialogs.paper.form.tags"
            multiple
            filterable
            allow-create
            placeholder="输入标签，按回车添加"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="亮点">
          <el-select
            v-model="dialogs.paper.form.highlights"
            multiple
            filterable
            allow-create
            placeholder="输入亮点，按回车添加"
            style="width: 100%"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogs.paper.visible = false">取消</el-button>
        <el-button type="primary" @click="savePaper" :loading="dialogs.paper.loading">保存</el-button>
      </template>
    </el-dialog>

    <!-- 项目编辑对话框 -->
    <el-dialog
      v-model="dialogs.project.visible"
      :title="dialogs.project.isEdit ? '编辑项目' : '添加项目'"
      width="700px"
    >
      <el-form :model="dialogs.project.form" label-width="100px">
        <el-form-item label="标题" required>
          <el-input v-model="dialogs.project.form.title" placeholder="项目名称" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="dialogs.project.form.description" type="textarea" :rows="3" placeholder="项目描述" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="分类">
              <el-input v-model="dialogs.project.form.category" placeholder="项目分类" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态">
              <el-select v-model="dialogs.project.form.status" style="width: 100%">
                <el-option label="活跃" value="active" />
                <el-option label="归档" value="archived" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="缩略图">
          <el-input v-model="dialogs.project.form.thumbnail" placeholder="图片URL" />
        </el-form-item>
        <el-form-item label="技术栈">
          <el-select
            v-model="dialogs.project.form.tech_stack"
            multiple
            filterable
            allow-create
            placeholder="输入技术，按回车添加"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="功能特性">
          <el-select
            v-model="dialogs.project.form.features"
            multiple
            filterable
            allow-create
            placeholder="输入功能，按回车添加"
            style="width: 100%"
          />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="GitHub">
              <el-input v-model="dialogs.project.form.github_url" placeholder="GitHub链接" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="演示">
              <el-input v-model="dialogs.project.form.demo_url" placeholder="演示链接" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="标签">
          <el-select
            v-model="dialogs.project.form.tags"
            multiple
            filterable
            allow-create
            placeholder="输入标签，按回车添加"
            style="width: 100%"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogs.project.visible = false">取消</el-button>
        <el-button type="primary" @click="saveProject" :loading="dialogs.project.loading">保存</el-button>
      </template>
    </el-dialog>

    <!-- 博客编辑对话框 -->
    <el-dialog
      v-model="dialogs.blog.visible"
      :title="dialogs.blog.isEdit ? '编辑博客' : '添加博客'"
      width="800px"
    >
      <el-form :model="dialogs.blog.form" label-width="100px">
        <el-form-item label="标题" required>
          <el-input v-model="dialogs.blog.form.title" placeholder="博客标题" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="分类">
              <el-input v-model="dialogs.blog.form.category" placeholder="分类" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态">
              <el-select v-model="dialogs.blog.form.status" style="width: 100%">
                <el-option label="草稿" value="draft" />
                <el-option label="已发布" value="published" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="阅读时间">
          <el-input v-model="dialogs.blog.form.read_time" placeholder="如: 5 min" />
        </el-form-item>
        <el-form-item label="缩略图">
          <el-input v-model="dialogs.blog.form.thumbnail" placeholder="图片URL" />
        </el-form-item>
        <el-form-item label="摘要">
          <el-input v-model="dialogs.blog.form.excerpt" type="textarea" :rows="2" placeholder="博客摘要" />
        </el-form-item>
        <el-form-item label="内容" required>
          <el-input v-model="dialogs.blog.form.content" type="textarea" :rows="10" placeholder="支持 Markdown 格式" />
        </el-form-item>
        <el-form-item label="标签">
          <el-select
            v-model="dialogs.blog.form.tags"
            multiple
            filterable
            allow-create
            placeholder="输入标签，按回车添加"
            style="width: 100%"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogs.blog.visible = false">取消</el-button>
        <el-button type="primary" @click="saveBlog" :loading="dialogs.blog.loading">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus, Edit, Delete, SwitchButton } from '@element-plus/icons-vue'
import { papersAPI, projectsAPI, blogsAPI, messagesAPI } from '../api'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

// 当前激活的标签
const activeTab = ref('papers')

// 加载状态
const loading = reactive({
  papers: false,
  projects: false,
  blogs: false,
  messages: false
})

// 数据列表
const papers = ref([])
const projects = ref([])
const blogs = ref([])
const messages = ref([])

// 留言统计
const messageStats = reactive({
  total: 0,
  pending: 0,
  replied: 0
})

// 对话框状态
const dialogs = reactive({
  paper: {
    visible: false,
    isEdit: false,
    loading: false,
    form: getEmptyPaperForm()
  },
  project: {
    visible: false,
    isEdit: false,
    loading: false,
    form: getEmptyProjectForm()
  },
  blog: {
    visible: false,
    isEdit: false,
    loading: false,
    form: getEmptyBlogForm()
  }
})

// 表单初始值函数
function getEmptyPaperForm() {
  return {
    title: '',
    authors: [],
    venue: '',
    year: new Date().getFullYear(),
    abstract: '',
    thumbnail: '',
    project_url: '',
    paper_url: '',
    code_url: '',
    arxiv_url: '',
    tags: [],
    highlights: []
  }
}

function getEmptyProjectForm() {
  return {
    title: '',
    description: '',
    thumbnail: '',
    category: '',
    tech_stack: [],
    features: [],
    github_url: '',
    demo_url: '',
    status: 'active',
    tags: []
  }
}

function getEmptyBlogForm() {
  return {
    title: '',
    content: '',
    excerpt: '',
    category: '',
    tags: [],
    thumbnail: '',
    read_time: '',
    status: 'draft'
  }
}

// 加载数据
const loadData = async () => {
  loading.papers = true
  loading.projects = true
  loading.blogs = true
  loading.messages = true

  try {
    const [papersRes, projectsRes, blogsRes, messagesRes] = await Promise.all([
      papersAPI.getAll(),
      projectsAPI.getAll(),
      blogsAPI.getAll(),
      messagesAPI.getList()
    ])

    papers.value = papersRes || []
    projects.value = projectsRes || []
    blogs.value = blogsRes || []
    messages.value = messagesRes?.items || []

    // 加载留言统计
    await loadMessageStats()
  } catch (error) {
    console.error('加载数据失败:', error)
    if (error.response?.status === 401) {
      ElMessage.error('登录已过期，请重新登录')
      authStore.logout()
      router.push('/login')
    } else if (error.response?.status === 500) {
      ElMessage.error('服务器内部错误，请稍后重试')
    }
  } finally {
    loading.papers = false
    loading.projects = false
    loading.blogs = false
    loading.messages = false
  }
}

// 加载留言统计
const loadMessageStats = async () => {
  try {
    const stats = await messagesAPI.getStats()
    if (stats) {
      messageStats.total = stats.total || 0
      messageStats.pending = stats.pending || 0
      messageStats.replied = stats.replied || 0
    }
  } catch (error) {
    console.error('加载留言统计失败:', error)
  }
}

// ========== 论文管理 ==========
const showPaperDialog = (paper = null) => {
  dialogs.paper.isEdit = !!paper
  dialogs.paper.form = paper ? { ...paper } : getEmptyPaperForm()
  dialogs.paper.visible = true
}

const editPaper = (paper) => {
  showPaperDialog(paper)
}

const savePaper = async () => {
  if (!dialogs.paper.form.title) {
    ElMessage.warning('请输入论文标题')
    return
  }

  dialogs.paper.loading = true
  try {
    if (dialogs.paper.isEdit) {
      await papersAPI.update(dialogs.paper.form.id, dialogs.paper.form)
      ElMessage.success('论文更新成功')
    } else {
      await papersAPI.create(dialogs.paper.form)
      ElMessage.success('论文创建成功')
    }
    dialogs.paper.visible = false
    loadData()
  } catch (error) {
    console.error('保存论文失败:', error)
  } finally {
    dialogs.paper.loading = false
  }
}

const deletePaper = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这篇论文吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await papersAPI.delete(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除论文失败:', error)
    }
  }
}

// ========== 项目管理 ==========
const showProjectDialog = (project = null) => {
  dialogs.project.isEdit = !!project
  dialogs.project.form = project ? { ...project } : getEmptyProjectForm()
  dialogs.project.visible = true
}

const editProject = (project) => {
  showProjectDialog(project)
}

const saveProject = async () => {
  if (!dialogs.project.form.title) {
    ElMessage.warning('请输入项目名称')
    return
  }

  dialogs.project.loading = true
  try {
    if (dialogs.project.isEdit) {
      await projectsAPI.update(dialogs.project.form.id, dialogs.project.form)
      ElMessage.success('项目更新成功')
    } else {
      await projectsAPI.create(dialogs.project.form)
      ElMessage.success('项目创建成功')
    }
    dialogs.project.visible = false
    loadData()
  } catch (error) {
    console.error('保存项目失败:', error)
  } finally {
    dialogs.project.loading = false
  }
}

const deleteProject = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这个项目吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await projectsAPI.delete(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除项目失败:', error)
    }
  }
}

// ========== 博客管理 ==========
const showBlogDialog = (blog = null) => {
  dialogs.blog.isEdit = !!blog
  dialogs.blog.form = blog ? { ...blog } : getEmptyBlogForm()
  dialogs.blog.visible = true
}

const editBlog = (blog) => {
  showBlogDialog(blog)
}

const saveBlog = async () => {
  if (!dialogs.blog.form.title) {
    ElMessage.warning('请输入博客标题')
    return
  }
  if (!dialogs.blog.form.content) {
    ElMessage.warning('请输入博客内容')
    return
  }

  dialogs.blog.loading = true
  try {
    if (dialogs.blog.isEdit) {
      await blogsAPI.update(dialogs.blog.form.id, dialogs.blog.form)
      ElMessage.success('博客更新成功')
    } else {
      await blogsAPI.create(dialogs.blog.form)
      ElMessage.success('博客创建成功')
    }
    dialogs.blog.visible = false
    loadData()
  } catch (error) {
    console.error('保存博客失败:', error)
  } finally {
    dialogs.blog.loading = false
  }
}

const deleteBlog = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这篇博客吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await blogsAPI.delete(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除博客失败:', error)
    }
  }
}

// ========== 留言管理 ==========
const replyMessage = async (message) => {
  try {
    const { value } = await ElMessageBox.prompt('请输入回复内容', '回复留言', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      inputType: 'textarea',
      inputValue: message.reply || ''
    })
    await messagesAPI.reply(message.id, value)
    ElMessage.success('回复成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('回复失败:', error)
    }
  }
}

const deleteMessage = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这条留言吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await messagesAPI.delete(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除留言失败:', error)
    }
  }
}

// 退出登录
const handleLogout = () => {
  ElMessageBox.confirm('确定要退出登录吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    authStore.logout()
    ElMessage.success('已退出登录')
    router.push('/login')
  }).catch(() => {})
}

// 初始化
onMounted(() => {
  loadData()
})
</script>

<style scoped>
.admin-page {
  width: 100%;
  max-width: 1400px;
  margin: 0 auto;
  padding: 20px;
}

.admin-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid #eee;
}

.admin-header h1 {
  font-size: 28px;
  font-weight: 600;
  color: #1a1a2e;
  margin: 0;
}

.admin-actions {
  display: flex;
  align-items: center;
  gap: 16px;
}

.welcome-text {
  color: #666;
  font-size: 14px;
}

.admin-tabs {
  margin-top: 16px;
}

.tab-header {
  display: flex;
  gap: 16px;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #eee;
}

:deep(.el-statistic__content) {
  font-size: 24px;
  font-weight: 600;
  color: #409eff;
}

:deep(.el-statistic__title) {
  font-size: 12px;
  color: #999;
}

:deep(.el-table) {
  margin-top: 16px;
}

:deep(.el-dialog__header) {
  border-bottom: 1px solid #eee;
  padding: 20px;
  margin: 0;
}

:deep(.el-dialog__body) {
  padding: 20px;
}

:deep(.el-dialog__footer) {
  border-top: 1px solid #eee;
  padding: 16px 20px;
}
</style>

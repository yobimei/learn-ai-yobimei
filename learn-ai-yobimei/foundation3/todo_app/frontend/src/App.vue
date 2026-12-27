<template>
  <div class="app">
    <h1>TODO LIST</h1>

    <div class="form">
      <input
        v-model="form.title"
        placeholder="请输入待办标题"
        @keyup.enter="addTodo"
      />
      <input
        v-model="form.description"
        placeholder="请输入描述"
      />
      <input
        v-model="form.tagsText"
        placeholder="标签，用逗号分隔"
      />
      <button @click="addTodo">添加</button>
    </div>

    <div class="search">
      <input
        v-model="keyword"
        placeholder="搜索标题或描述"
        @keyup.enter="loadTodos"
      />
      <select v-model="status" @change="loadTodos">
        <option value="all">全部</option>
        <option value="pending">未完成</option>
        <option value="completed">已完成</option>
      </select>
      <button @click="loadTodos">查询</button>
    </div>

    <p v-if="loading">加载中...</p>
    <p v-if="error" class="error">{{ error }}</p>

    <ul>
      <li v-for="todo in todos" :key="todo.id">
        <div>
          <strong :class="{ done: todo.completed }">{{ todo.title }}</strong>
          <p>{{ todo.description }}</p>
          <span v-for="tag in todo.tags" :key="tag" class="tag">{{ tag }}</span>
        </div>
        <div class="actions">
          <button @click="toggle(todo)">
  {{ todo.completed ? '标记未完成' : '完成' }}
</button>

          <button class="delete" @click="remove(todo.id)">删除</button>
        </div>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import {
  getTodos,
  createTodo,
  updateTodo,
  deleteTodo,
  toggleTodo
} from './api.js'

const todos = ref([])
const keyword = ref('')
const status = ref('all')
const loading = ref(false)
const error = ref('')

const form = reactive({
  title: '',
  description: '',
  tagsText: ''
})

async function loadTodos() {
  loading.value = true
  error.value = ''

  try {
    const res = await getTodos({
      page: 1,
      size: 20,
      keyword: keyword.value,
      status: status.value
    })

    const data = res.data
    todos.value = data.data?.items || data.data?.list || data.data || []
  } catch (e) {
    error.value = '加载失败，请确认后端已经启动'
    console.error(e)
  } finally {
    loading.value = false
  }
}

async function addTodo() {
  if (!form.title.trim()) {
    alert('请输入标题')
    return
  }

  const tags = form.tagsText
    .split(',')
    .map(item => item.trim())
    .filter(Boolean)

  try {
    await createTodo({
      title: form.title,
      description: form.description,
      tags
    })

    form.title = ''
    form.description = ''
    form.tagsText = ''
    await loadTodos()
  } catch (e) {
    alert('添加失败，请检查接口字段')
    console.error(e)
  }
}

async function toggle(todo) {
  try {
    await toggleTodo(todo.id, todo.completed)
    await loadTodos()
  } catch (e) {
    console.error(e)
    alert('状态切换失败')
  }
}


async function remove(id) {
  if (!confirm('确定删除这条待办吗？')) return

  try {
    await deleteTodo(id)
    await loadTodos()
  } catch (e) {
    console.error(e)
    alert('删除失败')
  }
}

onMounted(loadTodos)
</script>

<style scoped>
.app {
  max-width: 900px;
  margin: 40px auto;
  padding: 0 20px;
  font-family: Arial, sans-serif;
}

h1 {
  text-align: center;
}

.form,
.search {
  display: flex;
  gap: 10px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

input,
select,
button {
  padding: 8px 10px;
  border: 1px solid #ccc;
  border-radius: 6px;
}

button {
  cursor: pointer;
  background: #409eff;
  color: white;
  border: none;
}

.delete {
  background: #f56c6c;
}

ul {
  list-style: none;
  padding: 0;
}

li {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px;
  margin-bottom: 10px;
  background: #fff;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
}

.done {
  text-decoration: line-through;
  color: #999;
}

.tag {
  display: inline-block;
  margin-right: 6px;
  padding: 2px 8px;
  background: #ecf5ff;
  color: #409eff;
  border-radius: 10px;
  font-size: 12px;
}

.actions {
  display: flex;
  gap: 8px;
}

.error {
  color: red;
}
</style>

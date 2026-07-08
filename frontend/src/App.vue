<template>
  <div id="app-container">
    <header class="app-header">
      <h1>📄 学术期刊排版生成系统</h1>
      <p class="subtitle">JATS XML → PDF 自动排版</p>
    </header>
    <main>
      <Home />
    </main>
  </div>
</template>

<script setup>
import Home from "./views/Home.vue";
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
body {
  font-family: "Microsoft YaHei", "微软雅黑", sans-serif;
  background: #f5f5f5;
  color: #333;
}
.app-header {
  background: #2c3e50;
  color: #fff;
  padding: 20px 40px;
  text-align: center;
}
.app-header h1 {
  font-size: 24px;
}
.subtitle {
  font-size: 14px;
  opacity: 0.7;
  margin-top: 4px;
}
main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
}
</style>

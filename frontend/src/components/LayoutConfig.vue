<template>
  <div class="layout-config">
    <div class="config-item">
      <label>分栏：</label>
      <select v-model="config.columns" @change="emitConfig">
        <option :value="1">单栏</option>
        <option :value="2">双栏</option>
      </select>
    </div>
    <div class="config-item">
      <label>字号：</label>
      <select v-model="config.font_size" @change="emitConfig">
        <option :value="9">9pt</option>
        <option :value="10">10pt</option>
        <option :value="11">11pt</option>
        <option :value="12">12pt</option>
      </select>
    </div>
    <div class="config-item">
      <label>纸张：</label>
      <select v-model="config.page_size" @change="emitConfig">
        <option value="A4">A4</option>
        <option value="Letter">Letter</option>
      </select>
    </div>
  </div>
</template>

<script setup>
import { reactive } from "vue";

const emit = defineEmits(["config-changed"]);

const config = reactive({
  columns: 1,
  font_size: 10,
  page_size: "A4",
});

function emitConfig() {
  emit("config-changed", { ...config });
}

// 初始触发
emitConfig();
</script>

<style scoped>
.layout-config {
  display: flex;
  gap: 24px;
  flex-wrap: wrap;
}
.config-item {
  display: flex;
  align-items: center;
  gap: 8px;
}
.config-item label {
  font-weight: bold;
}
.config-item select {
  padding: 6px 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}
</style>

<template>
  <div class="xml-uploader">
    <div
      class="drop-zone"
      :class="{ dragging }"
      @dragover.prevent="dragging = true"
      @dragleave="dragging = false"
      @drop.prevent="onDrop"
    >
      <p>{{ file ? file.name : "拖拽 JATS XML 文件到此处，或点击选择" }}</p>
      <input type="file" accept=".xml" @change="onFileSelect" />
    </div>
    <p v-if="parseStatus" class="status">{{ parseStatus }}</p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { uploadXml } from "../api/index.js";

const emit = defineEmits(["parsed"]);

const file = ref(null);
const dragging = ref(false);
const parseStatus = ref("");

function onFileSelect(e) {
  file.value = e.target.files[0];
  parseFile();
}

function onDrop(e) {
  dragging.value = false;
  file.value = e.dataTransfer.files[0];
  parseFile();
}

async function parseFile() {
  if (!file.value) return;
  parseStatus.value = "解析中...";
  try {
    const res = await uploadXml(file.value);
    parseStatus.value = "✅ 解析完成";
    emit("parsed", res.data);
  } catch {
    parseStatus.value = "❌ 解析失败，请检查文件格式";
  }
}
</script>

<style scoped>
.drop-zone {
  border: 2px dashed #ccc;
  border-radius: 8px;
  padding: 40px;
  text-align: center;
  cursor: pointer;
  transition: border-color 0.3s;
}
.drop-zone.dragging {
  border-color: #42b983;
  background: #f0fff0;
}
.drop-zone p {
  color: #999;
  margin-bottom: 12px;
}
.status {
  margin-top: 8px;
  font-size: 14px;
  color: #666;
}
</style>

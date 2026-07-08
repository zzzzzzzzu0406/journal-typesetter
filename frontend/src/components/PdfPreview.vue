<template>
  <div class="pdf-preview">
    <button class="btn-generate" @click="generate" :disabled="generating">
      {{ generating ? "生成中..." : "🖨️ 生成 PDF" }}
    </button>
    <p v-if="downloadUrl" class="download-link">
      <a :href="downloadUrl" download>📥 下载 PDF</a>
    </p>
    <p v-if="error" class="error">{{ error }}</p>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { generatePdf } from "../api/index.js";

const props = defineProps({
  article: Object,
  config: Object,
});

const generating = ref(false);
const downloadUrl = ref("");
const error = ref("");

async function generate() {
  generating.value = true;
  error.value = "";
  try {
    // TODO: 传递当前文件的引用
    const res = await generatePdf(null, props.config);
    downloadUrl.value = res.data.download_url;
  } catch {
    error.value = "PDF 生成失败，请重试";
  } finally {
    generating.value = false;
  }
}
</script>

<style scoped>
.btn-generate {
  padding: 12px 32px;
  background: #42b983;
  color: #fff;
  border: none;
  border-radius: 6px;
  font-size: 16px;
  cursor: pointer;
  transition: background 0.3s;
}
.btn-generate:hover:not(:disabled) {
  background: #3aa876;
}
.btn-generate:disabled {
  background: #ccc;
  cursor: not-allowed;
}
.download-link {
  margin-top: 12px;
}
.download-link a {
  color: #42b983;
  text-decoration: none;
  font-size: 16px;
}
.error {
  margin-top: 12px;
  color: #e74c3c;
}
</style>
